# Sunao: a printed notice, heard as what to do and by when

Patram Innovision Hackathon, Track 4 (Built for Bharat). Repository: https://github.com/big14way/sunao. Demo: https://sunaohq.vercel.app (sample notices replay saved answers; a photo of your own is read live by https://huggingface.co/spaces/alanmik/sunao on a free shared GPU, a few photos a day for each visitor). Your own GPU session: `notebooks/sunao_colab.ipynb`. Video (2:57): https://youtu.be/YK5MgsyWMQw.

## Problem

A blind person in India who gets an electricity bill, a bank letter or an admit card on paper can ask someone to read it, or point a text-reading app at it. The app reads the page from the top. On our test notices the listener waits a median of 37 to 40 seconds (second test set) before the due date and the amount have both been read out, has to pick them out from the other dates and amounts on the page, and hears the consumer number, phone number and address spoken aloud on the way. When a stamp or a fold hides the date, the app says nothing about it.

## Approach

Sunao takes one photo and answers with a few fixed sentences: what to do, how much, by when and where; then who sent it. Patram 1.5 does all the reading, self-hosted. Each page gets these questions:

1. **Main reading.** One OCR 3.0 prompt that names the eight things to read, the format of each, what to leave out (account numbers, phone numbers, the address) and when to answer "UNREADABLE".
2. **Second reading** of a contrast-stretched, sharpened copy of the photo. A date, amount or time is spoken plainly only if both readings agree; otherwise Sunao says both and asks the listener to have it checked.
3. **Page condition.** Which printed values are covered, and which edge of the page is outside the photo. Anything listed is spoken as "I could not read the date".
4. **Kind of paper** (version 2): bill, receipt, appointment, documents, pick-up or information. If it does not fit the instruction of the main reading, Sunao says it is not sure what the notice asks.
5. **Issue date** (version 2). A deadline that is not later than the day the page was written is not spoken.

Only the sender's name, the place and a few words about the notice are spoken as the model wrote them. The message is also available in Hindi.

## Evaluation

- **First set, 48 drawn notices:** 36 test and 12 used while writing the prompts. Version 1 was frozen (commit `278c31c`), then run once on the 36.
- **Second set, 36 new drawn notices,** committed with their answers (`f6a0c50`) before version 2 was frozen (`af94746`). Version 2 was tuned on the first set only, so this set is held out for both versions.
- **Real set, 11 notices published by their issuers** (a bank's sample card statement, a masked electricity bill in Kannada and English, fee, court and scholarship notices). Answers were written from the pages before any run; four more were left out beforehand, with reasons in `data/real/labels.json`. Unseen for version 1 only: version 1's report on them (`a5cc12b`) was in the repository before version 2 was frozen, so they are not a held-out test of version 2.
- **Public benchmark:** the first 150 receipts of the SROIE test split.
- **Compared with:** Tesseract, and Patram's own plain reading, each read out from top to bottom.
- **Scoring:** each field is right, warned aloud, or a silent error (a wrong value spoken as if certain).

The drawn notices cover scans, photos, photocopies, dim, low-resolution and tilted pages, in English with Hindi. One script, `eval/run_eval.py`, prints every table; model answers are saved as written, so the tables reprint without a GPU.

## Results (full float16 weights; right / warned aloud / silent errors)

| | Version 1 | Version 2 |
|---|---|---|
| First set, 232 fields (version 2 was tuned here) | 210 / 3 / 19 | 219 / 6 / 7 |
| Second set, 231 fields, unseen by both versions | 204 / 8 / 19 | 203 / 13 / 15 |
| Real notices, 59 fields, unseen by version 1 only | 53 / 1 / 5 | 51 / 5 / 3 |
| Wrong instruction spoken with no warning, second set | 2 | 0 |

Most of version 2's gain on the set it was tuned on did not carry over: silent errors fell from 19 to 7 there, but from 19 to 15 on the second set, the only pages version 2 had not seen. What did carry over is the instruction: on the second set version 2 never spoke a wrong instruction without a warning. On the real notices silent errors went from 5 to 3 and no instruction was wrong in either version, but those pages were not unseen for version 2. The price is false alarms. On the second set it said "I am not sure what this notice asks of you" for five notices whose instruction was right, and on the real set it withdrew one correct date and one correct instruction.

Against a read-out, on the second set (version 2):

| | Sunao | Tesseract read out | Patram plain read out |
|---|---|---|---|
| Date and amount both heard correctly | 80% (24/30) | 83% (25/30) | 100% (30/30) |
| Seconds of speech until they are heard | 9.6 | 36.8 | 39.6 |
| Private details spoken, of 110 printed | 0 | 73 | 106 |

Patram's plain reading contains the right date and amount on every page; Sunao's gain is in time and privacy, and it loses values it withholds or gets wrong. On the real set Sunao gave both on 7 of 8 notices after 3.8 seconds, against 48 to 52 seconds.

SROIE, 150 receipts: F1 89.0 when a date or total counts by its value, 76.5 by exact text (4-bit: 88.5 and 75.8).

**Speed and cost on free Kaggle Tesla T4s (16 GB), second set.** 4-bit weights fit on one T4: 31.7 seconds a page for version 2's five questions (1.9 pages a minute), $3.08 (Rs 293) per 1,000 pages at $0.35 a GPU hour (the GPU alone; the virtual machine is extra); version 1's three questions take 24.1 seconds and $2.34. Float16 needs two T4s: 32.4 seconds, $6.30. Quantisation: 206 / 8 / 17 on 4-bit against 203 / 13 / 15 on float16, and one private detail spoken of 110 (none on float16). On the first set version 1 lost 3 points on 4-bit (91% to 88%). On the Hugging Face ZeroGPU Space, with float16 weights, the five questions took 8.7 to 12.1 seconds of model time a page (seven pages read on 25 December 2026).

## Failures

- **15 silent errors remain on the second set, in 8 notices.** Three notices that are mostly in Hindi or romanised Hindi account for nine: a wrong month, a stray amount, a missed place. Dim pages are the weakest capture there (68% of fields right).
- **Covered values:** Sunao said "I could not read" for 6 of 9 on the second set. On a tax notice cut off at the bottom it spoke another date and a figure from a table.
- **Real notices:** a payment date was spoken where the page gives none, a subdivision name was read as the sender of a bill whose company name is printed in Kannada only, and a placeholder name of x's was read out.
- **The second reading adds little.** Without it version 2 scores 206 / 8 / 17 on the second set in 21.6 seconds a page.
- **No user feedback.** We could not reach a blind or low-vision person during the hackathon; the evidence here is measurement only.

## Next steps

Trials with blind users through a disability organisation; a sentence for "this page gives no last date" in place of "I could not read the date"; more real notices in Hindi and other scripts; dropping the second reading to bring a page under 22 seconds.
