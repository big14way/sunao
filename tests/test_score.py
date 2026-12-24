from sunao.parse import UNREADABLE
from sunao.score import RIGHT, SILENT, WARNED, leaks, outcome, score_read_aloud, score_reading

NOTICE = {
    "id": "x", "unreadable": [], "private": ["4470 2281 9035", "Mobile: 55501 23467", "Shop No. 7, Sadar Bazaar"],
    "printed": {"date": ["07/01/2027"], "amount": ["₹ 2,215.00"]},
    "truth": {"sender": "Doab Power Distribution Ltd", "aliases": ["Doab Power"], "addressee": "Mohammed Irfan",
              "action": "pay", "date": "2027-01-07", "time": None, "place": None, "amount": 2215},
}


def reading(**changes):
    fields = {"sender": "Doab Power Distribution Limited", "about": "electricity bill", "addressee": "Mohammed Irfan",
              "action": "pay", "date": "2027-01-07", "time": None, "place": None, "amount": 2215.0}
    unsure = changes.pop("unsure", {})
    fields.update(changes)
    return {"fields": fields, "unsure": unsure}


def test_right_values():
    r = reading()
    assert all(outcome(f, NOTICE, r) == RIGHT for f in ("sender", "addressee", "action", "date", "amount", "time"))
    assert outcome("place", NOTICE, r) is None  # no place is required, so it is not scored


def test_wrong_value_is_a_silent_error_and_a_warning_is_not():
    assert outcome("date", NOTICE, reading(date="2027-07-01")) == SILENT
    assert outcome("date", NOTICE, reading(date=None)) == SILENT
    assert outcome("date", NOTICE, reading(date=UNREADABLE)) == WARNED
    assert outcome("date", NOTICE, reading(unsure={"date": ["2027-01-07", "2027-07-01"]})) == WARNED
    assert outcome("time", NOTICE, reading(time="10:00")) == SILENT  # made up: the notice has no time


def test_covered_field_must_be_called_unreadable():
    covered = {**NOTICE, "unreadable": ["date"]}
    assert outcome("date", covered, reading(date=UNREADABLE)) == RIGHT
    assert outcome("date", covered, reading(date=None)) == SILENT
    assert outcome("date", covered, reading(date="2027-01-17")) == SILENT


def test_sender_spellings():
    assert outcome("sender", NOTICE, reading(sender="DOAB POWER DISTRIBUTION LTD.")) == RIGHT
    assert outcome("sender", NOTICE, reading(sender="Doab Power")) == RIGHT
    assert outcome("sender", NOTICE, reading(sender="Kaveri Grid")) == SILENT


def test_private_details_heard():
    assert leaks(NOTICE, "Your account number is 447022819035.") == ["4470 2281 9035"]
    assert leaks(NOTICE, "Call 55501 23467") == ["Mobile: 55501 23467"]
    assert leaks(NOTICE, "You have to pay 2,215 rupees by 7 January 2027.") == []


def test_spoken_message_scores():
    s = score_reading(NOTICE, reading())
    assert s["speech"].startswith("You have to pay 2,215 rupees by 7 January 2027.")
    assert s["instruction_seconds"] < 5 and not s["leaks"]


def test_read_aloud_baseline():
    text = ("Doab Power Distribution Ltd Electricity bill Account No.: 4470 2281 9035 Bill Date: 17/12/2026 "
            "Energy charges 1,872.00 Net amount payable: ₹ 2,215.00 Pay by (due date): 07/01/2027 Last payment 1,990.00")
    s = score_read_aloud(NOTICE, text)
    assert s["complete"] and s["heard"] == {"date": True, "amount": True}
    assert s["instruction_seconds"] > 8 and s["leaks"] == ["4470 2281 9035"]
    assert not score_read_aloud(NOTICE, "Doab Power Net amount payable 2,215.00")["complete"]


def test_real_notice_labels_and_options():
    """The real notices use the same label shape, plus "skip" and "alt"."""
    import json
    from pathlib import Path

    from sunao.score import FIELDS, RIGHT, SILENT, WARNED, outcome

    data = json.loads((Path(__file__).resolve().parent.parent / "data" / "real" / "labels.json").read_text())
    notices = {n["id"]: n for n in data["notices"]}
    assert len(notices) == 11 and len(data["left_out_before_any_run"]) == 4
    for n in notices.values():
        assert set(n["truth"]) == {"sender", "aliases", "addressee", "action", "date", "time", "place", "amount"}
        assert len(n["source"]["sha256"]) == 64 and n["source"]["url"].startswith("https://")
        assert set(n.get("skip", {})) <= set(FIELDS) and set(n.get("alt", {})) <= set(FIELDS)

    def reading(**fields):
        base = {"sender": None, "addressee": None, "action": None, "date": None, "time": None, "place": None, "amount": None}
        return {"fields": {**base, **fields}, "unsure": {}}

    card = notices["real-01-card-statement"]  # total due or minimum due, nothing else
    assert outcome("amount", card, reading(amount=13926.0)) == RIGHT
    assert outcome("amount", card, reading(amount=5446.3)) == RIGHT
    assert outcome("amount", card, reading(amount=748000.0)) == SILENT
    bank = notices["real-04-bank-kyc-notice"]  # a group notice with no printed last date
    assert outcome("addressee", bank, reading(addressee="Account holders")) is None
    assert outcome("action", bank, reading(action="go")) == RIGHT
    assert outcome("action", bank, reading(action="pay")) == SILENT
    assert outcome("date", bank, reading(date="2026-11-08")) == SILENT  # worked out, not printed
    assert outcome("date", bank, reading(date=None)) == RIGHT
    bill = notices["real-02-electricity-bill-kannada"]  # the name is painted over
    assert outcome("addressee", bill, reading(addressee="UNREADABLE")) == RIGHT
    assert outcome("sender", bill, reading(sender="BESCOM")) == RIGHT
    assert outcome("amount", bill, reading(amount="UNREADABLE")) == WARNED
