# Sunao

Sunao reads a printed notice aloud to a blind person, what to do and by when first, hiding account numbers and saying which part it could not read.

Built for the Patram Innovision Hackathon by BharatGen, Track 4 (Built for Bharat). Every page is read by Patram 1.5, self-hosted on free Kaggle and Colab T4 GPUs.

- **Try it without a GPU:** https://sunaohq.vercel.app replays Patram 1.5's saved answers for the sample notices, with speech in English and Hindi.
- **Try a photo of your own on a free GPU:** open [`notebooks/sunao_colab.ipynb`](https://colab.research.google.com/github/big14way/sunao/blob/main/notebooks/sunao_colab.ipynb) in Colab, choose the T4 runtime and run the one cell. The first run takes about 12 minutes to download and load Patram 1.5.
- **Write-up, two pages:** [`docs/WRITEUP.md`](docs/WRITEUP.md)

## What it does

A person takes a photo of a notice: an electricity bill, a bank letter, an admit card, a tax demand. Sunao answers in a few spoken sentences, in English or Hindi:

> You have to pay 1,840 rupees by 5 January 2027. This is an electricity bill for December 2026 from Sabarmati Urban Power Ltd. It is addressed to Sunita Devi.

- The instruction comes first: what to do, how much, by when, where.
- Account numbers, phone numbers and the address on the page are not read out.
- If a value is covered, faded or outside the photo, Sunao says "I could not read the date" and does not guess.
- If its checks disagree, it says so: "I am not sure of the date: I read 31 December 2026, and on a second look 31 January 2027. Please ask someone to check it."

The listener can then ask a question about the page, or have all of it read in order with the numbers left out.

## For judges

| Track 4 asks for | Where it is |
|---|---|
| A public repository with a working product | this repository; the app is `app/` ([live replay](https://sunaohq.vercel.app), [Colab with the model](https://colab.research.google.com/github/big14way/sunao/blob/main/notebooks/sunao_colab.ipynb)) |
| Patram, self-hosted, reads the documents | `sunao/patram.py` loads `bharatgenai/Patram1.5-7B`; `sunao/weights.py` checks every weight file against the official file list before loading; each run records the model revision and GPUs in `results/raw/patram-*/_run.json` |
| 30 or more target documents with accuracy for each field | 83 test documents: [36 notices](results/report-test.md), [36 more](results/report-test2.md), [11 real notices](results/report-real.md); every report starts with the table by field |
| An evaluation on a public benchmark | SROIE receipts, 150 of the test split, last section of [`results/report-test.md`](results/report-test.md) |
| Speed and cost on a named GPU, and what quantisation changes | "Speed and cost" below; 4-bit against full weights, field by field, in each report |
| One script that reruns the evaluation | `eval/run_eval.py` ("Run the evaluation again" below) |
| Synthetic or public data only | the 84 notices in `data/notices/` are drawn by `notices/build.py` with invented senders and people; the real notices and the receipts are downloaded from their publishers when the evaluation runs and are not stored here |
| A write-up of two pages | [`docs/WRITEUP.md`](docs/WRITEUP.md) |

## How a page is read

Patram 1.5 is asked five questions about each photo. Fixed rules then decide what is spoken.

1. **Main reading:** one prompt that asks for the sender, the addressee, what to do, the date, the time, the place and the amount, and tells Patram to answer "UNREADABLE" for a value it cannot see.
2. **Second reading** of a sharpened copy of the photo. A date, amount or time is spoken plainly only if both readings give it.
3. **Page condition:** which printed values are covered, and whether an edge of the page is outside the photo.
4. **Kind of paper:** bill, receipt, appointment, request for documents, something to pick up, or information. If this does not fit the instruction of the main reading, Sunao says it is not sure what the notice asks.
5. **Date of issue:** if the date to act on is not later than the day the page was written, the letter's own date was read by mistake, and Sunao says it could not read the date.

Questions 1 to 3 are version 1. Questions 4 and 5 were added as version 2 after the first test.

## Results

For every field of every notice the question is what the listener ends up with: the right thing, a spoken warning, or a wrong thing said plainly (a silent error). The answers were written before any model run.

Each version was fixed in a commit before the pages that test it were read:

- Version 1 (commit `278c31c`) was run once on 36 notices we drew.
- Its failures were studied and version 2 was written (commit `af94746`). Before that, 36 new notices were drawn (commit `f6a0c50`). Both versions were then scored on the new notices and on 11 real notices from the same saved answers.

Full weights (float16) on 2 x Tesla T4:

| test set | version | fields right | warned aloud | silent errors |
|---|---|---|---|---|
| first set, 36 notices | 1 | 91% (210/232) | 1% (3/232) | 8% (19/232) |
| second set, 36 new notices | 1 | 88% (204/231) | 3% (8/231) | 8% (19/231) |
| second set, 36 new notices | 2 | 88% (203/231) | 6% (13/231) | 6% (15/231) |
| 11 real notices | 1 | 90% (53/59) | 2% (1/59) | 8% (5/59) |
| 11 real notices | 2 | 86% (51/59) | 8% (5/59) | 5% (3/59) |

Version 2 on the second set, by field (right / warned / silent error): action 29 / 7 / 0, date 28 / 3 / 5, amount 30 / 2 / 4, time 33 / 1 / 2, place 12 / 0 / 3, sender 36 / 0 / 0, addressee 35 / 0 / 1.

What version 2 changed, and what it did not:

- On the second set and the real notices, version 2 never gave a wrong instruction without a warning (action: 0 silent errors in 47 notices). Version 1 did so twice on the second set.
- The price was more warnings that were not needed: on the second set, five correct instructions were given with "I am not sure what this notice asks of you" in front of them.
- On the 48 notices version 2 was written from, its silent errors fell from 19 to 7. On the new 36 they fell from 19 to 15, and on the real 11 from 5 to 3. Most of the gain seen while writing it did not carry over to new pages.

Against having the page read out from top to bottom (second set, full weights):

| what the listener gets | speech until the instruction is heard (median) | private details spoken |
|---|---|---|
| Tesseract OCR read out | 36.8 s | 73 of 110 |
| Patram 1.5 plain OCR read out | 39.6 s | 106 of 110 |
| Sunao, version 2 | 9.6 s | 0 of 110 |

What still goes wrong, all of it listed notice by notice in the reports:

- **Covered or cut-off values:** Sunao said "I could not read" for 6 of the 9 hidden on purpose in the second set (7 of 9 in the first). On one page with the bottom cut off it spoke a date printed higher up and an amount the page does not print.
- **Hindi:** three of the eight notices with silent errors in the second set are mainly in Hindi or romanised Hindi (a wrong month, a missed camp place and time).
- **4-bit weights** spoke one private detail of 110: the name of an operation, carried in the description of a hospital slip.
- **Real notices:** a hostel fee date was spoken although the page gives no last date; a sender printed only in Kannada was read as the name of the subdivision; a specimen bill's addressee was read out as a row of x.

Public benchmark: on the first 150 receipts of the [SROIE](https://rrc.cvc.uab.es/?ch=13) test split (company, date, address, total), Patram 1.5 with one prompt of ours scores F1 76.5 when the text must match exactly and 89.0 when the same value in another format counts; with 4-bit weights 75.8 and 88.5.

## Speed and cost

Measured on free Kaggle Tesla T4 GPUs, second test set, version 2 (five questions a page). The price is $0.35 for one T4 for an hour ([Google Cloud GPU pricing](https://cloud.google.com/compute/gpus-pricing), read on 24 December 2026).

| weights | GPUs | peak GPU memory | seconds a page | cost per 1,000 pages | fields right | silent errors |
|---|---|---|---|---|---|---|
| full (float16) | 2 x T4 | 8.6 + 9.7 GB | 32.4 | $6.30 (Rs 599) | 88% (203/231) | 6% (15/231) |
| 4-bit (NF4) | 1 x T4 | 8.1 GB | 31.7 | $3.08 (Rs 293) | 89% (206/231) | 7% (17/231) |

4-bit weights fit one T4 and halve the cost, for two more silent errors in 231 fields. The main reading alone takes about 10 seconds; the four checks take the rest. Each report has a table of what every check adds and what it costs in seconds, including version 2 without the second reading (21.6 s a page, 17 silent errors in place of 15).

## Run the evaluation again

```
python eval/run_eval.py --split test2      # or test, dev, real: prints every table from the saved answers
```

This needs Python 3.10 or later and nothing else: no GPU and no packages.

To have Patram 1.5 read every page again, on a machine with two 16 GB GPUs (a free Kaggle T4 x 2 session is what we used; `kaggle/run_on_kaggle.py` is the exact script):

```
pip install torch transformers==4.57.6 accelerate einops bitsandbytes huggingface_hub pillow pyarrow
python eval/run_eval.py --run fp16 4bit --split all --plain --sroie 150
```

The weights are fetched from the public release and every file is checked against the official file list (`sunao/official_files.json`). Model answers are saved under `results/raw/` exactly as written, and scoring starts from those files.

## Run the app

```
pip install pillow fastapi uvicorn python-multipart
python app/server.py --recorded            # no GPU: replays the saved answers for the sample notices
python app/server.py --mode 4bit           # with a 16 GB GPU and the packages above: reads any photo
```

Then open http://127.0.0.1:8000.

## What is in the repository

| Path | What it is |
|---|---|
| `sunao/` | prompts for Patram 1.5, the rules that combine its answers, the spoken message (English and Hindi), scoring |
| `app/` | the web app: one large button, spoken result, follow-up questions |
| `data/notices/` | 84 synthetic notices with answers (`labels.json`): 12 used while writing the prompts, 36 in the first test set, 36 in the second |
| `data/real/` | the list of 11 real notices, where each is published, and their answers |
| `notices/` | the script that drew the synthetic notices |
| `eval/run_eval.py` | the evaluation, one script |
| `results/` | Patram's answers for every page (`raw/`) and the reports made from them |
| `kaggle/`, `notebooks/` | scripts that run the evaluation and the app on free Kaggle and Colab GPUs |
| `docs/WRITEUP.md` | the write-up |
| `tests/` | unit tests (`pytest`) |

## Licence

Apache 2.0. Patram 1.5 is released by BharatGen under Apache 2.0.
