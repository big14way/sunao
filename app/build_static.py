#!/usr/bin/env python3
"""Builds a copy of the web app that needs no server and no GPU, for a demo link.

    python app/build_static.py             # writes site/
    python app/build_static.py --mode fp16

It holds the page, the sample notices and what Patram 1.5 answered for each of them in the
evaluation run (results/raw/patram-<mode>). Nothing is read by a model on that page: choosing a
sample replays its saved answer through the same code that builds the spoken message in the app.
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from sunao import speech_hi  # noqa: E402
from sunao.notice import reading_from  # noqa: E402
from sunao.speech import speak_parts  # noqa: E402

DATA = ROOT / "data" / "notices"
REPO = "https://github.com/big14way/sunao"


def build(mode: str, out: Path, space: str = "") -> int:
    raw = ROOT / "results" / "raw" / f"patram-{mode}"
    run = json.loads((raw / "_run.json").read_text())
    results, samples = {}, []
    for label in json.loads((DATA / "labels.json").read_text()):
        saved = raw / f"{label['id']}.json"
        if not saved.exists():
            continue
        calls = json.loads(saved.read_text())["calls"]
        reading = reading_from(calls)
        instruction, context = speak_parts(reading)
        instruction_hi, context_hi = speech_hi.speak_parts(reading)
        results[label["id"]] = {
            "page": label["id"], "instruction": " ".join(instruction), "context": " ".join(context),
            "hi": {"instruction": " ".join(instruction_hi), "context": " ".join(context_hi)},
            "fields": reading["fields"], "unsure": reading["unsure"], "cut_off": reading["cut_off"],
            "seconds": round(sum(c["seconds"] for k, c in calls.items() if k != "plain"), 1),
        }
        if "read_all" in calls:
            results[label["id"]]["all"] = calls["read_all"]["text"]
        samples.append({"id": label["id"], "type": label["type"], "look": label["look"], "file": f"notices/{label['file']}"})

    if out.exists():
        shutil.rmtree(out)
    (out / "notices").mkdir(parents=True)
    shutil.copy(ROOT / "app" / "static" / "index.html", out / "index.html")
    for s in samples:
        shutil.copy(DATA / Path(s["file"]).name, out / s["file"])
    gpu = ("one " if run["gpus_used"] == 1 else f"{run['gpus_used']} x ") + run["gpus"][0]
    (out / "recorded.json").write_text(json.dumps(
        {"model": "bharatgenai/Patram1.5-7B", "mode": mode, "gpu": gpu, "repo": REPO, "samples": samples,
         "results": results,
         # a Hugging Face Space that reads a visitor's own photo live; the samples stay on their saved answers
         "live": {"space": space, "root": "https://" + space.replace("/", "-") + ".hf.space"} if space else None},
        ensure_ascii=False))
    return len(samples)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mode", default="4bit", choices=["4bit", "fp16"])
    ap.add_argument("--out", default=str(ROOT / "site"))
    ap.add_argument("--space", default="alanmik/sunao",
                    help="Hugging Face Space that reads a visitor's own photo live ('' for none)")
    args = ap.parse_args()
    print(f"{build(args.mode, Path(args.out), args.space)} sample notices written to {args.out}")


if __name__ == "__main__":
    main()
