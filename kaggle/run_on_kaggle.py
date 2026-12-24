"""Runs the Sunao evaluation on a free Kaggle GPU session (T4 x 2).

Settings are the seven lines below. The code and the notices come from the public repository at the
commit named there.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

RUN = ["fp16", "4bit"]      # which weights to run
SPLIT = "all"               # dev, test, test2, all (those three), or real (the real notices, downloaded first)
PLAIN = True                # also save Patram's plain reading of each page, for the comparison
SROIE = 0                   # how many SROIE test receipts to run (0 = none; the 150 of the first run are kept)
KEEP = True                 # keep the answers saved in the repository and ask only the questions not answered yet
REPO = "https://github.com/big14way/sunao"
COMMIT = "af947468d2821bf0fb172adc126ae6a0b72ed36f"             # the commit the results were made from

work = Path("/kaggle/working/sunao")
if work.exists():
    shutil.rmtree(work)
subprocess.run(["git", "clone", "-q", REPO, str(work)], check=True)
subprocess.run(["git", "checkout", "-q", COMMIT], cwd=work, check=True)
commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=work, capture_output=True, text=True).stdout.strip()
source = work / "results" / ("source-real.json" if SPLIT == "real" else "source.json")
record = {"repository": REPO, "commit": commit}
if KEEP:  # the answers of an earlier run stay; this run adds the missing ones
    record["earlier"] = json.loads(source.read_text()) if source.exists() else None
else:  # every answer is made here, none is taken from the repository
    shutil.rmtree(work / "results", ignore_errors=True)
    (work / "results").mkdir()
source.write_text(json.dumps(record, indent=1))

subprocess.run([sys.executable, "-m", "pip", "install", "-q", "transformers==4.57.6", "accelerate", "einops",
                "bitsandbytes", "huggingface_hub", "pypdfium2"], check=True)
if not shutil.which("tesseract"):
    subprocess.run("apt-get install -y -qq tesseract-ocr tesseract-ocr-hin > /dev/null 2>&1", shell=True)

cmd = ([sys.executable, "eval/run_eval.py", "--run", *RUN, "--split", SPLIT, "--sroie", str(SROIE)]
       + (["--plain"] if PLAIN else []) + (["--keep"] if KEEP else []))
done = subprocess.run(cmd, cwd=work, env={**os.environ, "PYTHONUNBUFFERED": "1"})
shutil.make_archive("/kaggle/working/results", "zip", work / "results")
shutil.rmtree(work)  # leave only the results in the notebook's output
sys.exit(done.returncode)
