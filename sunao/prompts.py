"""The questions Sunao puts to Patram 1.5. One page image goes with each."""

# The main reading. Patram's OCR 3.0 lets the prompt say which parts to read, in which format,
# and what to leave out; its abstention lets it say when something is not there.
FIELDS = """A blind person is holding this notice and cannot see it. Read the page and answer with JSON only, with exactly these keys:
"sender": the organisation that sent the notice
"about": what the notice is, in at most eight words, without any number
"addressee": the name of the person it is addressed to
"action": what the person has to do, one of "pay" (pay money), "go" (be somewhere in person), "submit" (hand in documents or a form), "collect" (pick something up), "none" (nothing, it is only information or everything is already paid)
"date": the last date to do it, or the date to be there, as YYYY-MM-DD. Dates on Indian notices are day first.
"time": the time by which the person has to be there (the reporting time if one is printed), as HH:MM in 24-hour time; null if the person does not have to be anywhere at a set time
"place": where the person has to go in person; null if a payment can be made online or at any counter
"amount": the amount in rupees the person still has to pay by that date, as a number

Rules. Use null when the notice does not say it or it does not apply. Use "UNREADABLE" when it is printed but you cannot read all of it because it is covered, stained, torn, faded, blurred or cut off at the edge of the photo. Never guess and never work a value out from other numbers. Do not put account numbers, phone numbers or the person's address in any answer."""

# The second look. Each asks Patram to copy out the one line that carries a value, which is a
# different task from the main reading (OCR 3.0: a part of the page chosen by its meaning). The
# value from the main reading is spoken plainly only if it is in that line.
CHECK = {
    "date": """Find the one line or sentence on this notice that tells the person the last date to act: the due date, the last date to pay, to hand in documents or to collect something, or the date on which the person must be present. Do not pick the line with the date the notice or bill was issued, a meter reading date, or the date of an earlier payment.
Copy that line exactly as printed and write nothing else. If the notice has no such line, answer NONE. If the line is there but its date is covered, stained, torn, faded or cut off, answer UNREADABLE.""",
    "amount": """Find the one line or sentence on this notice that states the amount the person still has to pay now: the total or net amount payable, the balance due, or the amount demanded. Do not pick a line with an amount already paid, one of the charges that add up to the total, or the amount payable after the due date.
Copy that line exactly as printed and write nothing else. If the notice asks for no payment, answer NONE. If the line is there but its amount is covered, stained, torn, faded or cut off, answer UNREADABLE.""",
    "time": """Find the one line on this notice that states the time at which the person has to be present somewhere (the reporting time if there is one). Do not pick office hours, the time the notice was printed or the time of an earlier visit.
Copy that line exactly as printed and write nothing else. If the person does not have to be anywhere at a set time, answer NONE. If the line is there but its time is covered, stained, torn, faded or cut off, answer UNREADABLE.""",
    "action": """Does this notice ask the person who received it to do something: pay money, go somewhere, hand in documents or collect something? Answer YES or NO and write nothing else.""",
}

# "Read me all of it": the whole page in reading order, private details left out.
READ_ALL = """Read this notice aloud for a blind person, from top to bottom in the order a person would read it. Give plain sentences, no Markdown and no tables: say each table row as a short sentence. Leave out account numbers, consumer numbers, identity numbers, phone numbers and the person's address, and say "number left out" in their place. Where a part is covered, torn, faded or cut off, say "this part cannot be read". Do not add anything that is not on the page."""

# Plain reading, used only as a comparison in the evaluation.
PLAIN_OCR = "Extract all text from this page."

# A question the listener asks afterwards.
ASK = """A blind person is holding this notice and asks: "{question}"
Answer in one or two short sentences from what is printed on the page. If the page does not say, answer "The notice does not say." If that part cannot be read, say so. Do not say account numbers, phone numbers or the person's address unless the question asks for exactly that."""
