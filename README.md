# Sunao

Sunao reads a printed notice aloud to a blind person, what to do and by when first, hiding account numbers and saying which part it could not read.

Built for the Patram Innovision Hackathon by BharatGen, Track 4 (Built for Bharat). The page is read by Patram 1.5, self-hosted.

**Status, 24 December 2026:** the first full evaluation has been run and is reported below as it came out. A second version of the checks is being prepared and will be tested once on 36 new notices; both versions will stay on this page.

## What it does

A person takes a photo of a notice: an electricity bill, a bank letter, an admit card, a tax demand. Sunao answers in a few spoken sentences, in English or Hindi:

> You have to pay 1,840 rupees by 5 January 2027. This is an electricity bill from Sabarmati Urban Power Ltd. It is addressed to Sunita Devi.

- The instruction comes first: what to do, how much, by when, where.
- Account numbers, phone numbers and the address on the page are not read out.
- If a part is covered, faded or outside the photo, Sunao says "I could not read the date" and does not guess.
- The page is read twice, the second time from a sharpened copy of the photo. If the two readings differ on a date, an amount or a time, Sunao says both and asks the listener to have it checked.
- A third question asks Patram only about the condition of the page: which printed values are covered, and whether an edge of the page is outside the photo.

## Results of the first version

Run once on 36 synthetic test notices, after the prompts and rules were fixed at commit `278c31c`. Twelve other notices were used while writing the prompts and are not counted here. Seven of the 36 have a value covered or cut off on purpose. For every field of every notice the question is what the listener ends up with: the right thing, a spoken warning, or a wrong thing said plainly (a silent error).

| Patram 1.5, self-hosted | fields right | warned aloud | silent errors | seconds a page | cost per 1,000 pages |
|---|---|---|---|---|---|
| full weights (float16), 2 x Tesla T4 | 91% (210/232) | 1% (3/232) | 8% (19/232) | 26.0 | $5.07 (Rs 481) |
| 4-bit weights, 1 x Tesla T4 | 88% (205/232) | 1% (3/232) | 10% (24/232) | 22.1 | $2.14 (Rs 204) |

By field, full weights: action 33/36, date 29/36, amount 30/36, time 33/36, place 13/16, sender 36/36, addressee 36/36. The price is $0.35 for one T4 for an hour ([Google Cloud GPU pricing](https://cloud.google.com/compute/gpus-pricing), read on 24 December 2026).

Against having the page read out from top to bottom (36 test notices, full weights):

| what the listener gets | speech until the instruction is heard (median) | private details spoken |
|---|---|---|
| Tesseract OCR read out | 31.5 s | 79 of 115 |
| Patram 1.5 plain OCR read out | 30.6 s | 109 of 115 |
| Sunao | 6.4 s | 0 of 115 |

What went wrong, all of it listed in [`results/report-test.md`](results/report-test.md):

- The 19 silent errors are in 11 of the 36 notices. Three notices got the wrong instruction: an appointment slip was read as "nothing to do", a pharmacy cash memo that was already paid was read as a bill to pay, and a slip for collecting a lab report was read as a payment.
- Of the 9 values covered or cut off on purpose, Sunao said "I could not read" for 7. For the other two it gave the date the letter was written.
- Photocopies were the hardest pages: 74% of their fields right, against 88% to 100% for the other five kinds of capture.
- The two extra questions took silent errors from 24 to 19 and more than doubled the time for a page (10.6 s to 26.0 s).

Public benchmark: on the first 150 receipts of the [SROIE](https://rrc.cvc.uab.es/?ch=13) test split (company, date, address, total), Patram 1.5 with one prompt of ours scores F1 76.5 when the text must match exactly and 89.0 when the same value in another format counts; with 4-bit weights 75.8 and 88.5. The receipts are downloaded when the evaluation runs and are not stored here.

## Run the evaluation again

```
pip install pillow pyarrow
python eval/run_eval.py --split test          # prints every table from the saved model outputs, no GPU needed
```

To have Patram 1.5 read every page again, on a machine with two 16 GB GPUs (a free Kaggle T4 x 2 session is what we used; `kaggle/run_on_kaggle.py` is the exact script):

```
pip install torch transformers==4.57.6 accelerate einops bitsandbytes huggingface_hub pillow pyarrow
python eval/run_eval.py --run fp16 4bit --split all --plain --sroie 150
```

The weights are fetched from the public release and every file is checked against the official file list (`sunao/official_files.json`) before the model is loaded. Model answers are saved under `results/raw/` exactly as written, and scoring starts from those files.

## What is in the repository

| Path | What it is |
|---|---|
| `sunao/` | prompts for Patram 1.5, parsing of its answers, the spoken message (English and Hindi), scoring |
| `app/` | the web app: one large button, spoken result, follow-up questions |
| `data/notices/` | 48 synthetic notices with answers (`labels.json`): 36 for the test, 12 used while writing the prompts |
| `results/` | the model's answers for every page (`raw/`) and the reports made from them |
| `notices/` | the script that drew those notices |
| `eval/run_eval.py` | the evaluation, one script |
| `kaggle/` | scripts that run the evaluation and the app on a free Kaggle GPU session |
| `tests/` | unit tests (`pytest`) |

All notices are synthetic. The senders, people, addresses and numbers on them are invented.

## Licence

Apache 2.0. Patram 1.5 is released by BharatGen under Apache 2.0.
