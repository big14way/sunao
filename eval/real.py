"""Real notices: pages published openly by their issuers, used as a second test set.

The 48 notices under data/notices were drawn by us. This set was not: it is a bank's sample card
statement, a masked electricity bill, a model bill from a research report and eight public notices
(fees, a court notice, a press note and others). data/real/labels.json lists each one with where
it was published, the hash of the file, and the answers written from the page before any run. It
also lists the documents that were found and left out, with the reason.

The files are not stored in this repository. fetch() downloads each one from its publisher, checks
the hash, and saves the page as an image under data/real/pages (ignored by git). A file that can
no longer be downloaded, or that has changed, is skipped and named.
"""
import hashlib
import io
import json
import ssl
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABELS = ROOT / "data" / "real" / "labels.json"
PAGES = ROOT / "data" / "real" / "pages"
MAX_SIDE = 2000
AGENT = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"


def labels() -> list:
    """The notices, each with "file" set to where its page image is (or will be) saved."""
    notices = json.loads(LABELS.read_text())["notices"]
    for n in notices:
        n["file"] = str(PAGES / f"{n['id']}.png")
    return notices


def download(url: str) -> bytes:
    request = urllib.request.Request(url.replace(" ", "%20"), headers={"User-Agent": AGENT})
    try:
        return urllib.request.urlopen(request, timeout=180).read()
    except (ssl.SSLError, urllib.error.URLError) as err:
        if not isinstance(getattr(err, "reason", err), ssl.SSLError):
            raise
        # Several public offices serve an incomplete certificate chain. The file is still checked
        # against its recorded hash, so a wrong file cannot get through.
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        return urllib.request.urlopen(request, timeout=180, context=context).read()


def page_image(data: bytes, page: int):
    from PIL import Image

    if data[:5] == b"%PDF-":
        import pypdfium2

        pdf = pypdfium2.PdfDocument(data)
        image = pdf[page - 1].render(scale=150 / 72).to_pil()  # 150 dots an inch, white background
    else:
        image = Image.open(io.BytesIO(data))
    image = image.convert("RGB")
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    return image


def fetch() -> list:
    """Download what is missing. Returns the notices whose page image is available."""
    PAGES.mkdir(parents=True, exist_ok=True)
    ready = []
    for n in labels():
        target, source = Path(n["file"]), n["source"]
        if not target.exists():
            try:
                data = download(source["url"])
            except Exception as err:
                print(f"real: {n['id']} could not be downloaded ({type(err).__name__}: {err}), skipped", flush=True)
                continue
            if hashlib.sha256(data).hexdigest() != source["sha256"]:
                print(f"real: {n['id']} has changed at its publisher (hash differs), skipped", flush=True)
                continue
            page_image(data, source.get("page", 1)).save(target)
        ready.append(n)
    print(f"real: {len(ready)} of {len(labels())} notices available", flush=True)
    return ready


if __name__ == "__main__":
    fetch()
