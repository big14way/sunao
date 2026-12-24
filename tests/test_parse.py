from sunao.notice import combine, field_of_label, parse_damage, parse_issued, parse_kind
from sunao.parse import UNREADABLE, parse_amount, parse_date, parse_fields, parse_time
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
    said = speak(combine(fields, fields))
    assert said.startswith("You have to pay 2,215 rupees.")
    assert "could not read the date" in said and "Doab Power" in said


LOAN = ('{"sender": "X Bank", "about": "loan notice", "addressee": "A", "action": "pay", "date": "%s", "time": null, '
        '"place": null, "amount": 48920}')


def test_disagreement_is_spoken():
    said = speak(combine(parse_fields(LOAN % "2027-01-10"), parse_fields(LOAN % "2027-01-18")))
    assert "not sure of the date" in said and "10 January 2027" in said and "18 January 2027" in said
    assert said.startswith("You have to pay 48,920 rupees.")


def test_covered_value_is_not_spoken_even_if_both_readings_give_one():
    fields = parse_fields(LOAN % "2026-12-11")
    damage = parse_damage('{"hidden": ["Due date"], "cut_off": "none"}')
    reading = combine(fields, fields, damage)
    assert reading["fields"]["date"] == UNREADABLE and reading["fields"]["amount"] == 48920
    assert "could not read the date" in speak(reading)


def test_cut_off_page():
    fields = parse_fields('{"sender": "X Power", "about": "reminder", "addressee": "A", "action": "pay", "date": null, '
                          '"time": null, "place": null, "amount": null}')
    reading = combine(fields, fields, parse_damage('{"hidden": [], "cut_off": "bottom"}'))
    assert reading["fields"]["date"] == UNREADABLE and reading["fields"]["amount"] == UNREADABLE
    assert "bottom of the page is outside the photo" in speak(reading)


def test_labels_map_to_fields():
    assert field_of_label("Due date") == "date" and field_of_label("कुल देय राशि / Total payable:") == "amount"
    assert field_of_label("Reporting Time") == "time" and field_of_label("BALANCE DUE") == "amount"
    assert field_of_label("Pay on or before") == "date" and field_of_label("Roll Number") is None


def test_not_json_reads_as_unreadable():
    assert parse_fields("I cannot help with that.")["date"] == UNREADABLE


def test_hindi_message():
    from sunao import speech_hi
    fields = parse_fields('{"sender": "Doab Power Distribution Ltd", "about": "electricity bill", "addressee": "Mohammed Irfan", '
                          '"action": "pay", "date": "UNREADABLE", "time": null, "place": null, "amount": 2215}')
    said = speech_hi.speak(combine(fields))
    assert said.startswith("आपको 2,215 रुपये जमा करने हैं।")
    assert "तारीख़ पढ़ी नहीं जा सकी" in said and "Doab Power Distribution Ltd की ओर से" in said
    go = parse_fields('{"sender": "Lokseva Recruitment Board", "about": "admit card", "addressee": "Anjali Mehta", "action": "go", '
                      '"date": "2027-01-17", "time": "08:30", "place": "Government Girls Higher Secondary School", "amount": null}')
    assert speech_hi.speak(combine(go)).startswith(
        "आपको 17 जनवरी 2027 को सुबह 8:30 बजे Government Girls Higher Secondary School पहुँचना है।")



def test_nothing_to_do_ignores_dates_and_can_be_doubted():
    none = parse_fields('{"sender": "City Corporation", "about": "receipt", "addressee": "A", "action": "none", '
                        '"date": "2026-12-14", "time": null, "place": null, "amount": null}')
    sure = combine(none, none)
    assert sure["fields"]["date"] is None and speak(sure).startswith("You do not have to do anything.")
    pay = dict(none, action="pay")
    assert "not sure" in speak(combine(none, pay)) and "not sure what this notice asks" in speak(combine(pay, none))


# ---- version 2: the kind of paper and the day the page was issued

APPOINTMENT = ('{"sender": "Transport Office", "about": "test appointment", "addressee": "A", "action": "none", '
               '"date": "2027-01-08", "time": "11:30", "place": "Counter 4", "amount": null}')


def test_kind_of_paper_overrules_nothing_to_do_with_a_warning():
    assert parse_kind("APPOINTMENT") == "go" and parse_kind("It is a RECEIPT.") == "none" and parse_kind("?") is None
    fields = parse_fields(APPOINTMENT)
    assert speak(combine(fields, fields)).startswith("You do not have to do anything.")  # version 1
    reading = combine(fields, fields, kind="go")
    said = speak(reading)
    assert "action" in reading["unsure"] and "not sure what this notice asks" in said
    assert "Counter 4" in said and "8 January 2027" in said and "11:30" in said


def test_kind_that_agrees_changes_nothing():
    fields = parse_fields(LOAN % "2027-01-10")
    assert combine(fields, fields, kind="pay") == combine(fields, fields)


def test_date_the_page_was_written_is_not_a_date_to_act_on():
    assert parse_issued("18.12.2026") == ("2026-12-18", False)
    assert parse_issued('{"answer": "<illegible_complete></illegible_complete>"}') == (None, True)
    assert parse_issued('{"answer": "<illegible_partial>18 December 2026</illegible_partial>"}') == ("2026-12-18", True)
    assert parse_issued("NONE") == (None, False)
    fields = parse_fields(LOAN % "2026-12-18")
    reading = combine(fields, fields, issued=("2026-12-18", False))
    assert reading["fields"]["date"] == UNREADABLE and "could not read the date" in speak(reading)
    later = parse_fields(LOAN % "2027-01-10")
    assert combine(later, later, issued=("2026-12-18", False))["fields"]["date"] == "2027-01-10"
    assert combine(later, later, issued=(None, True))["fields"]["date"] == UNREADABLE


def test_amount_on_a_request_for_documents_is_dropped_in_version_2():
    fields = parse_fields('{"sender": "X Insurance", "about": "claim papers", "addressee": "A", "action": "submit", '
                          '"date": "2027-01-09", "time": null, "place": "Claims Department", "amount": 62300}')
    assert combine(fields, fields)["fields"]["amount"] == 62300
    assert combine(fields, fields, kind="submit", issued=(None, False))["fields"]["amount"] is None
