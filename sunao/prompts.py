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

# The condition of the page, not its meaning (OCR 3.0 can describe image quality and layout).
DAMAGE = """Look at the condition of this page, not at what it means. Is any printed value hidden or lost: covered by a stain, by ink, by a marker line or a sticker, punched or torn out, worn away, or missing because the photo does not show the whole page?
Answer with JSON only, with exactly these keys:
"hidden": a list with the printed label of each value that cannot be read, each exactly as printed (an empty list if every value can be read)
"cut_off": which side of the page is outside the photo: "left", "right", "top", "bottom", or "none" if the whole page is in the photo"""

# Version 2 adds two short questions that look at the page from other sides. Both wordings were
# chosen on the 48 notices of the first set, after that set had been used to test version 1.
KIND = """What kind of paper is this for the person it is addressed to? Choose exactly one:
BILL: this person still has to pay money (a bill, a demand, dues, an instalment, a fee)
RECEIPT: the money has already been paid and nothing more is due
APPOINTMENT: this person must come to a place on a set date (examination, test, hearing, check-up, camp, interview)
DOCUMENTS: this person must hand in or send papers, a form or a certificate
PICKUP: an article is waiting for this person to pick up (a parcel, a card, a report, a certificate)
INFORMATION: the page only informs and this person has nothing to do
Answer with the one word only."""

# The one date on a page that is never the date to act on.
ISSUED = """On what date was this page itself written or issued? This is the date of the letter, bill or slip (often labelled "Date", "Dated", "Bill date", "Date of issue" or "दिनांक"), not a due date and not the date of an appointment.
Answer with that date exactly as printed, or NONE if the page has no such date."""

# "Read me all of it": the whole page in reading order, private details left out.
READ_ALL = """Read this notice aloud for a blind person, from top to bottom in the order a person would read it. Give plain sentences, no Markdown and no tables: say each table row as a short sentence. Leave out account numbers, consumer numbers, identity numbers, phone numbers and the person's address, and say "number left out" in their place. Where a part is covered, torn, faded or cut off, say "this part cannot be read". Do not add anything that is not on the page."""

# Plain reading, used only as a comparison in the evaluation.
PLAIN_OCR = "Extract all text from this page."

# A question the listener asks afterwards.
ASK = """A blind person is holding this notice and asks: "{question}"
Answer in one or two short sentences from what is printed on the page. If the page does not say, answer "The notice does not say." If that part cannot be read, say so. Do not say account numbers, phone numbers or the person's address unless the question asks for exactly that."""
