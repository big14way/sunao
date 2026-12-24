"""Sunao: self-hosting smoke test for Patram 1.5 on a free Kaggle GPU (T4 x2).

Loads the model twice (4-bit on one T4, then float16 across both T4s), asks the same
three questions of two sample pages from the model's own repository, and records load
time, response time, tokens per second and peak GPU memory in results.json.

The weights are pulled from a public copy pinned to one commit. Every file is checked
against the hashes of the official release (bharatgenai/Patram1.5-7B, revision
02bef1fe7f87ee19288aacca852a7314567e3d96) before anything is loaded.
"""
import gc
import hashlib
import json
import subprocess
import sys
import time
import traceback
from pathlib import Path

subprocess.run(
    [sys.executable, "-m", "pip", "install", "-q", "transformers==4.57.6", "accelerate",
     "einops", "bitsandbytes", "huggingface_hub"],
    check=True,
)

import os  # noqa: E402

os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

import torch  # noqa: E402
from huggingface_hub import snapshot_download  # noqa: E402
from PIL import Image  # noqa: E402

REPO = "militresearch/Patram1.5-7B"
REVISION = "f2a0fab6b61f0287dff59ce60b3ece0f7ea6ec3a"
OFFICIAL_REVISION = "02bef1fe7f87ee19288aacca852a7314567e3d96"

# file -> (size, sha256 for large files, git blob sha1 for small ones), from the official release
OFFICIAL = {
    "added_tokens.json": (247, "9e4ed1fe43ca9861dda31fd4ba147afbeb519fd0"),
    "chat_template.jinja": (3168, "e8a407f650746404ecd9fe54fb8fd578e5e37083"),
    "config.json": (2608, "4f76f6a4af1d318319532b47ec60fb7da1457998"),
    "configuration_patram15.py": (8790, "76a8a9f122deba417361de6035b80e48c2a06546"),
    "generation_config.json": (182, "f915c19f09e8fa35bc43c84fb7bd9c8755c43432"),
    "image_processing_patram15.py": (12227, "d6a219311e08642b61508096b08dc1841a83eed9"),
    "merges.txt": (916646, "354558edcdbd64ca7abd407b8be3d5d09d39d781"),
    "model-00001-of-00003.safetensors": (5345889864, "d9845d118eb2975699d9c0327d91e610e9b69f5b41a0849bf309806d334b81cf"),
    "model-00002-of-00003.safetensors": (5362857312, "67f66d932e7ce6ce76216c9645222f28b4a8ab21ffbe9b662254cd0831d07678"),
    "model-00003-of-00003.safetensors": (4812910504, "1b34294b38bc6f7e16f45a5f044162785aff17323857cd64df77b5a88f6055b3"),
    "model.safetensors.index.json": (62180, "b73db266a4d6e894421dc32ee10c3a111d3ac553"),
    "modeling_patram15.py": (46298, "13eea1d56714d8860c829995c68f9e6d2063eae4"),
    "preprocessor_config.json": (567, "312ff2dcc083edbf67121afa2bda33d226bb2fbd"),
    "processing_patram15.py": (10645, "8d3dfd5208f3e3774e4e6d4fc9a553c94530d753"),
    "processor_config.json": (306, "e2666accc7fb36314d8dedc166cb4b3a50a07594"),
    "special_tokens_map.json": (802, "68dc588a68f4b30b460d372665a53ef2a5a20d1d"),
    "tokenizer.json": (7139097, "66a2ca893023286be67ffec59c9c565e16a8479253822efbd1838cf29795885a"),
    "tokenizer_config.json": (6470, "ee7d616e36014b5437b36cc61d06702d168dc229"),
    "video_preprocessor_config.json": (995, "1fcb1f3cd8d7d1f12001038235653d016b8515be"),
    "video_processing_patram15.py": (21205, "d555e7fd918ede3feb8dc926cf2852ad52faf271"),
    "vision_ops_patram15.py": (3650, "0b8285a45f986f8f813eb69154b69d19656d596c"),
    "vocab.json": (1611079, "ad5a7bb9f6c5e35514c546d69c87f542b642d2f1"),
    "examples/assets/electricity-bill.png": (709048, "a117d1e345f295abd2abd32d6c72c2cfad97dcbc2a4536fdd1b67134ea0add46"),
    "examples/assets/uidai-form.png": (1186972, "24285467e9a49058f91ebb5097615a415102e1e6ac61855a417e21e6b59c744d"),
}

RESULTS = {"official_revision": OFFICIAL_REVISION, "source": f"{REPO}@{REVISION}", "runs": []}
OUT = Path("/kaggle/working/results.json")


def save():
    OUT.write_text(json.dumps(RESULTS, indent=2))


def file_hash(path: Path, expected: str) -> str:
    """sha256 when the official hash is 64 hex characters, git blob sha1 when it is 40."""
    size = path.stat().st_size
    h = hashlib.sha256() if len(expected) == 64 else hashlib.sha1(f"blob {size}\0".encode())
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 24), b""):
            h.update(chunk)
    return h.hexdigest()


t0 = time.time()
local = Path(snapshot_download(REPO, revision=REVISION, allow_patterns=list(OFFICIAL)))
RESULTS["download_seconds"] = round(time.time() - t0, 1)

mismatch = []
for name, (size, expected) in OFFICIAL.items():
    p = local / name
    if not p.exists() or p.stat().st_size != size or file_hash(p, expected) != expected:
        mismatch.append(name)
RESULTS["files_checked"] = len(OFFICIAL)
RESULTS["files_not_matching_official"] = mismatch
save()
if mismatch:
    sys.exit(f"Files differ from the official release, nothing loaded: {mismatch}")
print(f"All {len(OFFICIAL)} files match the official release.")

RESULTS["gpus"] = [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())]
RESULTS["torch"] = torch.__version__

from transformers import AutoModelForImageTextToText, AutoProcessor, BitsAndBytesConfig  # noqa: E402

BILL = local / "examples/assets/electricity-bill.png"
FORM = local / "examples/assets/uidai-form.png"
QUESTIONS = [
    ("ocr3-dates", BILL, "How much do I pay, by when, and for how many units? JSON, dates as YYYY-MM-DD."),
    ("spoken-order", BILL,
     "A blind person will hear your answer. In three short sentences say who sent this paper, how much "
     "must be paid, and by which date. Do not say the consumer's name, consumer number or address. "
     "If a part is missing or unreadable, say so. Do not guess."),
    ("abstain", FORM, "What is the applicant's date of birth?"),
]

processor = AutoProcessor.from_pretrained(local, trust_remote_code=True)


@torch.inference_mode()
def ask(model, image_path: Path, prompt: str, max_new_tokens: int = 384):
    image = Image.open(image_path).convert("RGB")
    text = processor.tokenizer.apply_chat_template(
        [{"role": "user", "content": [{"type": "image"}, {"type": "text", "text": prompt}]}],
        tokenize=False, add_generation_prompt=True,
    )
    inputs = processor(text=text, images=[image], return_tensors="pt").to(model.device)
    start = time.time()
    out = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False)
    seconds = time.time() - start
    new = out[:, inputs["input_ids"].shape[1]:]
    answer = processor.post_process_image_text_to_text(new)[0].strip()
    return answer, int(new.shape[1]), int(inputs["input_ids"].shape[1]), seconds


def peak_gb():
    return [round(torch.cuda.max_memory_allocated(i) / 1e9, 2) for i in range(torch.cuda.device_count())]


def run(label: str, load_kwargs: dict):
    entry = {"label": label, "answers": []}
    RESULTS["runs"].append(entry)
    try:
        for i in range(torch.cuda.device_count()):
            torch.cuda.reset_peak_memory_stats(i)
        start = time.time()
        model = AutoModelForImageTextToText.from_pretrained(local, trust_remote_code=True, **load_kwargs).eval()
        entry["load_seconds"] = round(time.time() - start, 1)
        entry["peak_gb_after_load"] = peak_gb()
        for name, image_path, prompt in QUESTIONS:
            answer, new_tokens, prompt_tokens, seconds = ask(model, image_path, prompt)
            entry["answers"].append({
                "question": name, "prompt_tokens": prompt_tokens, "new_tokens": new_tokens,
                "seconds": round(seconds, 2), "tokens_per_second": round(new_tokens / seconds, 2),
                "answer": answer,
            })
            print(f"[{label}] {name}: {seconds:.1f}s, {new_tokens} tokens\n{answer}\n")
            save()
        entry["peak_gb_after_answers"] = peak_gb()
        del model
    except Exception as exc:  # recorded, so one failed setup does not hide the other
        entry["error"] = f"{type(exc).__name__}: {exc}"
        entry["traceback"] = traceback.format_exc()[-3000:]
        print(f"[{label}] FAILED: {entry['error']}")
    gc.collect()
    torch.cuda.empty_cache()
    save()


# The vision tower and adapter stay in float16: the model reads the image dtype from the
# vision tower's first weight, and a 4-bit weight there would turn the image into bytes.
run("4-bit (NF4) language model, float16 vision, one T4", {
    "quantization_config": BitsAndBytesConfig(
        load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16,
        bnb_4bit_use_double_quant=True,
        llm_int8_skip_modules=["vision_tower", "adapter", "lm_head"]),
    "torch_dtype": torch.float16,
    "device_map": {"": 0},
})
# The first GPU also holds the image features and the first layers' working memory,
# so it gets fewer weights than the second.
run("float16 across two T4s", {
    "torch_dtype": torch.float16,
    "device_map": "auto",
    "max_memory": {0: "8GiB", 1: "14GiB"},
})

RESULTS["total_seconds"] = round(time.time() - t0, 1)
save()
print(json.dumps({k: v for k, v in RESULTS.items() if k != "runs"}, indent=2))
