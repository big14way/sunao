import io
import json
import sys
from pathlib import Path

import pytest

pytest.importorskip("fastapi")
pytest.importorskip("httpx")
from fastapi.testclient import TestClient  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "app"))
import server  # noqa: E402
from sunao import prompts  # noqa: E402


class Stub:
    """Answers like the model would for one water bill."""

    def ask(self, image, prompt, max_new_tokens=0):
        if prompt == prompts.FIELDS:
            text = json.dumps({"sender": "Chandanpur Jal Board", "about": "water bill", "addressee": "Anjali Mehta",
                               "action": "pay", "date": "2027-01-07", "time": None, "place": None, "amount": 400})
        elif prompt == prompts.DAMAGE:
            text = '{"hidden": [], "cut_off": "none"}'
        elif prompt == prompts.KIND:
            text = "BILL"
        elif prompt == prompts.ISSUED:
            text = "18/12/2026"
        elif prompt == prompts.READ_ALL:
            text = "Chandanpur Jal Board. Water and sewerage bill."
        else:
            text = "The notice does not say"
        return {"text": text, "seconds": 0.1, "prompt_tokens": 1, "new_tokens": 1}


def test_read_then_ask():
    client = TestClient(server.make_app(Stub(), "4bit"))
    photo = (ROOT / "data" / "notices" / "water-01.jpg").read_bytes()
    r = client.post("/read", files={"photo": ("p.jpg", io.BytesIO(photo), "image/jpeg")}).json()
    assert r["instruction"] == "You have to pay 400 rupees by 7 January 2027."
    assert r["context"] == "This is a water bill from Chandanpur Jal Board. It is addressed to Anjali Mehta."
    assert r["hi"]["instruction"] == "आपको 7 जनवरी 2027 तक 400 रुपये जमा करने हैं।"
    a = client.post("/ask", data={"page": r["page"], "question": "Is there a late fee?"}).json()
    assert a["answer"] == "The notice does not say."
    assert client.post("/read_all", data={"page": r["page"]}).json()["text"].startswith("Chandanpur Jal Board")
    assert client.post("/read", files={"photo": ("p.txt", io.BytesIO(b"hello"), "text/plain")}).status_code == 400
    assert client.get("/").status_code == 200 and len(client.get("/samples").json()) == 84
