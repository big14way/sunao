"""Photo of a notice in, checked reading out.

Three questions go to Patram 1.5 for each page:
  1. the main reading (prompts.FIELDS) of the photo as taken;
  2. the same reading of a second view of the photo (contrast stretched, sharpened, enlarged if small);
  3. the condition of the page (prompts.DAMAGE): which printed values are covered, and whether an
     edge of the page is outside the photo.
A date, amount or time is spoken plainly only if both readings give it and the page-condition
answer does not list it as hidden.
"""
import re

from . import prompts
from .parse import UNREADABLE, parse_fields, parse_json
from .speech import speak

CHECKED = ("date", "amount", "time")
EXPECTED = {"pay": ("amount", "date"), "go": ("date", "time", "place"), "submit": ("date",), "collect": ("date",)}

# which field a printed label belongs to; the first match wins
LABEL_WORDS = [
    ("time", ["time", "समय", "samay"]),
    ("date", ["date", " dt", "तिथि", "दिनांक", "तारीख", "tarikh", "tithi", "dinank", "on or before", "pay by", "collect by"]),
    ("amount", ["amount", "amt", "payable", "total", "balance", "राशि", "rashi", "dues", "due", "rs", "₹", "fee",
                "cash on delivery", "premium", "kist"]),
]


def field_of_label(label: str):
    text = " " + re.sub(r"[^\w\u0900-\u097F₹]+", " ", str(label).lower()) + " "
    for field, words in LABEL_WORDS:
        if any(w in text for w in words):
            return field
    return None


def parse_damage(text: str) -> dict:
    """{"hidden": fields whose printed value is covered, "cut_off": side of the page outside the photo or None}"""
    data = parse_json(text)
    if not isinstance(data, dict):
        return {"hidden": [], "cut_off": None, "labels": []}
    labels = data.get("hidden") if isinstance(data.get("hidden"), list) else []
    side = str(data.get("cut_off") or "none").strip().lower()
    return {"hidden": sorted({f for f in map(field_of_label, labels) if f}), "labels": [str(x) for x in labels],
            "cut_off": side if side in ("left", "right", "top", "bottom") else None}


def same(a, b) -> bool:
    if isinstance(a, float) and isinstance(b, float):
        return abs(a - b) < 0.005
    return a == b


def combine(first: dict, second: dict = None, damage: dict = None) -> dict:
    """Put the main reading, the second reading and the page-condition answer together.

    Where the two readings differ, Sunao says both values and asks the listener to have them checked.
    Where either reading or the page-condition answer says a value cannot be read, Sunao says so.
    """
    out, unsure = dict(first), {}
    if second is not None:
        if first.get("action") != second.get("action"):
            unsure["action"] = [first.get("action"), second.get("action")]
        for field in CHECKED:
            a, b = first.get(field), second.get(field)
            if same(a, b):
                continue
            if UNREADABLE in (a, b):
                out[field] = UNREADABLE
            else:
                unsure[field] = [a, b]
    cut_off = None
    if damage is not None:
        cut_off = damage["cut_off"]
        for field in damage["hidden"]:
            if field in EXPECTED.get(out.get("action"), ()) or out.get(field) is not None:
                out[field] = UNREADABLE
                unsure.pop(field, None)
        if cut_off:  # what the notice should give but the photo does not show
            for field in EXPECTED.get(out.get("action"), ()):
                if out.get(field) is None and field != "place":
                    out[field] = UNREADABLE
            if out.get("action") == "none":
                unsure.setdefault("action", ["none", None])
    if out.get("action") == "none" and "action" not in unsure:
        for field in ("date", "time", "place", "amount"):  # dates and amounts on the page are not instructions
            out[field] = None
            unsure.pop(field, None)
    return {"fields": out, "unsure": unsure, "cut_off": cut_off}


def second_view(image):
    """The same page, contrast stretched, sharpened and, if small, enlarged: a second look that does
    not share the first one's exact pixels."""
    from PIL import Image, ImageFilter, ImageOps

    view = ImageOps.autocontrast(image.convert("RGB"), cutoff=1)
    if max(view.size) < 1100:
        view = view.resize((int(view.width * 1.5), int(view.height * 1.5)), Image.Resampling.LANCZOS)
    return view.filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=2))


def ask_all(reader, image) -> dict:
    """Every question Sunao puts to Patram for one page, with the answers as the model wrote them."""
    return {"fields": reader.ask(image, prompts.FIELDS, 320),
            "fields2": reader.ask(second_view(image), prompts.FIELDS, 320),
            "damage": reader.ask(image, prompts.DAMAGE, 120)}


def reading_from(calls: dict, use=("second", "damage")) -> dict:
    """use: which checks to apply; leaving one out shows what it contributes."""
    first = parse_fields(calls["fields"]["text"])
    second = parse_fields(calls["fields2"]["text"]) if "second" in use and "fields2" in calls else None
    damage = parse_damage(calls["damage"]["text"]) if "damage" in use and "damage" in calls else None
    reading = combine(first, second, damage)
    reading["first"] = first
    reading["speech"] = speak(reading)
    return reading


def read_notice(reader, image) -> dict:
    """reader: anything with ask(image, prompt, max_new_tokens) -> {"text", "seconds", ...}"""
    calls = ask_all(reader, image)
    reading = reading_from(calls)
    reading["calls"] = calls
    reading["seconds"] = round(sum(c["seconds"] for c in calls.values()), 2)
    return reading
