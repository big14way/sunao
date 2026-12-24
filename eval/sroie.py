"""Public benchmark: SROIE (ICDAR 2019 scanned receipts), key information extraction.

Each receipt has four answers: company, date, address, total. They line up with what Sunao reads
from a notice: who sent it, a date and an amount. The receipts are downloaded when the script runs
from the copy at huggingface.co/datasets/jsdnrs/ICDAR2019-SROIE (pinned commit, CC BY 4.0 per its
card); none are stored in this repository. We use the first COUNT receipts of the test split.

Two scores are printed. "Exact" follows the competition's rule: a field is right only if the text
equals the answer. "Same value" is ours and more lenient: dates count if they are the same day,
totals if they are the same number, names and addresses if they match apart from punctuation.
"""
import io
import json
import re
from pathlib import Path

from sunao.parse import parse_amount, parse_date, parse_json

REPO, REVISION, FILE = "jsdnrs/ICDAR2019-SROIE", "bffe40c26759f3376ec2b3ae9031dbba54cd587c", "data/test-00000-of-00001.parquet"
KEYS = ["company", "date", "address", "total"]
PROMPT = ("Extract the company name, the date of the receipt, the company's address and the total amount paid as JSON "
          'with the keys "company", "date", "address" and "total". Copy each value exactly as it is printed on the '
          "receipt. Use null for a value that is not printed.")


def receipts(count: int):
    import pyarrow.parquet as pq
    from huggingface_hub import hf_hub_download
    from PIL import Image

    path = hf_hub_download(REPO, FILE, repo_type="dataset", revision=REVISION)
    table = pq.ParquetFile(path)
    done = 0
    for batch in table.iter_batches(batch_size=16, columns=["image", "key", "entities"]):
        for row in batch.to_pylist():
            if done >= count:
                return
            done += 1
            yield row["key"], Image.open(io.BytesIO(row["image"]["bytes"])).convert("RGB"), row["entities"]


def run(reader, mode: str, count: int, raw_root: Path):
    out = raw_root / f"sroie-{mode}"
    out.mkdir(parents=True, exist_ok=True)
    for i, (key, image, answers) in enumerate(receipts(count), 1):
        call = reader.ask(image, PROMPT, 200)
        (out / f"{key}.json").write_text(json.dumps({"key": key, "answers": answers, "call": call}, indent=1,
                                                    ensure_ascii=False))
        if i % 10 == 0:
            print(f"[sroie {mode}] {i}/{count}", flush=True)


def tidy(text) -> str:
    return re.sub(r"\s+", " ", str(text)).strip().upper()


def loose(text) -> str:
    return re.sub(r"[^A-Z0-9]+", "", str(text).upper())


def same_value(key: str, got, want) -> bool:
    if key == "date":
        return parse_date(got) is not None and parse_date(got) == parse_date(want)
    if key == "total":
        a, b = parse_amount(got), parse_amount(want)
        return isinstance(a, float) and isinstance(b, float) and abs(a - b) < 0.005
    return loose(got) == loose(want)


def score(mode: str, raw_root: Path):
    files = sorted((raw_root / f"sroie-{mode}").glob("*.json"))
    if not files:
        return None
    counts = {rule: {k: [0, 0, 0] for k in KEYS} for rule in ("exact", "same value")}  # right, given, wanted
    for f in files:
        saved = json.loads(f.read_text())
        got = parse_json(saved["call"]["text"]) or {}
        for k in KEYS:
            want, have = saved["answers"].get(k), got.get(k)
            given = have is not None and str(have).strip() != ""
            wanted = want is not None and str(want).strip() != ""
            for rule, test in (("exact", lambda: tidy(have) == tidy(want)), ("same value", lambda: same_value(k, have, want))):
                c = counts[rule][k]
                c[1] += given
                c[2] += wanted
                c[0] += bool(given and wanted and test())
    result = {"receipts": len(files)}
    for rule, per_key in counts.items():
        result[rule] = {}
        total = [0, 0, 0]
        for k in list(per_key) + ["all four"]:
            if k == "all four":
                right, given, wanted = total
            else:
                right, given, wanted = per_key[k]
                total = [total[0] + right, total[1] + given, total[2] + wanted]
            p, r = (right / given if given else 0), (right / wanted if wanted else 0)
            result[rule][k] = {"precision": round(100 * p, 1), "recall": round(100 * r, 1),
                               "f1": round(100 * 2 * p * r / (p + r), 1) if p + r else 0.0}
    return result
