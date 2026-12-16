#!/usr/bin/env python3
"""Build a job email so it looks the same every time.

    build_email.py <job.json> <cv.pdf> <letter.pdf>

job.json keys (plain text): title, company, location, about_company, salary, why_fits,
gaps, url, contact, arrangement, fully_remote (bool), remote_eligibility
("home_country" | "work_authorization" | "not_stated" when fully remote).

Prints JSON: subject, htmlBody, attachments (file references for the send tool).
"""
from __future__ import annotations

import hashlib
import html
import json
import sys
from pathlib import Path

ELIGIBILITY = {
    "home_country": ("#1a7f37", "Eligibility: the posting explicitly allows candidates where you live."),
    "work_authorization": ("#1a7f37", "Eligibility: open to your work authorization without "
                                      "requiring residence there (your country is not named)."),
    "not_stated": ("#b45309", "Eligibility NOT STATED: the posting does not say where candidates "
                              "may be located. Check before applying."),
}
ROWS = [("location", "Location"), ("arrangement", "Arrangement"), ("about_company", "About the company"),
        ("salary", "Salary context"), ("why_fits", "Why it fits"), ("gaps", "Gaps to know about"),
        ("contact", "Contact")]


def main() -> None:
    job = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    e = lambda k: html.escape(str(job.get(k) or ""))
    if not str(job.get("url", "")).startswith(("https://", "http://")):
        sys.exit("url must be a full http(s) link")

    parts = []
    if job.get("fully_remote"):
        key = job.get("remote_eligibility")
        if key not in ELIGIBILITY:
            sys.exit(f"remote_eligibility must be one of: {', '.join(ELIGIBILITY)}")
        color, text = ELIGIBILITY[key]
        parts.append('<p style="font-size:28px;font-weight:bold;color:#d00000">Fully remote</p>')
        parts.append(f'<p style="font-size:16px;font-weight:bold;color:{color}">{text}</p>')
    parts.append(f"<h2>{e('title')} at {e('company')}</h2>")
    parts += [f"<p><b>{label}:</b> {e(key)}</p>" for key, label in ROWS if job.get(key)]
    parts.append(f'<p><a href="{e("url")}">Open the posting</a><br>{e("url")}</p>')

    attachments = []
    for name in sys.argv[2:]:
        path = Path(name).resolve()
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        attachments.append({"filename": path.name, "mimeType": "application/pdf",
                            "content": f"sha256:{digest}:{path.as_posix()}"})

    print(json.dumps({"subject": f"Job match: {job['title']} @ {job['company']}",
                      "htmlBody": "\n".join(parts), "attachments": attachments},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
