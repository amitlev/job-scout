"""Shared design tokens and HTML->PDF rendering for job-scout.

Single source of truth for the visual identity so a tailored CV and its cover letter
always match. Teal accent, "comfortable" density, single-column (ATS-safe).

Rendering uses headless Chrome/Chromium (`--print-to-pdf`) — no third-party Python
dependencies, just the stdlib plus a Chrome-family browser on the machine.
"""

from __future__ import annotations

import html
import shutil
import subprocess
import tempfile
from pathlib import Path

ACCENT = "#0f6e56"       # teal
ACCENT_BG = "#e1f5ee"    # teal chip fill
INK = "#1a1a1a"
MUTED = "#6b6b66"
RULE = "#e3e3df"

_CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def find_chrome() -> str:
    for c in _CHROME_CANDIDATES:
        if Path(c).is_file():
            return c
    for name in ("google-chrome", "chromium", "chromium-browser", "brave-browser"):
        found = shutil.which(name)
        if found:
            return found
    raise RuntimeError(
        "No Chrome/Chromium browser found to render PDFs. Install Google Chrome, "
        "or add its path to _CHROME_CANDIDATES in scripts/_style.py."
    )


def e(v) -> str:
    """HTML-escape a value; safe on None."""
    return html.escape(str(v)) if v is not None else ""


def html_to_pdf(html_str: str, pdf_path: Path) -> None:
    chrome = find_chrome()
    pdf_path = Path(pdf_path)
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        html_file = Path(td) / "doc.html"
        html_file.write_text(html_str, encoding="utf-8")
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            "--run-all-compositor-stages-before-draw",
            "--virtual-time-budget=4000",
            f"--print-to-pdf={pdf_path}",
            html_file.as_uri(),
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
        if proc.returncode != 0 or not pdf_path.exists():
            raise RuntimeError(f"Chrome PDF render failed: {proc.stderr.strip()[:500]}")


PAGE_CSS = f"""
@page {{ size: A4; margin: 14mm 16mm; }}
* {{ box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: -apple-system, 'Helvetica Neue', Helvetica, Arial, sans-serif;
        color: {INK}; margin: 0; font-size: 12.5px; line-height: 1.55; }}
.header {{ border-bottom: 2px solid {ACCENT}; padding-bottom: 12px; margin-bottom: 16px; }}
.name {{ font-size: 22px; font-weight: 700; letter-spacing: -0.01em; }}
.contact {{ font-size: 11.5px; color: {MUTED}; margin-top: 8px; }}
.contact span {{ margin-right: 14px; white-space: nowrap; }}
"""
