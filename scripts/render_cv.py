#!/usr/bin/env python3
"""CLI: render a tailored CV from JSON to PDF.

Usage:
    python3 render_cv.py <cv.json> <output.pdf>

See ../references/cv_schema.md for the JSON schema.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from _style import html_to_pdf
from cv_render import build_html


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cv_json", help="Path to a JSON file with the CV content")
    parser.add_argument("output_pdf", help="Path to write the rendered PDF")
    args = parser.parse_args()

    cv = json.loads(Path(args.cv_json).read_text(encoding="utf-8"))
    html_to_pdf(build_html(cv), Path(args.output_pdf))
    print(f"Wrote {args.output_pdf}")


if __name__ == "__main__":
    main()
