"""Photo of a notice in, checked reading out."""
from . import prompts
from .parse import UNREADABLE, parse_check, parse_fields
from .speech import speak

CHECKED = ("date", "amount", "time")


def same(field: str, a, b) -> bool:
    if field == "amount" and isinstance(a, float) and isinstance(b, float):
        return abs(a - b) < 0.005
    return a == b


def combine(fields: dict, checks: dict) -> dict:
    """Put the main reading and the second look together.

    A value is spoken plainly only when both readings give it. If one reading says the value cannot
    be read, Sunao says it cannot be read. If the two give different values, Sunao says both.
    """
    out, unsure = dict(fields), {}
    for field, second in checks.items():
        first = fields.get(field)
        if same(field, first, second):
            continue
        if UNREADABLE in (first, second):
            out[field] = UNREADABLE
        else:
            unsure[field] = [first, second]
    return {"fields": out, "unsure": unsure}


def read_notice(reader, image, second_look: bool = True) -> dict:
    """reader: anything with ask(image, prompt, max_new_tokens) -> {"text", "seconds", ...}"""
    calls = {"fields": reader.ask(image, prompts.FIELDS, 320)}
    fields = parse_fields(calls["fields"]["text"])
    checks = {}
    if second_look:
        for field in CHECKED:
            calls[field] = reader.ask(image, prompts.CHECK[field], 24)
            checks[field] = parse_check(field, calls[field]["text"])
    reading = combine(fields, checks)
    reading["first"] = fields
    reading["speech"] = speak(reading)
    reading["calls"] = calls
    reading["seconds"] = round(sum(c["seconds"] for c in calls.values()), 2)
    return reading
