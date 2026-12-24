#!/usr/bin/env python3
"""The whole evaluation in one script.

    python eval/run_eval.py                    # score the saved model outputs and print every table (no GPU)
    python eval/run_eval.py --run 4bit fp16    # first run Patram 1.5 on this machine's GPU, then score
    python eval/run_eval.py --run 4bit --plain # also have Patram read each page out in full, for the comparison
    python eval/run_eval.py --split test2      # the second test set (36 new notices, versions 1 and 2 side by side)
    python eval/run_eval.py --split real       # the real notices (eval/real.py); with --run they are downloaded first

Model outputs are saved under results/raw/<system>/<notice>.json exactly as the model wrote them.
Scoring always starts from those files, so the tables can be reprinted on a laptop, and a fresh
GPU run overwrites them.
"""
import argparse
import json
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

sys.path.insert(0, str(ROOT / "eval"))

import real  # noqa: E402
import sroie  # noqa: E402
from sunao import prompts  # noqa: E402
from sunao.notice import QUESTIONS, V1, V2, ask_all, reading_from as build_reading  # noqa: E402
from sunao.score import (FIELDS, RIGHT, SILENT, WARNED, field_table, median, pct, score_read_aloud,  # noqa: E402
                         score_reading, table)

DATA = ROOT / "data" / "notices"
RAW = ROOT / "results" / "raw"
PRICES = json.loads((ROOT / "eval" / "prices.json").read_text())


def notices(split: str) -> list:
    if split == "real":
        return real.labels()
    labels = json.loads((DATA / "labels.json").read_text())
    return [n for n in labels if split == "all" or n["split"] == split]


def tag(split: str) -> str:
    """The real notices keep their model outputs in folders of their own (patram-4bit-real, ...)."""
    return "-real" if split == "real" else ""


# ------------------------------------------------------------------ running the systems

def run_patram(mode: str, items: list, plain: bool, sroie_count: int = 0, tag: str = "", keep: bool = False):
    import torch
    import transformers
    from PIL import Image

    from sunao.patram import Patram
    from sunao.weights import MANIFEST, fetch

    folder = fetch()
    out = RAW / f"patram-{mode}{tag}"
    out.mkdir(parents=True, exist_ok=True)
    reader = Patram(folder, mode)
    for i, notice in enumerate(items, 1):
        image = Image.open(DATA / notice["file"])
        saved = out / f"{notice['id']}.json"
        have = json.loads(saved.read_text())["calls"] if keep and saved.exists() else {}
        calls = ask_all(reader, image, have)
        if plain and "plain" not in calls:
            calls["plain"] = reader.ask(image, prompts.PLAIN_OCR, 1400)
        saved.write_text(json.dumps({"id": notice["id"], "mode": mode, "calls": calls}, indent=1, ensure_ascii=False))
        took = sum(c["seconds"] for k, c in calls.items() if k not in have and k != "plain")
        print(f"[{mode}] {i}/{len(items)} {notice['id']}: {took:.1f}s for {len(calls) - len(have)} answers", flush=True)
    run = {
        "mode": mode, "model": MANIFEST["repo"], "revision": MANIFEST["revision"], "load_seconds": reader.load_seconds,
        "gpus": [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())],
        "gpus_used": 1 if mode == "4bit" else torch.cuda.device_count(), "peak_gb": reader.peak_gb(),
        "torch": torch.__version__, "transformers": transformers.__version__, "python": platform.python_version(),
        "finished": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
    }
    previous = out / "_run.json"
    if previous.exists():  # keep the record of other splits run earlier with the same settings
        run["earlier"] = json.loads(previous.read_text()).get("finished")
    previous.write_text(json.dumps(run, indent=1))
    if sroie_count:
        sroie.run(reader, mode, sroie_count, RAW)
    del reader
    import gc
    gc.collect()
    torch.cuda.empty_cache()


def run_tesseract(items: list, tag: str = "", keep: bool = False):
    """Plain OCR, top to bottom: what a general text-reading app gives a blind person today."""
    if not shutil.which("tesseract"):
        print("tesseract is not installed, the plain-OCR comparison is skipped (apt-get install tesseract-ocr tesseract-ocr-hin)")
        return
    langs = subprocess.run(["tesseract", "--list-langs"], capture_output=True, text=True).stdout.split()
    lang = "eng+hin" if "hin" in langs else "eng"
    out = RAW / f"tesseract{tag}"
    out.mkdir(parents=True, exist_ok=True)
    for notice in items:
        if keep and (out / f"{notice['id']}.json").exists():
            continue
        start = time.time()
        done = subprocess.run(["tesseract", str(DATA / notice["file"]), "stdout", "-l", lang], capture_output=True,
                              text=True)
        (out / f"{notice['id']}.json").write_text(json.dumps(
            {"id": notice["id"], "text": done.stdout, "seconds": round(time.time() - start, 2), "lang": lang},
            indent=1, ensure_ascii=False))
    version = subprocess.run(["tesseract", "--version"], capture_output=True, text=True).stdout.splitlines()[0]
    (out / "_run.json").write_text(json.dumps({"version": version, "lang": lang}, indent=1))
    print(f"tesseract ({lang}): {len(items)} notices", flush=True)


# ------------------------------------------------------------------ scoring

def load(system: str, items: list) -> dict:
    found = {}
    for notice in items:
        p = RAW / system / f"{notice['id']}.json"
        if p.exists():
            found[notice["id"]] = json.loads(p.read_text())
    return found


VARIANTS_V1 = [("main reading only", ()), ("+ page-condition question", ("damage",)), ("+ second reading", ("second",)),
               ("version 1: all three", V1)]
VARIANTS_V2 = [("version 1 + kind-of-paper question", V1 + ("kind",)), ("version 1 + issue-date question", V1 + ("issued",)),
               ("version 2 without the second reading", ("damage", "kind", "issued")), ("version 2: all five", V2)]
CALLS = {"second": "fields2", "damage": "damage", "kind": "kind", "issued": "issued"}


def reading_from(raw: dict, use=None) -> dict:
    return build_reading(raw["calls"], use)


def totals(scores: list):
    got = [o for s in scores for o in s["outcomes"].values() if o is not None]
    return len(got), got.count(RIGHT), got.count(WARNED), got.count(SILENT)


def report(split: str) -> str:
    items = notices(split)
    t = tag(split)
    note = []
    if split == "real":  # score the notices that have saved outputs: a publisher may have taken a file down since
        listed = len(items)
        items = [n for n in items if any((RAW / f"patram-{m}{t}" / f"{n['id']}.json").exists() for m in ("fp16", "4bit"))]
        left_out = json.loads(real.LABELS.read_text())["left_out_before_any_run"]
        note = [f"Real notices published by their issuers, not drawn by us. {len(items)} of the {listed} listed in "
                f"data/real/labels.json have saved outputs. {len(left_out)} more were found and left out before any run "
                f"because what they ask of the reader is a matter of opinion; they are listed in the same file.",
                "The addressee is not scored where a notice is addressed to a group of people."]
        if not items:
            return "\n".join([f"# Sunao evaluation, real set"] + note + ["No saved outputs yet."]) + "\n"
    by_id = {n["id"]: n for n in items}
    out = [f"# Sunao evaluation, {split} set: {len(items)} notices",
           f"{sum(bool(n['unreadable']) for n in items)} of them have a field covered or cut off; "
           f"looks: " + ", ".join(f"{k} {sum(n['look'] == k for n in items)}" for k in sorted({n['look'] for n in items}))] + note
    summary = {"split": split, "notices": len(items), "systems": {}}

    scored = {}
    for mode in ("fp16", "4bit"):
        raw = load(f"patram-{mode}{t}", items)
        if len(raw) < len(items):
            out.append(f"\n(no saved outputs for Patram 1.5 {mode} on all {len(items)} notices: {len(raw)} found)")
            continue
        run = json.loads((RAW / f"patram-{mode}{t}" / "_run.json").read_text())
        two = all("kind" in r["calls"] and "issued" in r["calls"] for r in raw.values())  # version 2 answers saved
        FULL = V2 if two else V1
        VARIANTS = VARIANTS_V1 + (VARIANTS_V2 if two else [])
        for _, use in VARIANTS:
            scored[(mode, use)] = [score_reading(by_id[i], reading_from(raw[i], use)) for i in by_id]
        scored[(mode, True)] = scored[(mode, FULL)]
        scores = scored[(mode, True)]
        name = {"fp16": "full weights (float16)", "4bit": "4-bit weights"}[mode]
        out.append(f"\n## Sunao{' version 2' if two else ''} on Patram 1.5, {name}\n")
        out.append(field_table(scores))
        if two and split in ("dev", "test"):
            out.append("\nVersion 2 was written after these pages had been seen, so the table above is not a test of "
                       "it. This set tested version 1, below; version 2 is tested on the test2 set.")
        if two:
            out.append(f"\n### Version 1 on the same pages, {name}\n")
            out.append(field_table(scored[(mode, V1)]))
        n, right, warned, silent = totals(scores)
        n0, right0, warned0, silent0 = totals(scored[(mode, ())])
        out.append("\nWhat each check adds (all fields):\n")
        rows = []
        for label, use in VARIANTS:
            nv, rv, wv, sv = totals(scored[(mode, use)])
            asked = ["fields"] + [CALLS[c] for c in use]
            secs_v = sum(sum(raw[i]["calls"][c]["seconds"] for c in asked) for i in by_id) / len(by_id)
            rows.append([label, pct(rv, nv), pct(wv, nv), pct(sv, nv), f"{secs_v:.1f}"])
        out.append(table(rows, ["what is asked of Patram", "right", "warned aloud", "silent error", "seconds a page"]) + "\n")
        hidden = [(s, f) for s in scores for f in by_id[s['id']]["unreadable"]]
        said = sum(s["outcomes"][f] == RIGHT for s, f in hidden)
        out.append(f"Covered or cut-off fields where Sunao said it could not read them: {pct(said, len(hidden))}.")
        leak = sum(len(s["leaks"]) for s in scores)
        private = sum(len(by_id[s["id"]]["private"]) for s in scores)
        out.append(f"Private details spoken: {leak} of {private} printed on the pages.")
        out.append(f"Seconds of speech until the instruction has been heard (median, at 160 words a minute): "
                   f"{median([s['instruction_seconds'] for s in scores])}; whole message: "
                   f"{median([s['total_seconds_spoken'] for s in scores])}.")

        secs = [sum(raw[i]["calls"][k]["seconds"] for k in ["fields"] + [CALLS[c] for c in FULL]) for i in by_id]
        first = [raw[i]["calls"]["fields"]["seconds"] for i in by_id]
        mean = sum(secs) / len(secs)
        price = PRICES["gpu_hour_usd"] * run["gpus_used"]
        cost = mean * 1000 / 3600 * price
        out.append(f"\nSpeed on {run['gpus_used']} x {run['gpus'][0]} ({mode}): {mean:.1f} s a page with all {len(FULL) + 1} questions "
                   f"({60 / mean:.1f} pages a minute), {sum(first) / len(first):.1f} s for the main reading alone; "
                   f"slowest page {max(secs):.1f} s; peak GPU memory {run['peak_gb']} GB; "
                   f"${cost:.2f} (Rs {cost * PRICES['inr_per_usd']:.0f}) per 1,000 pages at ${price:.2f} an hour.")
        summary["systems"][f"patram-{mode}"] = {
            "all_fields": dict(zip(["n", "right", "warned", "silent"], [n, right, warned, silent])),
            "main_reading_only": dict(zip(["n", "right", "warned", "silent"], [n0, right0, warned0, silent0])),
            "version": 2 if two else 1,
            "version_1": dict(zip(["n", "right", "warned", "silent"], totals(scored[(mode, V1)]))),
            "covered_fields": len(hidden), "covered_fields_said": said,
            "per_field": {f: {k: [s["outcomes"][f] for s in scores].count(k) for k in (RIGHT, WARNED, SILENT)} for f in FIELDS},
            "private_spoken": leak, "private_printed": private, "seconds_per_page": round(mean, 2),
            "pages_per_minute": round(60 / mean, 2), "usd_per_1000_pages": round(cost, 3), "gpus_used": run["gpus_used"],
            "gpu": run["gpus"][0], "peak_gb": run["peak_gb"],
            "instruction_seconds_median": median([s["instruction_seconds"] for s in scores]),
        }

    if ("fp16", True) in scored and ("4bit", True) in scored:
        out.append("\n## What 4-bit weights cost in accuracy\n")
        rows = []
        for f in FIELDS + ["all fields"]:
            cells = []
            for mode in ("fp16", "4bit"):
                got = [o for s in scored[(mode, True)] for k, o in s["outcomes"].items() if o is not None and f in (k, "all fields")]
                cells += [pct(got.count(RIGHT), len(got)), pct(got.count(SILENT), len(got))]
            rows.append([f] + cells)
        out.append(table(rows, ["field", "right, full", "silent error, full", "right, 4-bit", "silent error, 4-bit"]))

    # the page read out top to bottom
    aloud = {}
    tess = load(f"tesseract{t}", items)
    if len(tess) == len(items):
        aloud["Tesseract OCR read out"] = {i: tess[i]["text"] for i in by_id}
    for mode in ("fp16", "4bit"):
        raw = load(f"patram-{mode}{t}", items)
        if len(raw) == len(items) and all("plain" in r["calls"] for r in raw.values()):
            aloud[f"Patram 1.5 ({mode}) plain OCR read out"] = {i: raw[i]["calls"]["plain"]["text"] for i in by_id}
            break
    if aloud:
        out.append("\n## Against reading the page out from top to bottom\n")
        rows = []
        for name, texts in aloud.items():
            res = [score_read_aloud(by_id[i], texts[i]) for i in by_id]
            needing = [r for r in res if r["heard"]]
            private = sum(len(by_id[r["id"]]["private"]) for r in res)
            rows.append([name, pct(sum(r["complete"] for r in needing), len(needing)),
                         median([r["instruction_seconds"] for r in res if r["complete"]]),
                         median([r["total_seconds_spoken"] for r in res]),
                         f"{sum(len(r['leaks']) for r in res)} of {private}"])
            summary["systems"][name] = {"complete": sum(r["complete"] for r in needing), "needing": len(needing),
                                        "instruction_seconds_median": rows[-1][2], "private_spoken": sum(len(r["leaks"]) for r in res)}
        for mode in ("fp16", "4bit"):
            if (mode, True) in scored:
                scores = scored[(mode, True)]
                need = [(s, by_id[s["id"]]) for s in scores]
                complete = sum(all(s["outcomes"][f] == RIGHT for f in ("date", "amount")
                                   if n["truth"][f] is not None and f not in n["unreadable"])
                               for s, n in need if any(n["truth"][f] is not None and f not in n["unreadable"] for f in ("date", "amount")))
                needing = sum(any(n["truth"][f] is not None and f not in n["unreadable"] for f in ("date", "amount")) for s, n in need)
                private = sum(len(n["private"]) for s, n in need)
                rows.append([f"Sunao on Patram 1.5 ({mode})", pct(complete, needing),
                             median([s["instruction_seconds"] for s in scores]),
                             median([s["total_seconds_spoken"] for s in scores]),
                             f"{sum(len(s['leaks']) for s in scores)} of {private}"])
        out.append(table(rows, ["what the listener gets", "date and amount both heard correctly",
                                "seconds until heard (median)", "seconds of speech (median)", "private details spoken"]))
        out.append("\nFor the read-out rows, a value counts as heard when the printed date or amount appears in the "
                   "text; the listener still has to pick it out from the other dates and amounts on the page.")

    best = scored.get(("fp16", True)) or scored.get(("4bit", True))
    if best:
        out.append("\n## By how the page was captured, and by kind of notice (all fields)\n")
        for key in ("look", "type"):
            rows = []
            for value in sorted({n[key] for n in items}):
                part = [s for s in best if by_id[s["id"]][key] == value]
                n, right, warned, silent = totals(part)
                rows.append([value, len(part), pct(right, n), pct(warned, n), pct(silent, n)])
            out.append(table(rows, [key, "notices", "right", "warned aloud", "silent error"]) + "\n")
        out.append("## Every silent error\n")
        mode = "fp16" if ("fp16", True) in scored else "4bit"
        raw = load(f"patram-{mode}{t}", items)
        rows = []
        for s in best:
            notice = by_id[s["id"]]
            reading = reading_from(raw[s["id"]])
            for f, o in s["outcomes"].items():
                if o == SILENT:
                    want = "cannot be read (covered or cut off)" if f in notice["unreadable"] else notice["truth"][f]
                    rows.append([s["id"], notice["look"], f, str(reading["fields"].get(f)), str(want)])
        out.append(table(rows, ["notice", "look", "field", "Sunao said", "the page says"]) if rows else "None.")
        if split == "real":
            out.append("\n## What Sunao says for each real notice\n")
            for s in best:
                out.append(f"- **{s['id']}** ({by_id[s['id']]['source']['publisher']}): {s['speech']}")

    for mode in (() if split == "real" else ("fp16", "4bit")):
        bench = sroie.score(mode, RAW)
        if bench:
            out.append(f"\n## Public benchmark: SROIE receipts, first {bench['receipts']} of the test split, Patram 1.5 {mode}\n")
            rows = [[k, bench["exact"][k]["f1"], bench["exact"][k]["precision"], bench["exact"][k]["recall"],
                     bench["same value"][k]["f1"]] for k in sroie.KEYS + ["all four"]]
            out.append(table(rows, ["field", "F1, exact text", "precision", "recall", "F1, same value"]))
            summary["systems"][f"sroie-{mode}"] = bench

    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results" / f"summary-{split}.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n")
    text = "\n".join(out) + "\n"
    (ROOT / "results" / f"report-{split}.md").write_text(text)
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", nargs="+", choices=["4bit", "fp16"], help="run Patram 1.5 on this machine's GPU first")
    ap.add_argument("--split", default="test", choices=["test", "test2", "dev", "all", "real"])
    ap.add_argument("--keep", action="store_true", help="with --run: keep the answers already saved and ask only "
                                                        "the questions that have no saved answer yet")
    ap.add_argument("--plain", action="store_true", help="with --run: also save Patram's plain reading of each page")
    ap.add_argument("--only", nargs="+", help="with --run: only these notice ids")
    ap.add_argument("--sroie", type=int, default=0, metavar="N", help="with --run: also run the first N SROIE test receipts")
    args = ap.parse_args()
    if args.run:
        listed = real.fetch() if args.split == "real" else notices(args.split)
        items = [n for n in listed if not args.only or n["id"] in args.only]
        run_tesseract(items, tag(args.split), args.keep)
        for i, mode in enumerate(args.run):
            run_patram(mode, items, plain=args.plain and i == 0, sroie_count=args.sroie, tag=tag(args.split), keep=args.keep)
    for split in (["dev", "test", "test2"] if args.split == "all" else [args.split]):
        print(report(split))


if __name__ == "__main__":
    main()
