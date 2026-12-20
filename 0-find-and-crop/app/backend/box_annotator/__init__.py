"""A small drawing component for Step 0b (Annotate).

It shows one image and lets the user draw, move, resize and delete boxes. It sends
its boxes to Python after every change (not only when a button is pressed), so the
page can save them as soon as the user moves on.

The image is passed to the component as a data URL, so it does not depend on
Streamlit's media file route. The frontend is plain HTML and JavaScript in
``frontend/index.html``; there is nothing to build.
"""

from __future__ import annotations

import base64
import io
from pathlib import Path

import streamlit.components.v1 as components
from PIL import Image

_component = components.declare_component(
    "editha_box_annotator",
    path=str(Path(__file__).resolve().parent / "frontend"),
)


def image_to_data_url(image: Image.Image, quality: int = 90) -> str:
    """Encode a Pillow image as a JPEG data URL for the component."""
    buffer = io.BytesIO()
    image.convert("RGB").save(buffer, format="JPEG", quality=quality)
    return "data:image/jpeg;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def box_annotator(
    image_data_url: str,
    width: int,
    height: int,
    boxes: list[list[float]],
    token: str,
    key: str,
    line_width: int = 3,
):
    """Show the annotator.

    ``boxes`` are ``[x, y, width, height]`` in display pixels. ``token`` identifies
    the image and its revision: the component only reloads its boxes when the token
    changes, so ordinary reruns never wipe a box the user is halfway through drawing.

    Returns ``None`` until the user changes something, then
    ``{"token": ..., "boxes": [[x, y, w, h], ...]}`` after every change.
    """
    return _component(
        image=image_data_url,
        width=int(width),
        height=int(height),
        boxes=boxes,
        token=token,
        line_width=line_width,
        key=key,
        default=None,
    )
