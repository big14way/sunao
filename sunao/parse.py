"""Turn what the model wrote into checked values: a date, a time, an amount, or a reason there is none."""
import json
import re

UNREADABLE = "UNREADABLE"

MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "sept": 9, "oct": 10,
    "nov": 11, "dec": 12,
    "जनवरी": 1, "फरवरी": 2, "फ़रवरी": 2, "मार्च": 3, "अप्रैल": 4, "मई": 5, "जून": 6, "जुलाई": 7, "अगस्त": 8, "सितंबर": 9,
    "सितम्बर": 9, "अक्टूबर": 10, "अक्तूबर": 10, "नवंबर": 11, "नवम्बर": 11, "दिसंबर": 12, "दिसम्बर": 12,
}
MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
               "November", "December"]


def is_unreadable(value) -> bool:
    return isinstance(value, str) and "unreadable" in value.lower()


def is_empty(value) -> bool:
    if value is None:
        return True
    if isinstance(value, str):
        return value.strip().lower().strip(".") in {"", "null", "none", "n/a", "na", "nil", "not applicable",
                                                    "not mentioned", "not stated", "not printed", "-", "—"}
    return False


def _valid(y: int, m: int, d: int):
    if y < 100:
        y += 2000
    if 1 <= m <= 12 and 1 <= d <= 31 and 2000 <= y <= 2100:
        return f"{y:04d}-{m:02d}-{d:02d}"
    return None


def parse_date(value):
    """ISO date, UNREADABLE, or None. Day-first, as Indian notices are written."""
    if is_empty(value):
        return None
    if is_unreadable(value):
        return UNREADABLE
    s = str(value).strip()
    m = re.search(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return _valid(int(m[1]), int(m[2]), int(m[3]))
    m = re.search(r"(\d{1,2})\s*[/.\-]\s*(\d{1,2})\s*[/.\-]\s*(\d{4}|\d{2})\b", s)
    if m:
        return _valid(int(m[3]), int(m[2]), int(m[1]))
    m = re.search(r"(\d{1,2})(?:st|nd|rd|th)?[\s\-.,]*([A-Za-z\u0900-\u097F]+)[\s\-.,]*(\d{4}|\d{2})\b", s)
    if m:
        name = m[2].lower()
        month = MONTHS.get(name) or MONTHS.get(name[:3])
        if month:
            return _valid(int(m[3]), month, int(m[1]))
    m = re.search(r"([A-Za-z]+)\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})", s)
    if m and MONTHS.get(m[1].lower()[:3]):
        return _valid(int(m[3]), MONTHS[m[1].lower()[:3]], int(m[2]))
    return None


def parse_time(value):
    """HH:MM (24 hour), UNREADABLE, or None."""
    if is_empty(value):
        return None
    if is_unreadable(value):
        return UNREADABLE
    s = str(value).strip().lower().replace(".", ":").replace("a:m", "am").replace("p:m", "pm")
    m = re.search(r"(\d{1,2})(?::(\d{2}))?\s*:?\s*(am|pm)?", s)
    if not m:
        return None
    hour, minute, half = int(m[1]), int(m[2] or 0), m[3]
    if half == "pm" and hour < 12:
        hour += 12
    if half == "am" and hour == 12:
        hour = 0
    if hour > 23 or minute > 59:
        return None
    return f"{hour:02d}:{minute:02d}"


def parse_amount(value):
    """Rupees as a number, UNREADABLE, or None. Nothing to pay (0) is None."""
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value) if value > 0 else None
    if is_empty(value):
        return None
    if is_unreadable(value):
        return UNREADABLE
    s = str(value).replace(",", "").replace("/-", "")
    s = re.sub(r"(?i)\brs\.?|inr|₹|rupees", " ", s)
    m = re.search(r"\d+(?:\.\d+)?", s)
    if not m:
        return None
    number = float(m[0])
    return number if number > 0 else None


def parse_text(value):
    if is_empty(value):
        return None
    if is_unreadable(value):
        return UNREADABLE
    return re.sub(r"\s+", " ", str(value)).strip()


def parse_action(value):
    if is_unreadable(value):
        return UNREADABLE
    s = "" if value is None else str(value).strip().lower()
    for action in ("pay", "go", "submit", "collect", "none"):
        if s.startswith(action):
            return action
    return "none" if is_empty(value) else None


def parse_json(text: str):
    """The first JSON object in the model's answer, or None."""
    if not text:
        return None
    cleaned = re.sub(r"```(?:json)?", "", text)
    start = cleaned.find("{")
    while start != -1:
        depth, in_string, escape = 0, False, False
        for i in range(start, len(cleaned)):
            ch = cleaned[i]
            if in_string:
                if escape:
                    escape = False
                elif ch == "\\":
                    escape = True
                elif ch == '"':
                    in_string = False
            elif ch == '"':
                in_string = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(cleaned[start:i + 1])
                    except json.JSONDecodeError:
                        break
        start = cleaned.find("{", start + 1)
    return None


PARSERS = {"sender": parse_text, "about": parse_text, "addressee": parse_text, "action": parse_action,
           "date": parse_date, "time": parse_time, "place": parse_text, "amount": parse_amount}


def parse_fields(text: str) -> dict:
    """All eight fields from the main reading. A reply that is not JSON reads as nothing readable."""
    data = parse_json(text)
    if not isinstance(data, dict):
        return {name: UNREADABLE for name in PARSERS}
    return {name: parser(data.get(name)) for name, parser in PARSERS.items()}


DATE_PATTERNS = [
    r"\d{4}-\d{1,2}-\d{1,2}",
    r"\d{1,2}\s*[/.\-]\s*\d{1,2}\s*[/.\-]\s*(?:\d{4}|\d{2})\b",
    r"\d{1,2}(?:st|nd|rd|th)?[\s\-.,]*[A-Za-z\u0900-\u097F]{3,}[\s\-.,]*(?:\d{4}|\d{2})\b",
    r"[A-Za-z]{3,}\s+\d{1,2}(?:st|nd|rd|th)?,?\s+\d{4}",
]
TIME_PATTERN = r"\b\d{1,2}(?:[:.]\d{2})?\s*(?:[ap]\.?\s?m\b\.?)|\b(?:[01]?\d|2[0-3]):[0-5]\d\b"


def all_dates(text: str) -> list:
    found = []
    for pattern in DATE_PATTERNS:
        for m in re.finditer(pattern, text):
            iso = parse_date(m[0])
            if iso and iso != UNREADABLE and iso not in found:
                found.append(iso)
    return found


def all_times(text: str) -> list:
    found = []
    for m in re.finditer(TIME_PATTERN, text, re.I):
        value = parse_time(m[0])
        if value and value != UNREADABLE and value not in found:
            found.append(value)
    return found


def all_amounts(text: str) -> list:
    for pattern in DATE_PATTERNS[:2]:
        text = re.sub(pattern, " ", text)
    found = []
    for m in re.finditer(r"\d[\d,]*(?:\.\d+)?", text):
        value = float(m[0].replace(",", ""))
        if value > 0 and value not in found:
            found.append(value)
    return found


FINDERS = {"date": all_dates, "time": all_times, "amount": all_amounts}


def parse_line(field: str, text: str, first):
    """What the second look says about a field, given the value from the main reading.

    The second look is the line Patram copied from the page. If the main reading's value is in that
    line, the two agree. Otherwise the line's own first value is returned, or UNREADABLE when the
    line carries no value that can be made out."""
    text = (text or "").strip()
    if not text or (re.search(r"(?i)\b(none|no such line)\b", text) and not re.search(r"\d", text)):
        return None
    if is_unreadable(text):
        return UNREADABLE
    values = FINDERS[field](text)
    if not values:
        return UNREADABLE
    if first in values:
        return first
    if field == "amount" and isinstance(first, float) and any(abs(first - v) < 0.005 for v in values):
        return first
    return values[0]
