# Sunao

Sunao reads a printed notice aloud to a blind person, what to do and by when first, hiding account numbers and saying which part it could not read.

Built for the Patram Innovision Hackathon by BharatGen, Track 4 (Built for Bharat). Every page is read by Patram 1.5, self-hosted on free Kaggle and Colab T4 GPUs.

- **Watch it (3 minutes):** https://youtu.be/YK5MgsyWMQw
- **Try it:** https://sunaohq.vercel.app. The sample notices replay Patram 1.5's saved answers; the big button sends a photo of your own to Patram 1.5 running on a free shared GPU and speaks the answer about 15 seconds later, in English and Hindi.
- **The same live reading, with every answer the model gave:** https://huggingface.co/spaces/alanmik/sunao. The free GPU has a daily allowance per visitor (a handful of photos); signing in to a free Hugging Face account on that page allows more.
- **Or run it on a free GPU of your own:** open [`notebooks/sunao_colab.ipynb`](https://colab.research.google.com/github/big14way/sunao/blob/main/notebooks/sunao_colab.ipynb) in Colab, choose the T4 runtime and run the one cell. The first run takes about 12 minutes to download and load Patram 1.5.
- **Write-up, two pages:** [`docs/WRITEUP.pdf`](docs/WRITEUP.pdf) ([text](docs/WRITEUP.md))

## The problem

A blind person in India who gets an electricity bill, a bank letter or an admit card on paper can ask someone to read it, or point a text-reading app at it. The app reads the page from the top: the letterhead, the reference numbers, the address, every row of the table. On our test notices the listener sits through a median of 37 to 40 seconds of that before the due date and the amount have both been spoken, and hears the consumer number, the account number and the phone number on the way. Nothing tells them when a stain or the edge of the photo has hidden the one value that matters.

Patram 1.5 can already read all of these pages: read out as plain text, the printed date and amount were both in its output on 30 of 30 notices. What the listener lacks is the order, the leaving out and the warning. Sunao gets those from the same model, by asking it for the fields of an instruction in place of the text of a page.

## What it does

A person takes a photo of a notice: an electricity bill, a bank letter, an admit card, a tax demand. Sunao answers in a few spoken sentences, in English or Hindi:

> You have to pay 1,840 rupees by 5 January 2027. This is an electricity bill for December 2026 from Sabarmati Urban Power Ltd. It is addressed to Sunita Devi.

- The instruction comes first: what to do, how much, by when, where.
- Account numbers, phone numbers and the address on the page are not read out.
- If a value is covered, faded or outside the photo, Sunao says "I could not read the date" and does not guess.
- If its checks disagree, it says so: "I am not sure of the date: I read 31 December 2026, and on a second look 31 January 2027. Please ask someone to check it."

The listener can then ask a question about the page, or have all of it read in order with the numbers left out.

## For judges: where each requirement and criterion is met

| Track 4 asks for | Where it is |
|---|---|
| A public repository with a working product | this repository; the app is `app/` ([live replay](https://sunaohq.vercel.app), [live with the model](https://huggingface.co/spaces/alanmik/sunao), [Colab with the model](https://colab.research.google.com/github/big14way/sunao/blob/main/notebooks/sunao_colab.ipynb)) |
| Patram, self-hosted, reads the documents | `sunao/patram.py` loads `bharatgenai/Patram1.5-7B`; `sunao/weights.py` checks every weight file against the official file list before loading; each run records the model revision and GPUs in `results/raw/patram-*/_run.json` |
| 30 or more target documents with accuracy for each field | 83 test documents: [36 notices](results/report-test.md), [36 more](results/report-test2.md), [11 real notices](results/report-real.md); every report starts with the table by field |
| An evaluation on a public benchmark | SROIE receipts, 150 of the test split, last section of [`results/report-test.md`](results/report-test.md) |
| Speed and cost on a named GPU, and what quantisation changes | "Speed and cost" below; 4-bit against full weights, field by field, in each report |
| A video of up to 3 minutes | https://youtu.be/YK5MgsyWMQw (2:57; it shows saved answers, then Patram 1.5 reading one page live) |
| One script that reruns the evaluation | `eval/run_eval.py` ("Run the evaluation again" below) |
| Synthetic or public data only | the 84 notices in `data/notices/` are drawn by `notices/build.py` with invented senders and people; the real notices and the receipts are downloaded from their publishers when the evaluation runs and are not stored here |
| A write-up of two pages | [`docs/WRITEUP.pdf`](docs/WRITEUP.pdf) |

| Judging criterion | Where to look for a minute |
|---|---|
| Evaluation quality (25) | "Results": two versions, with the commits that show which pages each had not seen; two baselines; every failure listed |
| Results (25) | the tables under "Results"; `python eval/run_eval.py --split test2` reprints them from the saved answers |
| Use of Patram 1.5 (20) | "What Patram 1.5 does here" |
| Problem and impact (15) | "The problem" and "Speed and cost" |
| Demo and documentation (15) | [the video](https://youtu.be/YK5MgsyWMQw), "Try it", the live replay, the live page with the model, the Colab notebook, the write-up |

## Try it

1. Open https://sunaohq.vercel.app. Under "Sample notices", click the first picture, an electricity bill. You should see and hear: "You have to pay 1,840 rupees by 5 January 2027. This is an electricity bill for December 2026 from Sabarmati Urban Power Ltd. It is addressed to Sunita Devi." This page needs no GPU and no account; it replays what Patram 1.5 answered for these pages during the evaluation.
2. Click the fourth picture, an electricity bill with a brown stain over its due date. You should hear "You have to pay 2,215 rupees. I could not read the date. That part of the page is covered, unclear or outside the photo."
3. Press "हिंदी में सुनें" to hear the same message in Hindi.
4. For a photo of your own, with the model running: on https://sunaohq.vercel.app press the big button and choose a photo of a notice. About 15 seconds later you should hear the instruction, then a line saying how many seconds Patram 1.5 took. The same reading with the model's answer to each question is at https://huggingface.co/spaces/alanmik/sunao: choose a photo and press "Read this notice". Both use one free shared GPU. Hugging Face's stated allowance without signing in is two minutes of GPU a day. In our own use on 25 December 2026, six photos from one network were read; one request in between was refused ("ZeroGPU quota exceeded") while the page still asked for a 60-second GPU slot, and none after the slot was cut to 30 seconds. When the allowance does run out, the app says so aloud; the video shows one live reading from 1:29. Signing in to a free Hugging Face account on the Space page gives five minutes a day.
5. The same on a GPU of your own: open the [Colab notebook](https://colab.research.google.com/github/big14way/sunao/blob/main/notebooks/sunao_colab.ipynb), choose the T4 runtime, run the one cell, and use the yellow button in the app that opens under it. A page takes about half a minute.

The same replay runs on a laptop:

```
pip install pillow fastapi uvicorn python-multipart
python app/server.py --recorded
```

Then open http://127.0.0.1:8000 and open the box "Try a sample notice" at the bottom of the page.

## How a page is read

Patram 1.5 is asked five questions about each photo. Fixed rules then decide what is spoken.

1. **Main reading:** one prompt that asks for the sender, the addressee, what to do, the date, the time, the place and the amount, and tells Patram to answer "UNREADABLE" for a value it cannot see.
2. **Second reading** of a sharpened copy of the photo. A date, amount or time is spoken plainly only if both readings give it.
3. **Page condition:** which printed values are covered, and whether an edge of the page is outside the photo.
4. **Kind of paper:** bill, receipt, appointment, request for documents, something to pick up, or information. If this does not fit the instruction of the main reading, Sunao says it is not sure what the notice asks.
5. **Date of issue:** if the date to act on is not later than the day the page was written, the letter's own date was read by mistake, and Sunao says it could not read the date.

Questions 1 to 3 are version 1. Questions 4 and 5 were added as version 2 after the first test.

## What Patram 1.5 does here

Patram 1.5 is the only model in Sunao. Everything spoken comes from its answers; our code only compares them and fills fixed sentences.

| Patram 1.5 feature | What it drives in Sunao |
|---|---|
| Key-value extraction to JSON from the page image, no separate OCR step | the main reading: sender, action, date, time, place, amount, in one call |
| Abstention | the prompt tells it to answer "UNREADABLE" for a value it cannot see. In the main reading it did so for 6 of the 18 values hidden on purpose in the two test sets (5 of 8 amounts, 1 of 2 times) and for none of the 8 hidden due dates: there it gave another date printed on the page. That is why Sunao also asks about the condition of the page and the date of issue; when Patram answers the date-of-issue question with its own `<illegible>` mark, Sunao takes that as a sign that a date on the page is covered |
| Reading the layout and condition of a page | the page-condition question: the printed labels of covered values, and which edge is outside the photo |
| English and mixed Hindi-English pages | bilingual bills and letters are read as they are; the spoken message is built in English or Hindi from fixed sentences |
| Open weights, 4-bit | one free T4 runs it with 8.1 GB of memory: the Colab notebook and the cost figures use this |

Without Patram's abstention there would be no "I could not read the date": a text-only OCR step gives no sign that a value is missing.

## Results

For every field of every notice the question is what the listener ends up with: the right thing, a spoken warning, or a wrong thing said plainly (a silent error). The answers were written before any model run.

Which pages each version had not seen, by commit:

- Version 1 (commit `278c31c`) was fixed before any test page was read. It was run once on 36 notices we drew, and once on 11 real notices (commit `a5cc12b`).
- Its failures on the first 36 were studied and version 2 was written (commit `af94746`). Before that, 36 new notices were drawn (commit `f6a0c50`); no model read them until version 2 was fixed. Both versions were then scored on the new notices from the same saved answers.
- **The second set of 36 is the only set version 2 had not seen.** The real notices are unseen pages for version 1 only: version 1's report on them was in the repository 18 minutes before version 2 was fixed, and it shows the same kind of error (a date spoken where the page has no deadline) that version 2's date-of-issue question goes after. Version 2's rows for the real notices are shown for completeness, not as a held-out result.

Full weights (float16) on 2 x Tesla T4:

| test set | version | fields right | warned aloud | silent errors |
|---|---|---|---|---|
| first set, 36 notices | 1 | 91% (210/232) | 1% (3/232) | 8% (19/232) |
| second set, 36 new notices | 1 | 88% (204/231) | 3% (8/231) | 8% (19/231) |
| second set, 36 new notices | 2 | 88% (203/231) | 6% (13/231) | 6% (15/231) |
| 11 real notices | 1 | 90% (53/59) | 2% (1/59) | 8% (5/59) |
| 11 real notices (not unseen for version 2) | 2 | 86% (51/59) | 8% (5/59) | 5% (3/59) |

Version 2 on the second set, by field (right / warned / silent error): action 29 / 7 / 0, date 28 / 3 / 5, amount 30 / 2 / 4, time 33 / 1 / 2, place 12 / 0 / 3, sender 36 / 0 / 0, addressee 35 / 0 / 1.

What version 2 changed, and what it did not:

- On the second set, version 2 never gave a wrong instruction without a warning (action: 0 silent errors in 36 notices; version 1 did so twice). The same holds on the 11 real notices, which version 2 had not strictly been kept from.
- The price was more warnings that were not needed: on the second set, five correct instructions were given with "I am not sure what this notice asks of you" in front of them.
- On the 48 notices version 2 was written from, its silent errors fell from 19 to 7. On the new 36 they fell from 19 to 15, and on the real 11 from 5 to 3. Most of the gain seen while writing it did not carry over to new pages.

Against having the page read out from top to bottom (second set, full weights):

| what the listener gets | speech until the instruction is heard (median) | private details spoken | date and amount both heard correctly |
|---|---|---|---|
| Tesseract OCR read out | 36.8 s | 73 of 110 | 25 of 30 |
| Patram 1.5 plain OCR read out | 39.6 s | 106 of 110 | 30 of 30 |
| Sunao, version 2 | 9.6 s | 0 of 110 | 24 of 30 |

The last column is where Sunao is behind: a listener who sits through Patram's whole plain read-out does hear the right date and amount on all 30 notices that have both, while Sunao gives both correctly on 24 and warns or errs on the other 6. Sunao trades some of that for order, privacy and warnings.

What still goes wrong, all of it listed notice by notice in the reports:

- **Covered or cut-off values:** Sunao said "I could not read" for 6 of the 9 hidden on purpose in the second set (version 1 on the first set: 7 of 9). On one page with the bottom cut off it spoke a date printed higher up and an amount the page does not print.
- **Hindi:** three of the eight notices with silent errors in the second set are mainly in Hindi or romanised Hindi (a wrong month, a missed camp place and time).
- **4-bit weights** spoke one private detail of 110: the name of an operation, carried in the description of a hospital slip.
- **Real notices:** a hostel fee date was spoken although the page gives no last date; a sender printed only in Kannada was read as the name of the subdivision; a specimen bill's addressee was read out as a row of x.

Public benchmark: on the first 150 receipts of the [SROIE](https://rrc.cvc.uab.es/?ch=13) test split (company, date, address, total), Patram 1.5 with one prompt of ours scores F1 76.5 when the text must match exactly and 89.0 when the same value in another format counts; with 4-bit weights 75.8 and 88.5.

## Speed and cost

Measured on free Kaggle Tesla T4 GPUs, second test set, version 2 (five questions a page). The price is $0.35 for one T4 for an hour ([Google Cloud GPU pricing](https://cloud.google.com/compute/gpus-pricing), read on 24 December 2026). This is the price of the GPU alone; the virtual machine it is attached to is charged on top.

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
pip install torch torchvision transformers==4.57.6 accelerate einops bitsandbytes huggingface_hub pillow pyarrow
python eval/run_eval.py --run fp16 4bit --split all --plain --sroie 150
```

The official repository is gated, so with `HF_TOKEN` set the weights come from it, and without a token they come from a public copy pinned to one commit (`militresearch/Patram1.5-7B`). Either way every file is checked against the sizes and hashes of the official release (`sunao/official_files.json`) before anything is loaded. Model answers are saved under `results/raw/` exactly as written, and scoring starts from those files.

## Run the app with the model

On a machine with a 16 GB GPU:

```
pip install torch torchvision transformers==4.57.6 accelerate einops bitsandbytes huggingface_hub pillow fastapi uvicorn python-multipart
python app/server.py --mode 4bit
```

Then open http://127.0.0.1:8000. `kaggle/serve_on_kaggle.py` and the Colab notebook do the same on a free GPU.

## What is done and not done

| Claim | Where it ran | Proof |
|---|---|---|
| Patram 1.5, self-hosted, reads the pages | free Kaggle T4 x 2 sessions, 24 December 2026 | `results/raw/patram-*/_run.json` (model revision, GPUs, memory), `results/source.json` (commit of each run) |
| Two versions; version 1 tested on 36 + 11 pages it had not seen, version 2 on 36 | 36 + 36 synthetic notices, 11 real notices | the three reports in `results/`, and the commit order `278c31c`, `f6a0c50`, `a5cc12b`, `af94746` |
| Reading a photo of your own | free Colab T4, 4-bit weights | the notebook; one sample was read live this way on 24 December 2026 |
| Reading a photo of your own on a public page | Hugging Face ZeroGPU, full float16 weights | [the Space](https://huggingface.co/spaces/alanmik/sunao), code in `space/`; on 25 December 2026 it read seven pages in 8.7 to 12.1 seconds of model time each; six were sample notices (four different ones) and came out with the same English and Hindi as the saved answers. The seventh was a PNG with a see-through background, which reached the model as a black page and was misread; such pictures are now put on white first (tested offline, not yet re-read live). Photos are shrunk to 1,600 pixels on the long side there (2,000 in the evaluation) |

Not done:

- No blind or low-vision person has used Sunao yet. The spoken order and wording are our own design and have not been tried by the people they are for.
- The live reading runs on a free shared GPU with a small daily allowance per visitor (see "Try it", step 4). When the allowance is used up the app says so and only the sample notices work. There is no paid, always-on GPU behind it.
- The Hindi message leaves out the kind of notice that the English one gives ("an electricity bill for December 2026"): Patram writes that phrase in English, and we have no Hindi speaker to judge how it sounds inside a Hindi sentence. The page's own failure messages (allowance used up, no answer in time) are spoken in English only.
- Pages in languages other than English and Hindi were not tested, and one real bill whose sender is printed only in Kannada was read wrongly.
- Follow-up questions and "read all of it" work in the app but were not part of the evaluation.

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
| `space/` | the page that runs Patram 1.5 live on a Hugging Face ZeroGPU Space |
| `docs/WRITEUP.md` | the write-up |
| `tests/` | unit tests: `pip install pytest httpx pillow fastapi python-multipart`, then `pytest` |

## Licence

Apache 2.0. Patram 1.5 is released by BharatGen under Apache 2.0.
