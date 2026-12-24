"""Photo of a notice in, checked reading out.

Five questions go to Patram 1.5 for each page. Version 1 asked the first three:
  1. the main reading (prompts.FIELDS) of the photo as taken;
  2. the same reading of a second view of the photo (contrast stretched, sharpened, enlarged if small);
  3. the condition of the page (prompts.DAMAGE): which printed values are covered, and whether an
     edge of the page is outside the photo.
A date, amount or time is spoken plainly only if both readings give it and the page-condition
answer does not list it as hidden.
Version 2 adds two short questions, after the first test showed what version 1 let through:
  4. what kind of paper this is (prompts.KIND): a bill, a receipt, an appointment, a request for
     documents, something to pick up, or information. If that does not fit the instruction of the
     main reading, Sunao says it is not sure what the notice asks.
  5. the date the page was issued (prompts.ISSUED). A date to act on that is not later than the day
     the page was written is the letter's own date read by mistake, so Sunao says it could not
     read the date.
"""
import re

from . import prompts
from .parse import UNREADABLE, parse_date, parse_fields, parse_json
from .speech import speak

V1 = ("second", "damage")
V2 = ("second", "damage", "kind", "issued")
ACTION_OF_KIND = {"BILL": "pay", "RECEIPT": "none", "INFORMATION": "none", "APPOINTMENT": "go", "DOCUMENTS": "submit",
                  "COLLECT": "collect", "PICKUP": "collect"}


def parse_kind(text: str):
    """The action that goes with the kind of paper Patram named, or None if it named none."""
    found = re.search("|".join(ACTION_OF_KIND), str(text).upper())
    return ACTION_OF_KIND[found.group(0)] if found else None


def parse_issued(text: str):
    """(date the page was issued or None, whether Patram marked what it looked at as illegible)"""
    text = str(text)
    return parse_date(re.sub(r"<[^>]*>", " ", text)), "illegible" in text.lower()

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


def combine(first: dict, second: dict = None, damage: dict = None, kind: str = None, issued: tuple = None) -> dict:
    """Put the main reading and the answers of the checks together.

    Where the two readings differ, Sunao says both values and asks the listener to have them checked.
    Where either reading or the page-condition answer says a value cannot be read, Sunao says so.
    kind: the action that fits the kind of paper (version 2); issued: parse_issued's answer (version 2).
    """
    out, unsure = dict(first), {}
    if kind is not None and kind != out.get("action"):
        if out.get("action") == "none":  # the main reading filled in the date and place of something to do
            out["action"] = kind
        unsure["action"] = [out.get("action"), kind if kind != out.get("action") else "none"]
    if second is not None:
        if first.get("action") != second.get("action") and "action" not in unsure:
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
    if issued is not None and out.get("action") != "none":
        day, illegible = issued
        date = out.get("date")
        if isinstance(date, str) and date != UNREADABLE and "date" not in unsure and (illegible or (day and date <= day)):
            out["date"] = UNREADABLE  # what was read is the day the page was written, or a date on the page is covered
    if kind is not None or issued is not None:
        if out.get("action") == "submit" and "action" not in unsure:
            out["amount"] = None  # an amount on a request for documents is not something to pay
            unsure.pop("amount", None)
    return {"fields": out, "unsure": unsure, "cut_off": cut_off}


def second_view(image):
    """The same page, contrast stretched, sharpened and, if small, enlarged: a second look that does
    not share the first one's exact pixels."""
    from PIL import Image, ImageFilter, ImageOps

    view = ImageOps.autocontrast(image.convert("RGB"), cutoff=1)
    if max(view.size) < 1100:
        view = view.resize((int(view.width * 1.5), int(view.height * 1.5)), Image.Resampling.LANCZOS)
    return view.filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=2))


QUESTIONS = {"fields": (prompts.FIELDS, 320), "fields2": (prompts.FIELDS, 320), "damage": (prompts.DAMAGE, 120),
             "kind": (prompts.KIND, 8), "issued": (prompts.ISSUED, 24)}


def ask_all(reader, image, have: dict = None) -> dict:
    """Every question Sunao puts to Patram for one page, with the answers as the model wrote them.
    have: answers already saved for this page; only the questions missing from it are asked."""
    calls = dict(have or {})
    for name, (prompt, tokens) in QUESTIONS.items():
        if name not in calls:
            try:
                calls[name] = reader.ask(second_view(image) if name == "fields2" else image, prompt, tokens)
            except KeyError:  # a reader that replays saved answers has none for this check
                if name == "fields":
                    raise
    return calls


def reading_from(calls: dict, use=None) -> dict:
    """use: which checks to apply (default: every check with a saved answer); leaving one out shows
    what it contributes."""
    if use is None:
        use = V2 if "kind" in calls and "issued" in calls else V1
    first = parse_fields(calls["fields"]["text"])
    second = parse_fields(calls["fields2"]["text"]) if "second" in use and "fields2" in calls else None
    damage = parse_damage(calls["damage"]["text"]) if "damage" in use and "damage" in calls else None
    kind = parse_kind(calls["kind"]["text"]) if "kind" in use and "kind" in calls else None
    issued = parse_issued(calls["issued"]["text"]) if "issued" in use and "issued" in calls else None
    reading = combine(first, second, damage, kind, issued)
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
