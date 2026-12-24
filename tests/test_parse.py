from sunao.notice import combine
from sunao.parse import UNREADABLE, parse_amount, parse_check, parse_date, parse_fields, parse_time
from sunao.speech import speak


def test_dates():
    assert parse_date("2027-01-05") == "2027-01-05"
    assert parse_date("05/01/2027") == "2027-01-05"
    assert parse_date("11-JAN-2027") == "2027-01-11"
    assert parse_date("09.01.2027") == "2027-01-09"
    assert parse_date("8 January 2027") == "2027-01-08"
    assert parse_date("20 जनवरी 2027") == "2027-01-20"
    assert parse_date("15.07.15") == "2015-07-15"
    assert parse_date("January 17, 2027") == "2027-01-17"
    assert parse_date(None) is None and parse_date("null") is None
    assert parse_date("UNREADABLE") == UNREADABLE


def test_times():
    assert parse_time("08:30 AM") == "08:30"
    assert parse_time("01:15 PM") == "13:15"
    assert parse_time("9.15 a.m.") == "09:15"
    assert parse_time("17:00") == "17:00"
    assert parse_time("5:00 PM") == "17:00"
    assert parse_time("12:45 PM") == "12:45"
    assert parse_time(None) is None


def test_amounts():
    assert parse_amount("₹ 1,840.00") == 1840
    assert parse_amount("Rs. 4,310/-") == 4310
    assert parse_amount("₹ 1,14,905.00") == 114905
    assert parse_amount(823.64) == 823.64
    assert parse_amount(0) is None and parse_amount("0.00") is None
    assert parse_amount("UNREADABLE") == UNREADABLE


def test_fields_and_speech():
    text = '```json\n{"sender": "Doab Power Distribution Ltd", "about": "Electricity bill", "addressee": "Mohammed Irfan", ' \
           '"action": "pay", "date": "UNREADABLE", "time": null, "place": null, "amount": 2215.00}\n```'
    fields = parse_fields(text)
    assert fields["amount"] == 2215 and fields["date"] == UNREADABLE and fields["action"] == "pay"
    reading = combine(fields, {"date": parse_check("date", "UNREADABLE"), "amount": parse_check("amount", "2215"),
                               "time": parse_check("time", "NONE")})
    said = speak(reading)
    assert said.startswith("You have to pay 2,215 rupees.")
    assert "could not read the date" in said and "Doab Power" in said


def test_disagreement_is_spoken():
    fields = parse_fields('{"sender": "X Bank", "about": "loan notice", "addressee": "A", "action": "pay", '
                          '"date": "2027-01-10", "time": null, "place": null, "amount": 48920}')
    reading = combine(fields, {"date": "2027-01-18", "amount": 48920.0, "time": None})
    said = speak(reading)
    assert "not sure of the date" in said and "10 January 2027" in said and "18 January 2027" in said
    assert said.startswith("You have to pay 48,920 rupees.")


def test_not_json_reads_as_unreadable():
    assert parse_fields("I cannot help with that.")["date"] == UNREADABLE


def test_hindi_message():
    from sunao import speech_hi
    fields = parse_fields('{"sender": "Doab Power Distribution Ltd", "about": "electricity bill", "addressee": "Mohammed Irfan", '
                          '"action": "pay", "date": "UNREADABLE", "time": null, "place": null, "amount": 2215}')
    said = speech_hi.speak(combine(fields, {}))
    assert said.startswith("आपको 2,215 रुपये जमा करने हैं।")
    assert "तारीख़ नहीं पढ़ पाया" in said and "Doab Power Distribution Ltd की ओर से" in said
    go = parse_fields('{"sender": "Lokseva Recruitment Board", "about": "admit card", "addressee": "Anjali Mehta", "action": "go", '
                      '"date": "2027-01-17", "time": "08:30", "place": "Government Girls Higher Secondary School", "amount": null}')
    assert speech_hi.speak(combine(go, {})).startswith(
        "आपको 17 जनवरी 2027 को सुबह 8:30 बजे Government Girls Higher Secondary School पहुँचना है।")
