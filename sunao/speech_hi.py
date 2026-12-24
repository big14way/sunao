"""The same message in Hindi. Fixed sentences again; names of senders and places are said as printed."""
from .parse import UNREADABLE
from .speech import has, scrub

MONTHS_HI = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]
NAMES_HI = {"date": "तारीख़", "time": "समय", "amount": "रकम", "place": "जगह"}
# said without "I", so the sentence fits whichever voice the phone uses; the verb follows the noun's gender
NOT_READ_HI = {"date": "पढ़ी नहीं जा सकी", "time": "पढ़ा नहीं जा सका", "amount": "पढ़ी नहीं जा सकी", "place": "पढ़ी नहीं जा सकी"}


def say_date(iso: str) -> str:
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS_HI[int(m) - 1]} {y}"


def say_time(hhmm: str) -> str:
    h, m = int(hhmm[:2]), int(hhmm[3:])
    part = "सुबह" if h < 12 else ("दोपहर" if h < 16 else ("शाम" if h < 20 else "रात"))
    h12 = h % 12 or 12
    return f"{part} {h12}:{m:02d} बजे" if m else f"{part} {h12} बजे"


def say_amount(amount: float) -> str:
    rupees, paise = int(amount), round((amount - int(amount)) * 100)
    text = f"{rupees:,} रुपये"
    return f"{text} {paise} पैसे" if paise else text


def describe(name: str, value) -> str:
    if value is None:
        return "कुछ नहीं"
    if value == UNREADABLE:
        return "कुछ ऐसा जो साफ़ नहीं था"
    return {"date": say_date, "time": say_time, "amount": say_amount}.get(name, str)(value)


def speak_parts(reading: dict):
    f, unsure = reading["fields"], reading.get("unsure", {})
    action = f.get("action")
    sure = lambda name: has(f.get(name)) and name not in unsure  # noqa: E731
    by = f"{say_date(f['date'])} तक " if sure("date") else ""
    on = f"{say_date(f['date'])} को " if sure("date") else ""
    at_time = f"{say_time(f['time'])} " if sure("time") else ""
    place = scrub(f["place"]) if sure("place") else None
    if action == "pay" and not at_time:
        place = None
    amount = say_amount(f["amount"]) if sure("amount") else None
    parts = []
    if "action" in unsure and action != "none":
        parts.append("मुझे पूरा भरोसा नहीं है कि यह नोटिस आपसे क्या चाहता है: दो बार पढ़ने पर अलग-अलग बात निकली। कृपया किसी से "
                     "जँचवा लें। यह मेरी पहली पढ़ाई है।")

    if action == "pay":
        where = f"{place} में " if place else ""
        parts.append(f"आपको {by}{at_time}{where}{amount} जमा करने हैं।" if amount else f"आपको {by}{at_time}{where}भुगतान करना है।")
    elif action == "go":
        parts.append(f"आपको {on}{at_time}{place + ' ' if place else 'वहाँ ख़ुद '}पहुँचना है।")
        if amount:
            parts.append(f"वहाँ आपको {amount} देने होंगे।")
    elif action == "submit":
        parts.append(f"आपको {by}{place + ' में ' if place else ''}काग़ज़ात जमा करने हैं।")
    elif action == "collect":
        parts.append(f"आपको {by}{at_time}{place + ' से ' if place else ''}अपना सामान लेना है।")
        if amount:
            parts.append(f"लेते समय आपको {amount} देने होंगे।")
    elif action == "none" and "action" in unsure:
        parts.append("मुझे लगता है कि आपको कुछ नहीं करना है, पर मुझे पूरा भरोसा नहीं है। कृपया किसी से जँचवा लें।")
    elif action == "none":
        parts.append("आपको कुछ नहीं करना है।")
    else:
        parts.append("मुझे समझ नहीं आया कि आपको क्या करना है।")

    expected = {"pay": ["amount", "date"], "go": ["date", "time", "place"], "submit": ["date"],
                "collect": ["date"], "none": []}.get(action, [])
    for name in ["amount", "date", "time", "place"]:
        value = f.get(name)
        if action == "none" and "action" not in unsure:
            break
        if name in unsure:
            a, b = unsure[name]
            parts.append(f"मुझे {NAMES_HI[name]} पर पूरा भरोसा नहीं है: पहली बार {describe(name, a)} पढ़ा और दूसरी बार "
                         f"{describe(name, b)}। कृपया किसी से जँचवा लें।")
        elif value == UNREADABLE:
            parts.append(f"{NAMES_HI[name]} {NOT_READ_HI[name]}। पन्ने का वह हिस्सा ढका हुआ, धुंधला या फ़ोटो से बाहर है।")
        elif value is None and name in expected and name in ("amount", "date"):
            parts.append(f"नोटिस में {NAMES_HI[name]} नहीं लिखी है।")

    instruction, parts = parts, []
    if reading.get("cut_off"):
        side = {"left": "बायाँ", "right": "दायाँ", "top": "ऊपर का", "bottom": "नीचे का"}[reading["cut_off"]]
        instruction.append(f"पन्ने का {side} हिस्सा फ़ोटो से बाहर है। बाक़ी सुनने के लिए फ़ोन थोड़ा दूर रखकर दोबारा फ़ोटो लें।")
    if has(f.get("sender")):
        parts.append(f"यह {scrub(f['sender'])} की ओर से आया है।")
    elif f.get("sender") == UNREADABLE:
        parts.append("भेजने वाले का नाम पढ़ा नहीं जा सका।")
    if has(f.get("addressee")):
        parts.append(f"यह {scrub(f['addressee'])} के नाम है।")
    return instruction, parts


def speak(reading: dict) -> str:
    instruction, context = speak_parts(reading)
    return " ".join(instruction + context)
