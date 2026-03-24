from __future__ import annotations

import io
from typing import Iterable

from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def render_simple_pdf(lines: Iterable[str]) -> bytes:
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter

    y = height - 50
    for line in lines:
        if y < 50:
            c.showPage()
            y = height - 50
        c.drawString(50, y, line[:180])
        y -= 14

    c.save()
    return buffer.getvalue()

