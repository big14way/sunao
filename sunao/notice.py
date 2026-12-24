"""Photo of a notice in, checked reading out."""
from . import prompts
from .parse import UNREADABLE, parse_fields, parse_line
from .speech import speak

CHECKED = ("date", "amount", "time")


def planned_checks(fields: dict) -> list:
    """Which second looks a reading needs."""
    action = fields.get("action")
    if action == "none":
        return ["action"]  # nothing to do: make sure of that, the dates and amounts on the page do not matter
    checks = ["date"]
    if action == "pay" or fields.get("amount") is not None:
        checks.append("amount")
    if action in ("go", "collect") or fields.get("time") is not None:
        checks.append("time")
    return checks


def combine(fields: dict, lines: dict) -> dict:
    """Put the main reading and the second looks together.

    lines: {field: the line Patram copied for it}. A value is spoken plainly only when the copied
    line carries it too. If either reading says the value cannot be read, Sunao says it cannot be
    read. If the two give different values, Sunao says both and asks the listener to have it checked.
    """
    out, unsure = dict(fields), {}
    if fields.get("action") == "none":
        for field in ("date", "time", "place", "amount"):
            out[field] = None
        if "action" in lines and lines["action"].strip().upper().startswith("YES"):
            unsure["action"] = ["none", "something"]
        return {"fields": out, "unsure": unsure}
    for field in CHECKED:
        if field not in lines:
            continue
        first = fields.get(field)
        second = parse_line(field, lines[field], first)
        if first == second:
            continue
        if UNREADABLE in (first, second):
            out[field] = UNREADABLE
        else:
            unsure[field] = [first, second]
    return {"fields": out, "unsure": unsure}


def ask_all(reader, image, second_look: bool = True) -> dict:
    """Every question Sunao puts to Patram for one page, with the answers as the model wrote them."""
    calls = {"fields": reader.ask(image, prompts.FIELDS, 320)}
    if second_look:
        for field in planned_checks(parse_fields(calls["fields"]["text"])):
            calls[field] = reader.ask(image, prompts.CHECK[field], 4 if field == "action" else 90)
    return calls


def reading_from(calls: dict, second_look: bool = True) -> dict:
    fields = parse_fields(calls["fields"]["text"])
    lines = {f: calls[f]["text"] for f in (*CHECKED, "action") if f in calls} if second_look else {}
    reading = combine(fields, lines)
    reading["first"] = fields
    reading["speech"] = speak(reading)
    return reading


def read_notice(reader, image, second_look: bool = True) -> dict:
    """reader: anything with ask(image, prompt, max_new_tokens) -> {"text", "seconds", ...}"""
    calls = ask_all(reader, image, second_look)
    reading = reading_from(calls, second_look)
    reading["calls"] = calls
    reading["seconds"] = round(sum(c["seconds"] for c in calls.values()), 2)
    return reading
