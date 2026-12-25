#!/usr/bin/env python3
"""Sunao's web app: a photo of a notice in, a short spoken message out.

    python app/server.py                 # Patram 1.5 on this machine's GPU (4-bit by default)
    python app/server.py --mode fp16     # full weights, needs two 16 GB GPUs or one 24 GB GPU
    python app/server.py --recorded      # no GPU: answers the sample notices from the saved model outputs

Open http://localhost:8000. Needs: pip install fastapi uvicorn python-multipart (and the gpu extras
from pyproject.toml unless --recorded).
"""
import argparse
import hashlib
import io
import json
import sys
import time
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi import FastAPI, File, Form, HTTPException, UploadFile  # noqa: E402
from fastapi.responses import FileResponse, JSONResponse  # noqa: E402
from fastapi.staticfiles import StaticFiles  # noqa: E402
from PIL import Image, ImageOps  # noqa: E402

from sunao import prompts, speech_hi  # noqa: E402
from sunao.notice import read_notice  # noqa: E402
from sunao.speech import scrub, speak_parts  # noqa: E402

DATA = ROOT / "data" / "notices"
MAX_SIDE = 1600  # phone photos are far larger than the model needs


class Recorded:
    """Stands in for the model on a machine without a GPU: replays what Patram 1.5 answered for the
    sample notices during the evaluation run. Any other photo is refused."""

    def __init__(self, folder: Path):
        self.calls = {}
        for label in json.loads((DATA / "labels.json").read_text()):
            saved = folder / f"{label['id']}.json"
            if saved.exists():
                digest = hashlib.sha256((DATA / label["file"]).read_bytes()).hexdigest()
                self.calls[digest] = json.loads(saved.read_text())["calls"]
        self.current, self.asked = None, 0

    def ask(self, image, prompt, max_new_tokens=0):
        calls = self.calls.get(self.current)
        key = {prompts.DAMAGE: "damage", prompts.PLAIN_OCR: "plain", prompts.KIND: "kind", prompts.ISSUED: "issued"}.get(prompt)
        if prompt == prompts.FIELDS:  # asked twice for a page: the photo, then its second view
            key = "fields" if self.asked == 0 else "fields2"
            self.asked += 1
        if calls is None or key is None or "fields" not in calls:
            raise HTTPException(503, "This copy of Sunao runs without the model and can only replay the sample notices.")
        return calls[key]  # KeyError for a check that was not saved for this page: that check is left out


def on_white(image):
    """A picture with a see-through background, put on white: dropping the transparency alone leaves it black."""
    image = ImageOps.exif_transpose(image)
    if image.mode in ("RGBA", "LA") or "transparency" in image.info:
        image = image.convert("RGBA")
        page = Image.new("RGB", image.size, "white")
        page.paste(image, mask=image.getchannel("A"))
        return page
    return image.convert("RGB")


def make_app(reader, mode: str) -> FastAPI:
    app = FastAPI(title="Sunao")
    pages = OrderedDict()  # the last few photos, so follow-up questions do not upload them again

    @app.get("/health")
    def health():
        return {"model": "bharatgenai/Patram1.5-7B", "mode": mode, "recorded": isinstance(reader, Recorded)}

    @app.post("/read")
    async def read(photo: UploadFile = File(...)):
        raw = await photo.read()
        try:
            image = on_white(Image.open(io.BytesIO(raw)))
        except Exception:
            raise HTTPException(400, "That file is not a picture.")
        image.thumbnail((MAX_SIDE, MAX_SIDE))
        key = hashlib.sha256(raw).hexdigest()
        if isinstance(reader, Recorded):
            reader.current, reader.asked = key, 0
        start = time.time()
        reading = read_notice(reader, image)
        instruction, context = speak_parts(reading)
        pages[key] = image
        while len(pages) > 8:
            pages.popitem(last=False)
        instruction_hi, context_hi = speech_hi.speak_parts(reading)
        return {"page": key, "instruction": " ".join(instruction), "context": " ".join(context),
                "hi": {"instruction": " ".join(instruction_hi), "context": " ".join(context_hi)},
                "fields": reading["fields"], "unsure": reading["unsure"], "cut_off": reading["cut_off"],
                "seconds": round(time.time() - start, 1)}

    @app.post("/ask")
    async def ask(page: str = Form(...), question: str = Form(...)):
        if page not in pages:
            raise HTTPException(404, "Take the photo again, I no longer have that page.")
        if isinstance(reader, Recorded):
            reader.current = None
        question = question.strip()[:300]
        answer = reader.ask(pages[page], prompts.ASK.format(question=question.replace('"', "'")), 120)
        return {"answer": scrub(answer["text"]) + ".", "seconds": answer["seconds"]}

    @app.post("/read_all")
    async def read_all(page: str = Form(...)):
        if page not in pages:
            raise HTTPException(404, "Take the photo again, I no longer have that page.")
        if isinstance(reader, Recorded):
            reader.current = None
        answer = reader.ask(pages[page], prompts.READ_ALL, 900)
        return {"text": answer["text"], "seconds": answer["seconds"]}

    @app.get("/samples")
    def samples():
        labels = json.loads((DATA / "labels.json").read_text())
        return [{"id": n["id"], "type": n["type"], "look": n["look"], "file": f"/notices/{n['file']}"} for n in labels]

    @app.exception_handler(Exception)
    async def failed(request, exc):
        return JSONResponse({"detail": "Something went wrong while reading. Please try again."}, status_code=500)

    app.mount("/notices", StaticFiles(directory=DATA), name="notices")
    static = Path(__file__).parent / "static"

    @app.get("/")
    def index():
        return FileResponse(static / "index.html")

    app.mount("/", StaticFiles(directory=static), name="static")
    return app


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mode", default="4bit", choices=["4bit", "fp16"])
    ap.add_argument("--recorded", action="store_true")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()
    if args.recorded:
        reader = Recorded(ROOT / "results" / "raw" / f"patram-{args.mode}")
    else:
        from sunao.patram import Patram
        from sunao.weights import fetch
        reader = Patram(fetch(), args.mode)
    import uvicorn
    uvicorn.run(make_app(reader, args.mode), host=args.host, port=args.port)


if __name__ == "__main__":
    main()
