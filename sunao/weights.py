"""Get the Patram 1.5 weights and prove they are the official ones.

The official repository (bharatgenai/Patram1.5-7B) is gated. With HF_TOKEN set, the files come from
there. Without it they come from a public copy pinned to one commit. Either way every file is
checked against the sizes and hashes of the official release before anything is loaded, so the
model that runs is the official Patram 1.5 at revision 02bef1fe.
"""
import hashlib
import json
import os
import sys
from pathlib import Path

MANIFEST = json.loads((Path(__file__).with_name("official_files.json")).read_text())


def file_hash(path: Path, expected: str) -> str:
    size = path.stat().st_size
    h = hashlib.sha256() if len(expected) == 64 else hashlib.sha1(f"blob {size}\0".encode())
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 24), b""):
            h.update(chunk)
    return h.hexdigest()


def verify(folder: Path) -> list:
    """Names of files that are missing or differ from the official release."""
    bad = []
    for name, want in MANIFEST["files"].items():
        p = folder / name
        if not p.exists() or p.stat().st_size != want["size"] or file_hash(p, want["hash"]) != want["hash"]:
            bad.append(name)
    return bad


def fetch() -> Path:
    from huggingface_hub import snapshot_download

    token = os.environ.get("HF_TOKEN")
    if token:
        repo, revision = MANIFEST["repo"], MANIFEST["revision"]
    else:
        repo, revision = MANIFEST["public_copy"]["repo"], MANIFEST["public_copy"]["revision"]
    folder = Path(snapshot_download(repo, revision=revision, allow_patterns=list(MANIFEST["files"]), token=token))
    bad = verify(folder)
    if bad:
        sys.exit(f"These files differ from the official Patram 1.5 release, nothing was loaded: {bad}")
    print(f"Patram 1.5: {len(MANIFEST['files'])} files from {repo} match the official release "
          f"{MANIFEST['revision'][:8]}.", flush=True)
    return folder
