"""Patram 1.5 on our own GPU."""
import os
import time

MODES = ("4bit", "fp16")


class Patram:
    """mode "4bit": language model in 4-bit (NF4), fits one 16 GB GPU with room to spare.
    mode "fp16": full float16 weights, spread over two 16 GB GPUs (or one 24 GB GPU)."""

    def __init__(self, folder, mode: str = "4bit"):
        os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
        import torch
        from transformers import AutoModelForImageTextToText, AutoProcessor, BitsAndBytesConfig

        self.torch, self.mode = torch, mode
        for i in range(torch.cuda.device_count()):
            torch.cuda.reset_peak_memory_stats(i)
        self.processor = AutoProcessor.from_pretrained(folder, trust_remote_code=True)
        start = time.time()
        if mode == "4bit":
            # The vision tower and adapter stay in float16: the model takes the image's number type
            # from the vision tower's first weight, and a 4-bit weight there breaks the image.
            kwargs = dict(
                quantization_config=BitsAndBytesConfig(
                    load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.float16,
                    bnb_4bit_use_double_quant=True, llm_int8_skip_modules=["vision_tower", "adapter", "lm_head"]),
                torch_dtype=torch.float16, device_map={"": 0})
        elif mode == "fp16":
            if torch.cuda.device_count() > 1:
                # the first GPU also holds the image features, so it gets fewer weights
                kwargs = dict(torch_dtype=torch.float16, device_map="auto", max_memory={0: "8GiB", 1: "14GiB"})
            else:
                kwargs = dict(torch_dtype=torch.float16, device_map={"": 0})
        else:
            raise ValueError(f"mode must be one of {MODES}")
        self.model = AutoModelForImageTextToText.from_pretrained(folder, trust_remote_code=True, **kwargs).eval()
        self.load_seconds = round(time.time() - start, 1)

    def ask(self, image, prompt: str, max_new_tokens: int = 320) -> dict:
        torch = self.torch
        text = self.processor.tokenizer.apply_chat_template(
            [{"role": "user", "content": [{"type": "image"}, {"type": "text", "text": prompt}]}],
            tokenize=False, add_generation_prompt=True)
        inputs = self.processor(text=text, images=[image.convert("RGB")], return_tensors="pt").to(self.model.device)
        start = time.time()
        with torch.inference_mode():
            out = self.model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False)
        seconds = time.time() - start
        new = out[:, inputs["input_ids"].shape[1]:]
        answer = self.processor.post_process_image_text_to_text(new)[0].strip()
        return {"text": answer, "seconds": round(seconds, 2), "prompt_tokens": int(inputs["input_ids"].shape[1]),
                "new_tokens": int(new.shape[1])}

    def peak_gb(self) -> list:
        torch = self.torch
        return [round(torch.cuda.max_memory_allocated(i) / 1e9, 2) for i in range(torch.cuda.device_count())]
