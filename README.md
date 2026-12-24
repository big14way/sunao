# Sunao

Sunao reads a printed notice aloud to a blind person, what to do and by when first, hiding account numbers and saying which part it could not read.

Built for the Patram Innovision Hackathon by BharatGen, Track 4 (Built for Bharat). The page is read by Patram 1.5, self-hosted.

**Status, 24 December 2026: work in progress.** The reading pipeline, the test set and the evaluation script are here. The results on the test set have not been run yet and will be added to this page with the commands to reproduce them.

## What it does

A person takes a photo of a notice: an electricity bill, a bank letter, an admit card, a tax demand. Sunao answers in a few spoken sentences, in English or Hindi:

> You have to pay 1,840 rupees by 5 January 2027. This is an electricity bill from Sabarmati Urban Power Ltd. It is addressed to Sunita Devi.

- The instruction comes first: what to do, how much, by when, where.
- Account numbers, phone numbers and the address on the page are not read out.
- If a part is covered, faded or outside the photo, Sunao says "I could not read the date" and does not guess.
- Each date, amount and time is read twice in two different ways. If the two readings differ, Sunao says both and asks the listener to have it checked.

## What is in the repository

| Path | What it is |
|---|---|
| `sunao/` | prompts for Patram 1.5, parsing of its answers, the spoken message (English and Hindi), scoring |
| `app/` | the web app: one large button, spoken result, follow-up questions |
| `data/notices/` | 48 synthetic notices with answers (`labels.json`): 36 for the test, 12 used while writing the prompts |
| `notices/` | the script that drew those notices |
| `eval/run_eval.py` | the evaluation, one script |
| `kaggle/` | scripts that run the evaluation and the app on a free Kaggle GPU session |
| `tests/` | unit tests (`pytest`) |

All notices are synthetic. The senders, people, addresses and numbers on them are invented.

## Licence

Apache 2.0. Patram 1.5 is released by BharatGen under Apache 2.0.
