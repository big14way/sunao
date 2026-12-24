"""Runs the Sunao evaluation on a free Kaggle GPU session (T4 x 2).

Settings are the six lines below. The code and the notices come from the public repository at the
commit named there.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

RUN = ["fp16", "4bit"]      # which weights to run
SPLIT = "all"               # dev, test, all (dev and test), or real (the real notices, downloaded first)
PLAIN = True                # also save Patram's plain reading of each page, for the comparison
SROIE = 150                 # how many SROIE test receipts to run (0 = none)
REPO = "https://github.com/big14way/sunao"
COMMIT = "278c31cfa6c4c17d055eb9d9845c105849971dda"             # the commit the results were made from

work = Path("/kaggle/working/sunao")
if work.exists():
    shutil.rmtree(work)
subprocess.run(["git", "clone", "-q", REPO, str(work)], check=True)
subprocess.run(["git", "checkout", "-q", COMMIT], cwd=work, check=True)
commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=work, capture_output=True, text=True).stdout.strip()
shutil.rmtree(work / "results", ignore_errors=True)  # results are made here, not taken from the repository
(work / "results").mkdir()
(work / "results" / ("source-real.json" if SPLIT == "real" else "source.json")).write_text(json.dumps({"repository": REPO, "commit": commit}, indent=1))

subprocess.run([sys.executable, "-m", "pip", "install", "-q", "transformers==4.57.6", "accelerate", "einops",
                "bitsandbytes", "huggingface_hub", "pypdfium2"], check=True)
if not shutil.which("tesseract"):
    subprocess.run("apt-get install -y -qq tesseract-ocr tesseract-ocr-hin > /dev/null 2>&1", shell=True)

cmd = [sys.executable, "eval/run_eval.py", "--run", *RUN, "--split", SPLIT, "--sroie", str(SROIE)] + (["--plain"] if PLAIN else [])
done = subprocess.run(cmd, cwd=work, env={**os.environ, "PYTHONUNBUFFERED": "1"})
shutil.make_archive("/kaggle/working/results", "zip", work / "results")
shutil.rmtree(work)  # leave only the results in the notebook's output
sys.exit(done.returncode)
