"""Runs the Sunao web app on a free Kaggle GPU session and gives it a public https address for a
limited time, so it can be opened on a phone. Used for the demo; not a permanent host.

The address is printed in the log and, if TOPIC is set, also posted to https://ntfy.sh/<TOPIC>.
"""
import os
import re
import shutil
import subprocess
import sys
import tarfile
import time
import urllib.request
from pathlib import Path

MODE = "4bit"
MINUTES = 90
TOPIC = ""                  # optional ntfy.sh topic to announce the address on
REPO = ""                   # public git URL; empty = use the attached dataset

work = Path("/kaggle/working/sunao")
if work.exists():
    shutil.rmtree(work)
if REPO:
    subprocess.run(["git", "clone", "--depth", "1", REPO, str(work)], check=True)
else:
    hits = list(Path("/kaggle/input").rglob("sunao_src.tar")) or list(Path("/kaggle/input").rglob("run_eval.py"))
    if hits[0].suffix == ".tar":
        work.mkdir(parents=True)
        with tarfile.open(hits[0]) as tar:
            tar.extractall(work)
    else:
        shutil.copytree(hits[0].parent.parent, work)

subprocess.run([sys.executable, "-m", "pip", "install", "-q", "transformers==4.57.6", "accelerate", "einops",
                "bitsandbytes", "huggingface_hub", "fastapi", "uvicorn", "python-multipart"], check=True)
tunnel_bin = Path("/kaggle/working/cloudflared")
urllib.request.urlretrieve(
    "https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64", tunnel_bin)
tunnel_bin.chmod(0o755)

server = subprocess.Popen([sys.executable, "app/server.py", "--mode", MODE, "--host", "127.0.0.1", "--port", "8000"],
                          cwd=work, env={**os.environ, "PYTHONUNBUFFERED": "1"})
for _ in range(120):  # wait for the model to load
    try:
        urllib.request.urlopen("http://127.0.0.1:8000/health", timeout=3)
        break
    except Exception:
        if server.poll() is not None:
            sys.exit("The app stopped while starting.")
        time.sleep(5)

tunnel = subprocess.Popen([str(tunnel_bin), "tunnel", "--url", "http://127.0.0.1:8000", "--no-autoupdate"],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
address = None
for line in tunnel.stdout:
    found = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", line)
    if found:
        address = found.group(0)
        break
print("Sunao is at", address, flush=True)
if TOPIC and address:
    urllib.request.urlopen(urllib.request.Request(f"https://ntfy.sh/{TOPIC}", data=address.encode()), timeout=20)

end = time.time() + MINUTES * 60
while time.time() < end and server.poll() is None:
    time.sleep(20)
tunnel.terminate()
server.terminate()
shutil.rmtree(work, ignore_errors=True)
tunnel_bin.unlink(missing_ok=True)
