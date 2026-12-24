"""The questions Sunao puts to Patram 1.5. One page image goes with each."""

# The main reading. Patram's OCR 3.0 lets the prompt say which parts to read, in which format,
# and what to leave out; its abstention lets it say when something is not there.
FIELDS = """A blind person is holding this notice and cannot see it. Read the page and answer with JSON only, with exactly these keys:
"sender": the organisation that sent the notice
"about": what the notice is, in at most eight words, without any number
"addressee": the name of the person it is addressed to
"action": what the person has to do, one of "pay" (pay money), "go" (be somewhere in person), "submit" (hand in documents or a form), "collect" (pick something up), "none" (nothing, it is only information or everything is already paid)
"date": the last date to do it, or the date to be there, as YYYY-MM-DD. Dates on Indian notices are day first.
"time": the time to be there, as HH:MM in 24-hour time
"place": where the person has to go
"amount": the amount in rupees the person still has to pay by that date, as a number

Rules. Use null when the notice does not say it or it does not apply. Use "UNREADABLE" when it is printed but you cannot read all of it because it is covered, stained, torn, faded, blurred or cut off at the edge of the photo. Never guess and never work a value out from other numbers. Do not put account numbers, phone numbers or the person's address in any answer."""

# The second look. Each asks for one value on its own, worded differently from the main
# reading. Where the two readings disagree, Sunao says so aloud.
CHECK = {
    "date": """Look only for the date by which the person who received this notice must act: the last date to pay, to hand in documents or to collect something, or the date to be present. Ignore the date the notice was issued, bill dates, reading dates and dates of earlier payments. Dates on Indian notices are day first.
Answer with that one date as YYYY-MM-DD and nothing else. If the notice asks for nothing by any date, answer NONE. If the date is printed but covered, stained, torn, faded or cut off, answer UNREADABLE.""",
    "amount": """Look only for the amount of money the person who received this notice still has to pay now. Ignore amounts already paid, the separate charges that add up to the total, and the higher amount payable after the due date.
Answer with that one number in rupees and nothing else. If nothing has to be paid, answer NONE. If the amount is printed but covered, stained, torn, faded or cut off, answer UNREADABLE.""",
    "time": """Look only for the time at which the person who received this notice has to be present somewhere (reporting time if there is one). Ignore office hours and the times an examination starts or ends.
Answer with that one time as HH:MM in 24-hour time and nothing else. If the person does not have to be anywhere at a set time, answer NONE. If the time is printed but covered, stained, torn, faded or cut off, answer UNREADABLE.""",
}

# "Read me all of it": the whole page in reading order, private details left out.
READ_ALL = """Read this notice aloud for a blind person, from top to bottom in the order a person would read it. Give plain sentences, no Markdown and no tables: say each table row as a short sentence. Leave out account numbers, consumer numbers, identity numbers, phone numbers and the person's address, and say "number left out" in their place. Where a part is covered, torn, faded or cut off, say "this part cannot be read". Do not add anything that is not on the page."""

# Plain reading, used only as a comparison in the evaluation.
PLAIN_OCR = "Extract all text from this page."

# A question the listener asks afterwards.
ASK = """A blind person is holding this notice and asks: "{question}"
Answer in one or two short sentences from what is printed on the page. If the page does not say, answer "The notice does not say." If that part cannot be read, say so. Do not say account numbers, phone numbers or the person's address unless the question asks for exactly that."""
