"""Builds the cover letter HTML document — same visual identity as the CV renderer.

Expected `letter` dict — see ../references/letter_schema.md:
{
  "name", "contact": {"email","phone","location","linkedin","website"},
  "date": "August 17, 2026",
  "greeting": "Dear <Company> Hiring Team,",
  "paragraphs": ["...", "...", ...],   # plain text; escaped and wrapped as <p> for you
  "signoff": "Sincerely,"              # optional, defaults to "Sincerely,"
}

Paragraphs are plain text (not HTML) — write them as normal prose; this module
escapes and wraps them. Keep to 3-5 short paragraphs, one page.
"""

from __future__ import annotations

from _style import MUTED, PAGE_CSS, e

_CSS = (
    PAGE_CSS
    + f"""
.date {{ font-size: 12px; color: {MUTED}; margin-bottom: 16px; }}
.greeting {{ margin-bottom: 12px; }}
p {{ margin: 0 0 12px; }}
.signoff {{ margin-top: 18px; }}
"""
)


def build_html(letter: dict) -> str:
    name = e(letter.get("name") or "Candidate")

    contact = letter.get("contact") or {}
    order = ["location", "phone", "email", "linkedin", "website"]
    parts = [f"<span>{e(contact[k])}</span>" for k in order if contact.get(k)]
    contact_html = f'<div class="contact">{"".join(parts)}</div>' if parts else ""

    date_html = f'<div class="date">{e(letter["date"])}</div>' if letter.get("date") else ""
    greeting_html = (
        f'<div class="greeting">{e(letter["greeting"])}</div>' if letter.get("greeting") else ""
    )
    paragraphs = letter.get("paragraphs") or []
    body = "".join(f"<p>{e(p)}</p>" for p in paragraphs)
    signoff = e(letter.get("signoff") or "Sincerely,")

    return (
        "<!doctype html><html><head><meta charset='utf-8'>"
        f"<style>{_CSS}</style></head><body>"
        f'<div class="header"><div class="name">{name}</div>{contact_html}</div>'
        f"{date_html}{greeting_html}{body}"
        f'<div class="signoff">{signoff}<br>{name}</div>'
        "</body></html>"
    )
