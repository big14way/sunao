# Sunao: a printed notice, heard as what to do and by when

Patram Innovision Hackathon, Track 4 (Built for Bharat). Repository: https://github.com/big14way/sunao

## Problem

A blind person in India who gets an electricity bill, a bank letter or an admit card on paper has two choices today: ask someone to read it, or point a text-reading app at it. The app reads the page from the top. On our test notices the listener waits a median of 31 seconds before the due date and the amount have both been read out, has to pick them out from the other dates and amounts on the page, and hears the consumer number, phone number and address spoken aloud on the way. When a stamp or a fold hides the date, the app says nothing about it.

## Approach

Sunao takes one photo and answers with a few fixed sentences: what to do, how much, by when and where; then who sent it. Patram 1.5 does all the reading, self-hosted. Three questions go to it for each page:

1. **Main reading.** One OCR 3.0 prompt that names the eight things to read, the format of each (dates as YYYY-MM-DD, time in 24 hours, amount as a number), what to leave out (account numbers, phone numbers, the address) and when to answer "UNREADABLE" in place of a value.
2. **Second reading** of a contrast-stretched, sharpened copy of the same photo. A date, amount or time is spoken plainly only if both readings agree. If they differ, Sunao says both and asks the listener to have it checked.
3. **Page condition.** Patram is asked which printed values are covered and which edge of the page is outside the photo. Anything it lists is spoken as "I could not read the date", with advice to take the photo again from further away.

Nothing the model writes freely is spoken except the sender's name, the place and a few words saying what the notice is. The same message is available in Hindi, and the listener can ask a question or have the whole page read in order with numbers left out.

## Evaluation

- **Notices we drew: 48** (36 test, 12 used while writing the prompts), 25 kinds, English with Hindi, as scans, photos, photocopies, dim, low-resolution and tilted pages. Seven test notices have a field covered or cut off. Answers were written before any run, and the prompts were frozen before the test notices were run once.
- **Real notices: 11**, published by their issuers (a bank's sample card statement, a masked electricity bill in Kannada and English, fee, court and scholarship notices). Answers were written from the pages before the model saw them. Four more were found and left out before any run; the reasons are in `data/real/labels.json`.
- **Public benchmark:** the first 150 receipts of the SROIE test split.
- **Compared with:** Tesseract and Patram's own plain reading, each read out from top to bottom.
- **Scoring:** each field is right, warned aloud, or a silent error (a wrong value spoken as if it were certain).

One script, `eval/run_eval.py`, runs everything and prints every table. Model answers are saved as written, so the tables can also be reprinted without a GPU.

## Results (version 1, 36 test notices)

| | Sunao, full weights | Sunao, 4-bit | Tesseract read out | Patram plain read out |
|---|---|---|---|---|
| Fields right | 91% (210/232) | 88% (205/232) | | |
| Warned aloud | 1% (3) | 1% (3) | | |
| Silent errors | 8% (19) | 10% (24) | | |
| Date and amount both heard correctly | 86% (25/29) | 79% (23/29) | 83% (24/29) | 100% (29/29) |
| Seconds of speech until they are heard | 6.4 | 5.8 | 31.5 | 30.6 |
| Private details spoken, of 115 printed | 0 | 0 | 79 | 109 |

**Real notices (11, version 1).** 90% of fields right on both weight settings (53/59); 5 silent errors on full weights (8%) and 4 on 4-bit (7%). The action was right on all 11. Date and amount were both heard correctly on 7 of the 8 notices that print them, after a median of 3.8 seconds of speech, against 48.0 seconds for Tesseract read out (6 of 8) and 52.1 for Patram's plain reading (7 of 8). Private details spoken: 0 of 5, against 2 and 4. Time a page was 26.8 seconds on full weights and 25.2 on 4-bit, close to the drawn notices.

SROIE, 150 receipts, full weights: F1 89.0 when a date or total counts by its value, 76.5 by exact text (4-bit: 88.5 and 75.8).

**Speed and cost on a free Kaggle Tesla T4 (16 GB).** 4-bit weights fit on one T4: 22.1 seconds a page for all three questions (2.7 pages a minute), 8.8 seconds for the main reading alone, $2.14 (about Rs 204) per 1,000 pages at $0.35 a GPU hour. Full float16 weights need two T4s: 26.0 seconds a page, $5.07 per 1,000 pages. Quantisation costs 3 points of accuracy (91% to 88%) and adds 5 silent errors.

## Failures

Version 1 does not reach zero silent errors. The 19 on full weights sit in 11 notices:

- **Wrong action, three notices.** A paid pharmacy cash memo was read as a bill to pay ("pay 486 rupees by 21 December at 6:42 in the evening", the time printed on the receipt). A photocopied driving-test appointment was read as nothing to do. A lab slip to collect was read as a payment. A wrong action also makes the date, time and place wrong, which is 11 of the 19.
- **Covered dates, two notices.** Where the due date was covered, the model gave another date printed on the page and the page-condition question did not list it. Covered or cut-off fields were flagged 7 times out of 9.
- **Photocopies** are the weakest capture: 74% of fields right, against 88% to 100% for the others.
- The two checks together remove 5 of the 24 silent errors of the main reading alone and take 15 more seconds a page.
- The 12 notices used while writing the prompts scored 76 of 76, so they were too easy a guide to the test set.

We could not reach a blind or low-vision person during the hackathon, so there is no user feedback here; the evidence is measurement only.

## Next steps

Trials with blind users through a disability organisation; a third check aimed at the action (asking separately whether anything is still owed); more real notices in Hindi and other scripts; batching the three questions to bring the time under 15 seconds a page.
