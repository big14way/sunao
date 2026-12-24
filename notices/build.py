"""Draw the notices, photograph them badly on purpose, and write the answer file.

    python notices/build.py            # needs a Chromium binary (set CHROME_BIN) and Pillow

Output: data/notices/<id>.jpg and data/notices/labels.json. The images in the repository were made
by this script; it only needs running again if specs.py changes.
"""
import glob
import json
import os
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from skins import PAGE_H, PAGE_W, render  # noqa: E402
from specs import N  # noqa: E402

OUT = HERE.parent / "data" / "notices"


def chrome() -> str:
    found = os.environ.get("CHROME_BIN")
    if found:
        return found
    patterns = [
        "~/Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell",
        "~/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell",
        "/usr/bin/chromium", "/usr/bin/chromium-browser", "/usr/bin/google-chrome",
    ]
    for pattern in patterns:
        hits = sorted(glob.glob(os.path.expanduser(pattern)))
        if hits:
            return hits[-1]
    sys.exit("No Chromium found. Set CHROME_BIN to a Chromium or Chrome binary.")


def shoot(html: str, work: Path, name: str):
    """Return (page image, where each marked field sits)."""
    page = work / f"{name}.html"
    page.write_text(html, encoding="utf-8")
    png = work / f"{name}.png"
    common = ["--hide-scrollbars", "--force-device-scale-factor=1", f"--window-size={PAGE_W},{PAGE_H}",
              "--virtual-time-budget=2000"]
    subprocess.run([chrome(), f"--screenshot={png}", *common, page.as_uri()], check=True, capture_output=True)
    dom = subprocess.run([chrome(), "--dump-dom", *common, page.as_uri()], check=True, capture_output=True,
                         text=True).stdout
    found = re.search(r'<pre id="rects"[^>]*>(.*?)</pre>', dom, re.S)
    if not found:
        sys.exit("The browser did not return the page. This script needs Chrome or Chromium (headless); "
                 "other Chromium-based browsers may not support --dump-dom.")
    info = json.loads(found.group(1).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">"))
    return Image.open(png).convert("RGB"), info


def solve(a, b):
    """Gaussian elimination, enough for the 8 unknowns of a perspective warp."""
    n = len(a)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(m[r][col]))
        m[col], m[pivot] = m[pivot], m[col]
        for r in range(n):
            if r != col:
                factor = m[r][col] / m[col][col]
                m[r] = [x - factor * y for x, y in zip(m[r], m[col])]
    return [m[i][n] / m[i][i] for i in range(n)]


def warp(img: Image.Image, corners, size, fill):
    """Place img so that its four corners land on `corners` inside a canvas of `size`."""
    w, h = img.size
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    a, b = [], []
    for (x, y), (u, v) in zip(corners, src):  # canvas point -> source point
        a.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        a.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    coeffs = solve(a, b)
    mask = Image.new("L", img.size, 255).transform(size, Image.Transform.PERSPECTIVE, coeffs, Image.Resampling.BICUBIC)
    warped = img.transform(size, Image.Transform.PERSPECTIVE, coeffs, Image.Resampling.BICUBIC)
    canvas = Image.new("RGB", size, fill)
    canvas.paste(warped, (0, 0), mask)
    return canvas


def light(img: Image.Image, rng, strength: float):
    """Uneven light: one side of the picture darker than the other."""
    side = 2 * max(img.size)
    grad = Image.linear_gradient("L").resize((side, side)).rotate(rng.uniform(0, 360), Image.Resampling.BICUBIC)
    left, top = (side - img.width) // 2, (side - img.height) // 2
    inner = side // 4  # the middle half of the ramp, so no corner of the rotated square shows
    grad = grad.crop((inner, inner, side - inner, side - inner)).resize(img.size)
    grad = ImageOps.autocontrast(grad).point(lambda v: int(255 - strength * 255 + strength * v))
    return ImageChops.multiply(img, Image.merge("RGB", [grad] * 3))


def grain(img: Image.Image, sigma: float):
    noise = Image.effect_noise(img.size, sigma).convert("L")
    return ImageChops.overlay(img, Image.merge("RGB", [noise] * 3))


def photograph(img, rng, desk=(96, 84, 70), tilt=0.035, shade=0.35, blur=0.6, quality=72):
    w, h = img.size
    pad = int(w * 0.07)
    size = (w + 2 * pad, h + 2 * pad)
    j = lambda: rng.uniform(-tilt, tilt)  # noqa: E731
    corners = [(pad + j() * w, pad + j() * h), (pad + w + j() * w, pad + j() * h),
               (pad + w + j() * w, pad + h + j() * h), (pad + j() * w, pad + h + j() * h)]
    out = warp(img, corners, size, desk)
    out = light(out, rng, shade)
    out = out.filter(ImageFilter.GaussianBlur(blur))
    return grain(out, 6), quality


def look(img: Image.Image, how: str, rng):
    """Return (image, jpeg quality)."""
    if how == "scan":
        return img, 88
    if how == "photo":
        return photograph(img, rng)
    if how == "dim":
        out, _ = photograph(img, rng, desk=(52, 46, 40), shade=0.5, blur=0.8)
        return ImageEnhance.Brightness(out).enhance(0.72), 62
    if how == "tilted":
        out = img.rotate(rng.choice([-1, 1]) * rng.uniform(3.5, 6.5), Image.Resampling.BICUBIC, expand=True,
                         fillcolor=(232, 230, 224))
        return out.filter(ImageFilter.GaussianBlur(0.7)), 75
    if how == "photocopy":
        g = ImageOps.autocontrast(ImageOps.grayscale(img).filter(ImageFilter.GaussianBlur(0.6)))
        g = g.point(lambda v: 0 if v < 118 else (255 if v > 205 else int((v - 118) * 255 / 87)))
        out = grain(Image.merge("RGB", [g] * 3), 14)
        draw = ImageDraw.Draw(out)
        x = int(out.width * rng.uniform(0.2, 0.8))
        draw.line([(x, 0), (x + rng.randint(-6, 6), out.height)], fill=(60, 60, 60), width=1)  # drum streak
        return out, 70
    if how == "lowres":
        small = img.resize((int(img.width * 0.62), int(img.height * 0.62)), Image.Resampling.BILINEAR)
        return small, 58
    raise ValueError(how)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    labels, problems = [], []
    # python notices/build.py test2  builds only that set and keeps the other pages and labels as they are
    only = sys.argv[1] if len(sys.argv) > 1 else None
    kept = {x["id"]: x for x in json.loads((OUT / "labels.json").read_text(encoding="utf-8"))} if only else {}
    with tempfile.TemporaryDirectory() as tmp:
        for spec in N:
            if only and spec["split"] != only:
                if spec["id"] in kept:
                    labels.append(kept[spec["id"]])
                continue
            rng = random.Random(spec["id"])
            img, info = shoot(render(spec), Path(tmp), spec["id"])
            if info["height"] > PAGE_H:
                problems.append(f"{spec['id']}: page is {info['height']}px tall, over {PAGE_H}")
            keep = (0, 0, PAGE_W, PAGE_H)
            if spec["crop"]:
                # the photo misses part of the page: everything from the named field onwards
                side, field = spec["crop"]
                first = min((r for r in info["rects"] if r["f"] == field), key=lambda r: (r["y"], r["x"]))
                if side == "bottom":
                    keep = (0, 0, PAGE_W, first["y"] + first["h"] // 3)
                else:
                    keep = (0, 0, first["x"] + 14, PAGE_H)
                img = img.crop(keep)

            # a field is readable if at least one place it is printed is neither covered nor cut off
            readable, private = {}, []
            for rect in info["rects"]:
                inside = (rect["x"] >= keep[0] + 4 and rect["y"] >= keep[1] + 4 and
                          rect["x"] + rect["w"] <= keep[2] - 4 and rect["y"] + rect["h"] <= keep[3] - 4)
                ok = inside and not rect["hidden"]
                if rect["f"] == "p":
                    if ok:
                        private.append(rect["text"])
                else:
                    readable[rect["f"]] = readable.get(rect["f"], False) or ok

            truth = spec["truth"]
            fields = ["sender", "addressee", "date", "time", "place", "amount"]
            for f in fields:
                if truth[f] is not None and f not in readable:
                    problems.append(f"{spec['id']}: {f} has an answer but is not marked on the page")
                if truth[f] is None and f in readable:
                    problems.append(f"{spec['id']}: {f} is marked on the page but has no answer")
            unreadable = sorted(f for f in fields if truth[f] is not None and not readable.get(f, False))

            out, quality = look(img, spec["look"], rng)
            out.save(OUT / f"{spec['id']}.jpg", quality=quality)
            labels.append({
                "id": spec["id"], "file": f"{spec['id']}.jpg", "split": spec["split"], "type": spec["type"],
                "look": spec["look"], "cropped": bool(spec["crop"]), "covered": spec["hide"],
                "truth": {k: truth[k] for k in ["sender", "aliases", "addressee", "action", "date", "time", "place",
                                                "amount"]},
                "unreadable": unreadable, "private": sorted(set(private)),
                # the words as printed, for the plain-OCR baseline to be searched for
                "printed": {f: sorted({r["text"] for r in info["rects"] if r["f"] == f}) for f in ("date", "amount")
                            if truth[f] is not None},
            })
            print(f"{spec['id']:9s} {spec['split']:4s} {spec['look']:9s} {out.size[0]}x{out.size[1]} "
                  f"unreadable={unreadable}")
    (OUT / "labels.json").write_text(json.dumps(labels, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\n{len(labels)} notices, {sum(x['split'] == 'test' for x in labels)} test, "
          f"{sum(x['split'] == 'dev' for x in labels)} dev, {sum(x['split'] == 'test2' for x in labels)} test2")
    for p in problems:
        print("PROBLEM:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
