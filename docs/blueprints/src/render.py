#!/usr/bin/env python3
"""Render promotional blueprint sheets to PNG and a combined PDF."""

from __future__ import annotations

import subprocess
from pathlib import Path

from pypdf import PdfWriter

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

SHEETS = [
    "01-product-pitch",
    "02-general-arrangement",
    "03-systems",
    "04-tow-release",
    "05-mission",
]


def chrome_pdf(html: Path, pdf: Path) -> None:
    pdf.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            str(CHROME),
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf}",
            html.resolve().as_uri(),
        ],
        check=True,
        capture_output=True,
    )


def main() -> None:
    singles = []
    for name in SHEETS:
        html = SRC / f"{name}.html"
        pdf = OUT / f"{name}.pdf"
        png = OUT / f"{name}.png"
        print(f"print {name}")
        chrome_pdf(html, pdf)
        subprocess.run(
            ["pdftoppm", "-png", "-r", "160", "-singlefile", str(pdf), str(png.with_suffix(""))],
            check=True,
        )
        singles.append(pdf)

    combined = OUT / "tow-glide-promotional-blueprints.pdf"
    writer = PdfWriter()
    for pdf in singles:
        writer.append(str(pdf))
    writer.add_metadata(
        {
            "/Title": "Tow-Glide — Promotional Blueprints",
            "/Author": "Tow-Glide",
            "/Subject": "Promotional blueprint set for the drone-towed foam FPV glider",
        }
    )
    with combined.open("wb") as fh:
        writer.write(fh)
    print(f"wrote {combined}")


if __name__ == "__main__":
    main()
