"""xhtml2pdf can't paint CSS gradients, so we paint them into PNGs ourselves."""
import base64
import io

from PIL import Image, ImageDraw

STOPS = [(242, 173, 124), (234, 81, 107), (139, 74, 168)]  # coral, pink, purple
TRACK = (228, 225, 232)


def _color(t):
    """Color at position t (0..1): pick a pair of stops, then blend them."""
    i = min(int(t * 2), 1)
    f = t * 2 - i
    return tuple(round(a + (b - a) * f) for a, b in zip(STOPS[i], STOPS[i + 1]))


def bar_uri(score=100, width=1400, height=16):
    """Gradient filled up to score%, gray after it, returned as a data: URI."""
    filled = round(width * max(0, min(score, 100)) / 100)
    img = Image.new("RGB", (width, height), TRACK)
    draw = ImageDraw.Draw(img)
    for x in range(filled):
        draw.line([(x, 0), (x, height)], fill=_color(x / max(filled - 1, 1)))
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()