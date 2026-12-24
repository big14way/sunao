"""What Sunao says: what to do and by when first, then who sent it. Fixed sentences, filled from
checked values, so nothing the model wrote freely is spoken except the sender, the place and the
few words saying what the notice is."""
import re

from .parse import MONTH_NAMES, UNREADABLE

WORDS_PER_MINUTE = 160  # a calm reading speed, used to turn word counts into seconds

NAMES = {"date": "the date", "time": "the time", "amount": "the amount", "place": "the place",
         "sender": "who sent it", "addressee": "who it is addressed to", "action": "what you have to do"}


def say_date(iso: str) -> str:
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTH_NAMES[int(m) - 1]} {y}"


def say_time(hhmm: str) -> str:
    h, m = int(hhmm[:2]), int(hhmm[3:])
    part = "in the morning" if h < 12 else ("in the afternoon" if h < 17 else "in the evening")
    h12 = h % 12 or 12
    return f"{h12}:{m:02d} {part}" if m else f"{h12} o'clock {part}"


def say_amount(amount: float) -> str:
    rupees, paise = int(amount), round((amount - int(amount)) * 100)
    text = f"{rupees:,} rupees"
    return f"{text} and {paise} paise" if paise else text


def scrub(text: str) -> str:
    """Last line of defence for the free-text parts: drop anything that looks like an account or phone number."""
    text = re.sub(r"\b(?:\d[\s\-/]?){6,}\d\b", "number left out", text)
    if text.isupper():  # capitals are read out letter by letter by some voices
        text = text.title()
    return re.sub(r"\s+", " ", text).strip(" .")


def has(value) -> bool:
    return value is not None and value != UNREADABLE


def speak(reading: dict) -> str:
    """reading: {"fields": {...}, "unsure": {field: [first reading, second reading]}}"""
    instruction, context = speak_parts(reading)
    return " ".join(instruction + context)


def speak_parts(reading: dict):
    """(what to do, with anything that could not be read) and (who sent it, who it is for)."""
    f, unsure = reading["fields"], reading.get("unsure", {})
    action = f.get("action")
    sure = lambda name: has(f.get(name)) and name not in unsure  # noqa: E731
    parts = []
    if "action" in unsure and action != "none":
        parts.append("I am not sure what this notice asks of you: two readings of it did not agree. Please ask "
                     "someone to check. This is my first reading.")

    by = f" by {say_date(f['date'])}" if sure("date") else ""
    on = f" on {say_date(f['date'])}" if sure("date") else ""
    at_time = f" at {say_time(f['time'])}" if sure("time") else ""
    place = f" at {scrub(f['place'])}" if sure("place") else ""
    if action == "pay" and not at_time:
        place = ""  # where a bill can be paid is not part of the instruction unless it is a set meeting
    amount = say_amount(f["amount"]) if sure("amount") else None

    if action == "pay":
        parts.append(f"You have to pay {amount}{by}{at_time}{place}." if amount else f"You have to make a payment{by}{at_time}{place}.")
    elif action == "go":
        parts.append(f"You have to be{place or ' there in person'}{on}{at_time}.")
        if amount:
            parts.append(f"You will have to pay {amount} there.")
    elif action == "submit":
        parts.append(f"You have to hand in documents{place}{by}.")
    elif action == "collect":
        parts.append(f"You have something to collect{place}{by}{at_time}.")
        if amount:
            parts.append(f"You will have to pay {amount} when you collect it.")
    elif action == "none" and "action" in unsure:
        parts.append("I think you do not have to do anything, but I am not sure. Please ask someone to check.")
    elif action == "none":
        parts.append("You do not have to do anything.")
    else:
        parts.append("I could not work out what you have to do.")

    # what is missing, straight after the instruction
    expected = {"pay": ["amount", "date"], "go": ["date", "time", "place"], "submit": ["date"],
                "collect": ["date"], "none": []}.get(action, [])
    for name in ["amount", "date", "time", "place"]:
        value = f.get(name)
        if action == "none" and "action" not in unsure:
            break
        if name in unsure:
            a, b = unsure[name]
            parts.append(f"I am not sure of {NAMES[name]}: I read {describe(name, a)}, and on a second look "
                         f"{describe(name, b)}. Please ask someone to check it.")
        elif value == UNREADABLE:
            parts.append(f"I could not read {NAMES[name]}. That part of the page is covered, unclear or outside the photo.")
        elif value is None and name in expected and name in ("amount", "date"):
            parts.append(f"The notice does not give {NAMES[name]}.")

    instruction, parts = parts, []
    if reading.get("cut_off"):
        instruction.append(f"The {reading['cut_off']} of the page is outside the photo. Take the photo again from "
                           f"further away to hear the rest.")
    about, sender = f.get("about"), f.get("sender")
    if has(sender):
        parts.append(f"This is {article(scrub(about))} from {scrub(sender)}." if has(about) else f"This is from {scrub(sender)}.")
    elif sender == UNREADABLE:
        parts.append("I could not read who sent it.")
    if has(f.get("addressee")):
        parts.append(f"It is addressed to {scrub(f['addressee'])}.")
    return instruction, parts


def describe(name: str, value) -> str:
    if value is None:
        return "nothing"
    if value == UNREADABLE:
        return "something I could not make out"
    return {"date": say_date, "time": say_time, "amount": say_amount}.get(name, str)(value)


def article(about: str) -> str:
    first = about.split(" ")[0]
    if first[:1].isupper() and first[1:].islower():  # an ordinary capitalised word, not an abbreviation
        about = about[0].lower() + about[1:]
    if re.match(r"(?i)(a|an|the|your)\b", about):
        return about
    return ("an " if about[:1].lower() in "aeiou" else "a ") + about


def seconds(words: int) -> float:
    return round(words * 60 / WORDS_PER_MINUTE, 1)
