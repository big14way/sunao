"""Sunao on a Hugging Face ZeroGPU Space: a photo of a notice in, a short message out, read live by
Patram 1.5 with full float16 weights. The pipeline is the repository's own (sunao.notice.read_notice);
this file only loads the model and draws the page.

Run it without a GPU to look at the page: SUNAO_NO_MODEL=1 python space/app.py (reading then fails
with a clear message).
"""
import os
import time
import urllib.request
from pathlib import Path

import gradio as gr
from PIL import Image, ImageOps

from sunao import speech_hi
from sunao.notice import read_notice
from sunao.speech import speak_parts

try:
    import spaces
    on_gpu = spaces.GPU(duration=30)  # a page takes 9 to 11 seconds here
except ImportError:  # not on a Space
    def on_gpu(f):
        return f

REPO = "https://github.com/big14way/sunao"
COMMIT = "f135674d386e3a414cbe08f03836a76ad35677f9"  # the samples come from the same commit as the code
SAMPLES = ["elec-01", "elec-04", "b-dv-01", "b-cour-01"]
USED_UP = ("The free GPU allowance for today is used up, so I cannot read this photo now. "
           "Signing in to a free Hugging Face account on this page allows more. Otherwise please try again tomorrow.")
USED_UP_HI = ("आज के लिए मुफ़्त GPU की सीमा पूरी हो गई है, इसलिए यह फ़ोटो अभी नहीं पढ़ी जा सकती। "
              "कृपया कल फिर कोशिश करें।")
MAX_SIDE = 1600  # phone photos are far larger than the model needs


def load():
    import torch
    from transformers import AutoModelForImageTextToText, AutoProcessor

    from sunao.patram import Patram
    from sunao.weights import fetch

    folder = fetch()  # stops if any file differs from the official Patram 1.5 release
    reader = Patram.__new__(Patram)
    reader.torch, reader.mode = torch, "fp16"
    reader.processor = AutoProcessor.from_pretrained(folder, trust_remote_code=True)
    reader.model = AutoModelForImageTextToText.from_pretrained(
        folder, trust_remote_code=True, torch_dtype=torch.float16).eval()
    reader.model.to("cuda")
    return reader


reader = None if os.environ.get("SUNAO_NO_MODEL") else load()


def on_white(image):
    """A picture with a see-through background, put on white: dropping the transparency alone leaves it black."""
    image = ImageOps.exif_transpose(image)
    if image.mode in ("RGBA", "LA") or "transparency" in image.info:
        image = image.convert("RGBA")
        page = Image.new("RGB", image.size, "white")
        page.paste(image, mask=image.getchannel("A"))
        return page
    return image.convert("RGB")


@on_gpu
def read_on_gpu(image):
    start = time.time()
    reading = read_notice(reader, image)
    return reading, round(time.time() - start, 1)


def read(image):
    if image is None:
        raise gr.Error("Choose a photo of a notice first.")
    if reader is None:
        raise gr.Error("The model is not loaded on this machine.")
    image = on_white(image)
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    try:
        reading, seconds = read_on_gpu(image)
    except Exception as error:
        # the shared GPU refuses a visitor whose free daily allowance is used up: say so as an answer,
        # so the page and any caller of /read hear the reason
        detail = f"{getattr(error, 'title', '')} {getattr(error, 'message', '') or error}".strip()
        if "quota" not in detail.lower():
            raise
        return (USED_UP, "", USED_UP_HI, "The shared GPU refused this request: " + detail.split("\n")[0],
                {"error": "quota", "detail": detail})
    instruction, context = (" ".join(p) for p in speak_parts(reading))
    instruction_hi, context_hi = (" ".join(p) for p in speech_hi.speak_parts(reading))
    answer = {"instruction": instruction, "context": context,
              "hi": {"instruction": instruction_hi, "context": context_hi},
              "fields": reading["fields"], "unsure": reading["unsure"], "cut_off": reading["cut_off"],
              "seconds": seconds, "questions": {k: c["text"] for k, c in reading["calls"].items()}}
    note = f"Patram 1.5 answered {len(reading['calls'])} questions about this page in {seconds} seconds."
    return instruction, context, f"{instruction_hi} {context_hi}", note, answer


def samples():
    folder = Path(__file__).parent / "samples"
    folder.mkdir(exist_ok=True)
    got = []
    for name in SAMPLES:
        path = folder / f"{name}.jpg"
        if not path.exists():
            try:
                urllib.request.urlretrieve(
                    f"https://raw.githubusercontent.com/big14way/sunao/{COMMIT}/data/notices/{name}.jpg", path)
            except Exception:
                continue
        got.append([str(path)])
    return got


SPEAK = """(text, lang) => {
  if (!text || !window.speechSynthesis) return;
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text);
  u.lang = lang;
  speechSynthesis.speak(u);
}"""

with gr.Blocks(title="Sunao") as demo:
    gr.Markdown(
        "# Sunao\n"
        "Sunao reads a printed notice aloud to a blind person, what to do and by when first, hiding account "
        "numbers and saying which part it could not read.\n\n"
        "This page runs **Patram 1.5** live (bharatgenai/Patram1.5-7B, full float16 weights, on a shared "
        "Hugging Face ZeroGPU). Give it a photo of a bill, a bank letter, an admit card or an appointment slip. "
        f"The app made for the listener is at [sunaohq.vercel.app](https://sunaohq.vercel.app); code and "
        f"evaluation are at [{REPO.split('//')[1]}]({REPO}).")
    with gr.Row():
        with gr.Column():
            photo = gr.Image(type="pil", sources=["upload", "webcam", "clipboard"], label="Photo of the notice",
                             height=420)
            go = gr.Button("Read this notice", variant="primary")
            gr.Examples(samples(), inputs=photo, label="Or pick a sample notice (all made up for the evaluation)")
        with gr.Column():
            instruction = gr.Textbox(label="What to do", lines=3, interactive=False)
            context = gr.Textbox(label="Who sent it and who it is for", lines=2, interactive=False)
            with gr.Row():
                hear = gr.Button("Hear it")
                hear_hi = gr.Button("हिंदी में सुनें")
            hindi = gr.Textbox(label="हिंदी", lines=3, interactive=False)
            note = gr.Markdown()
            with gr.Accordion("What Patram 1.5 answered, question by question", open=False):
                answer = gr.JSON(label="Reading")
    english, hindi_lang = gr.State("en-IN"), gr.State("hi-IN")
    go.click(read, photo, [instruction, context, hindi, note, answer], api_name="read").then(
        None, [instruction, english], None, js=SPEAK)
    hear.click(None, [instruction, english], None, js=SPEAK)
    hear_hi.click(None, [hindi, hindi_lang], None, js=SPEAK)
    gr.Markdown(
        "Account numbers, phone numbers and addresses are not read out. A value the model could not see is "
        "said as \"I could not read the date\", never guessed. Photos are not stored. The speed and cost "
        "figures in the repository were measured on Tesla T4 GPUs; this page runs on faster shared hardware.")

if __name__ == "__main__":
    demo.launch()
