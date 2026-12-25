"""A see-through picture reaches the model on white, not on black."""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.server import on_white  # noqa: E402


def test_transparent_png_is_put_on_white():
    picture = Image.new("RGBA", (40, 30), (0, 0, 0, 0))
    picture.putpixel((5, 5), (0, 0, 0, 255))
    page = on_white(picture)
    assert page.mode == "RGB"
    assert page.getpixel((0, 0)) == (255, 255, 255)
    assert page.getpixel((5, 5)) == (0, 0, 0)


def test_plain_photo_is_unchanged():
    photo = Image.new("RGB", (40, 30), (10, 20, 30))
    assert on_white(photo).getpixel((3, 3)) == (10, 20, 30)
