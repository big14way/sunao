"""Runs the Sunao evaluation on a free Kaggle GPU session (T4 x 2).

Settings are the four lines below. The code and the notices come from the public repository, or,
while the repository is still private, from a Kaggle dataset holding the same files.
"""
import os
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

RUN = ["fp16", "4bit"]      # which weights to run
SPLIT = "dev"               # dev, test or all
PLAIN = False               # also save Patram's plain reading of each page (slow)
REPO = ""                   # public git URL; empty = use the attached dataset

work = Path("/kaggle/working/sunao")
if work.exists():
    shutil.rmtree(work)
if REPO:
    subprocess.run(["git", "clone", "--depth", "1", REPO, str(work)], check=True)
else:
    hits = list(Path("/kaggle/input").rglob("sunao_src.tar")) or list(Path("/kaggle/input").rglob("run_eval.py"))
    if not hits:
        sys.exit("No source found under /kaggle/input")
    if hits[0].suffix == ".tar":
        work.mkdir(parents=True)
        with tarfile.open(hits[0]) as tar:
            tar.extractall(work)
    else:
        shutil.copytree(hits[0].parent.parent, work)

subprocess.run([sys.executable, "-m", "pip", "install", "-q", "transformers==4.57.6", "accelerate", "einops",
                "bitsandbytes", "huggingface_hub"], check=True)
if not shutil.which("tesseract"):
    subprocess.run("apt-get install -y -qq tesseract-ocr tesseract-ocr-hin > /dev/null 2>&1", shell=True)

cmd = [sys.executable, "eval/run_eval.py", "--run", *RUN, "--split", SPLIT] + (["--plain"] if PLAIN else [])
done = subprocess.run(cmd, cwd=work, env={**os.environ, "PYTHONUNBUFFERED": "1"})
shutil.make_archive("/kaggle/working/results", "zip", work / "results")
shutil.rmtree(work)  # leave only the results in the notebook's output
sys.exit(done.returncode)
