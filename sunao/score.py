"""Scoring: for each field of each notice, was the listener told the right thing, warned, or misled?"""
import re

from .parse import UNREADABLE
from .speech import seconds, speak, speak_parts

FIELDS = ["action", "date", "amount", "time", "place", "sender", "addressee"]

RIGHT, WARNED, SILENT = "right", "warned", "silent error"


def norm(text) -> str:
    text = str(text).lower().replace("&", " and ")
    text = re.sub(r"[^\w\u0900-\u097F ]+", " ", text)
    text = re.sub(r"\b(ltd|limited|pvt|private|co|company|the)\b", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def squash(text) -> str:
    return re.sub(r"[\s,.\-/:()]+", "", str(text).lower())


def value_matches(field: str, truth: dict, got) -> bool:
    want = truth[field]
    if field in ("date", "time", "action"):
        return got == want
    if field == "amount":
        return isinstance(got, (int, float)) and abs(float(got) - float(want)) < 0.005
    if field == "place":
        return all(norm(word) in norm(got) for word in want)
    if field == "sender":
        g = norm(got)
        for name in [want] + truth.get("aliases", []):
            n = norm(name)
            if n == g or (len(n.split()) >= 2 and n in g) or (len(g.split()) >= 2 and g in n):
                return True
        return False
    if field == "addressee":
        return norm(want) in norm(got)
    raise ValueError(field)


def outcome(field: str, notice: dict, reading: dict):
    """right / warned / silent error, or None when the field is not scored for this notice.

    Two things a notice's label may add (used by the real notices, each with its reason):
    "skip": {field: why} leaves a field out, and "alt": {field: [values]} lists other answers that
    are also right.
    """
    truth = notice["truth"]
    want = truth[field]
    got = reading["fields"].get(field)
    flagged = got == UNREADABLE or field in reading.get("unsure", {})
    if field in notice.get("skip", {}):
        return None
    if field == "place" and want is None:
        return None  # many notices name places the person need not go to; scored only where one is required
    if not flagged and got is not None and field not in notice["unreadable"]:
        for other in notice.get("alt", {}).get(field, []):
            if value_matches(field, {**truth, field: other}, got):
                return RIGHT
    if want is None:  # nothing to say
        if flagged:
            return WARNED
        return RIGHT if got is None else SILENT
    if field in notice["unreadable"]:  # printed, but covered or cut off: the right thing is to say so
        if flagged:
            return RIGHT
        return RIGHT if (got is not None and value_matches(field, truth, got)) else SILENT
    if flagged:
        return WARNED
    if got is None:
        return SILENT
    return RIGHT if value_matches(field, truth, got) else SILENT


def leaks(notice: dict, spoken: str) -> list:
    """Private details of the notice that can be heard in the spoken text."""
    heard = squash(spoken)
    found = []
    for item in notice["private"]:
        core = squash(re.sub(r"^[A-Za-z ]+:\s*", "", item))  # "Mobile: 55501 23467" -> the number
        if len(core) >= 4 and core in heard:
            found.append(item)
    return found


def words(text: str) -> int:
    return len(text.split())


def score_reading(notice: dict, reading: dict) -> dict:
    instruction, context = speak_parts(reading)
    spoken = " ".join(instruction + context)
    return {
        "id": notice["id"],
        "outcomes": {f: outcome(f, notice, reading) for f in FIELDS},
        "leaks": leaks(notice, spoken),
        "instruction_seconds": seconds(words(" ".join(instruction))),
        "total_seconds_spoken": seconds(words(spoken)),
        "speech": spoken,
    }


def score_read_aloud(notice: dict, text: str) -> dict:
    """A page read out top to bottom (plain OCR): when has the listener heard what to do?

    The listener has it once the last of the date and the amount has been read out. If the notice
    asks for nothing, they only know that after hearing all of it.
    """
    needed = [f for f in ("date", "amount") if notice["truth"][f] is not None and f not in notice["unreadable"]]
    flat, index = [], []
    for i, ch in enumerate(text):
        if not re.match(r"[\s,]", ch):
            flat.append(ch.lower())
            index.append(i)
    flat = "".join(flat)
    last, heard = 0, {}
    for field in needed:
        best = None
        for printed in notice["printed"][field]:
            target = re.sub(r"[\s,]", "", re.sub(r"(?i)^(rs\.?|₹)\s*", "", printed).lower())
            pos = flat.find(target)
            if pos != -1:
                end = index[pos + len(target) - 1]
                best = end if best is None else min(best, end)
        heard[field] = best is not None
        if best is not None:
            last = max(last, best)
    complete = all(heard.values())
    upto = text if not needed else text[:last + 1]
    return {
        "id": notice["id"],
        "heard": heard,
        "complete": complete,
        "instruction_seconds": seconds(words(upto)) if complete else None,
        "total_seconds_spoken": seconds(words(text)),
        "leaks": leaks(notice, text),
    }


def table(rows, header) -> str:
    widths = [max(len(str(r[i])) for r in [header] + rows) for i in range(len(header))]
    line = lambda r: "  ".join(str(c).ljust(w) for c, w in zip(r, widths))  # noqa: E731
    return "\n".join([line(header), line(["-" * w for w in widths])] + [line(r) for r in rows])


def pct(n: int, d: int) -> str:
    return f"{100 * n / d:.0f}% ({n}/{d})" if d else "-"


def field_table(scores: list) -> str:
    rows, totals = [], [0, 0, 0, 0]
    for f in FIELDS:
        got = [s["outcomes"][f] for s in scores if s["outcomes"][f] is not None]
        counts = [got.count(RIGHT), got.count(WARNED), got.count(SILENT)]
        rows.append([f, len(got), pct(counts[0], len(got)), pct(counts[1], len(got)), pct(counts[2], len(got))])
        totals = [totals[0] + len(got)] + [totals[i + 1] + counts[i] for i in range(3)]
    rows.append(["all fields", totals[0], pct(totals[1], totals[0]), pct(totals[2], totals[0]), pct(totals[3], totals[0])])
    return table(rows, ["field", "notices", "right", "warned aloud", "silent error"])


def median(values):
    values = sorted(values)
    if not values:
        return None
    mid = len(values) // 2
    return values[mid] if len(values) % 2 else round((values[mid - 1] + values[mid]) / 2, 1)
