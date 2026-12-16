"""Builds the CV HTML document from structured content. Presentation only.

IMPORTANT: this module does not decide what goes on the CV or in what order beyond a
sensible default — it styles whatever content it's given. The DEFAULT_ORDER below
mirrors the israeli-job-market skill's "Israeli CV structure (recommended order)":
Personal details -> Professional summary -> Work experience -> Military service ->
Education -> Technical skills -> Languages. Content, wording, and section-order
overrides are the caller's (the agent's / the skill's) decision, not this renderer's.

Expected `cv` dict (all optional except name) — see ../references/cv_schema.md:
{
  "name", "headline",
  "contact": {"email","phone","location","linkedin","website"},
  "summary": "...",
  "experience": [{"title","company","location","start","end","bullets":[...]}],
  "military":   {"role","unit","rank","start","end","bullets":[...]}   # omit if none
                 # (also accepts a plain string)
  "education":  [{"degree","institution","year","details"}],
  "skills":     ["...", ...],
  "languages":  ["Hebrew (native)", ...],
  "extras":     [{"heading":"Certifications","items":[...]}],
  "section_order": ["summary","experience",...]   # optional override
}
"""

from __future__ import annotations

from _style import ACCENT, ACCENT_BG, MUTED, PAGE_CSS, RULE, e

DEFAULT_ORDER = ["summary", "experience", "military", "education", "skills", "languages", "extras"]

_CSS = (
    PAGE_CSS
    + f"""
.headline {{ font-size: 14px; color: {ACCENT}; margin-top: 2px; }}
.label {{ font-size: 11px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase;
          color: {ACCENT}; border-bottom: 0.5px solid {RULE};
          padding-bottom: 4px; margin: 16px 0 9px; }}
.summary {{ margin: 0 0 4px; }}
.inline {{ margin: 0; color: #3f3f3b; }}
.entry {{ margin-bottom: 11px; }}
.entry-head {{ display: flex; justify-content: space-between; align-items: baseline; gap: 12px; }}
.role {{ font-weight: 700; font-size: 13.5px; }}
.dates {{ font-size: 11.5px; color: #8a8a86; white-space: nowrap; }}
.sub {{ font-size: 11.5px; color: {MUTED}; font-style: italic; margin-top: 1px; }}
ul {{ margin: 5px 0 0; padding-left: 17px; }}
li {{ font-size: 12px; color: #3f3f3b; margin-bottom: 3px; }}
.chips {{ display: flex; flex-wrap: wrap; gap: 6px; }}
.chip {{ font-size: 11.5px; background: {ACCENT_BG}; color: {ACCENT};
         padding: 3px 10px; border-radius: 6px; }}
"""
)


def _section_label(text: str) -> str:
    return f'<div class="label">{e(text)}</div>'


def _summary(cv: dict) -> str:
    if not cv.get("summary"):
        return ""
    return _section_label("Professional summary") + f'<p class="summary">{e(cv["summary"])}</p>'


def _bullets(items) -> str:
    if not items:
        return ""
    return "<ul>" + "".join(f"<li>{e(b)}</li>" for b in items) + "</ul>"


def _entry(head_left: str, head_right: str, sub: str, bullets) -> str:
    right = f'<span class="dates">{e(head_right)}</span>' if head_right else ""
    sub_html = f'<div class="sub">{e(sub)}</div>' if sub else ""
    return (
        '<div class="entry">'
        f'<div class="entry-head"><span class="role">{e(head_left)}</span>{right}</div>'
        f"{sub_html}{_bullets(bullets)}"
        "</div>"
    )


def _experience(cv: dict) -> str:
    jobs = cv.get("experience") or []
    if not jobs:
        return ""
    out = [_section_label("Experience")]
    for j in jobs:
        head = " · ".join(p for p in [j.get("title", ""), j.get("company", "")] if p)
        dates = " – ".join(p for p in [j.get("start", ""), j.get("end", "")] if p)
        out.append(_entry(head, dates, j.get("location", ""), j.get("bullets")))
    return "".join(out)


def _military(cv: dict) -> str:
    m = cv.get("military")
    if not m:
        return ""
    if isinstance(m, str):
        return _section_label("Military service") + f'<p class="summary">{e(m)}</p>'
    head = " · ".join(p for p in [m.get("role", ""), m.get("unit", "")] if p)
    dates = " – ".join(p for p in [m.get("start", ""), m.get("end", "")] if p)
    return _section_label("Military service") + _entry(head, dates, m.get("rank", ""), m.get("bullets"))


def _education(cv: dict) -> str:
    eds = cv.get("education") or []
    if not eds:
        return ""
    out = [_section_label("Education")]
    for ed in eds:
        line = " · ".join(p for p in [ed.get("degree", ""), ed.get("institution", "")] if p)
        year_html = f'<span class="dates">{e(ed["year"])}</span>' if ed.get("year") else ""
        details_html = f'<div class="sub">{e(ed["details"])}</div>' if ed.get("details") else ""
        out.append(
            '<div class="entry">'
            f'<div class="entry-head"><span class="role">{e(line)}</span>{year_html}</div>'
            f"{details_html}"
            "</div>"
        )
    return "".join(out)


def _skills(cv: dict) -> str:
    sk = cv.get("skills") or []
    if not sk:
        return ""
    chips = "".join(f'<span class="chip">{e(s)}</span>' for s in sk)
    return _section_label("Technical skills") + f'<div class="chips">{chips}</div>'


def _languages(cv: dict) -> str:
    langs = cv.get("languages") or []
    if not langs:
        return ""
    return _section_label("Languages") + f'<p class="inline">{" · ".join(e(x) for x in langs)}</p>'


def _extras(cv: dict) -> str:
    out = []
    for extra in cv.get("extras") or []:
        if extra.get("heading"):
            out.append(_section_label(extra["heading"]))
        items = extra.get("items") or []
        if items:
            out.append(f'<p class="inline">{" · ".join(e(i) for i in items)}</p>')
    return "".join(out)


_RENDERERS = {
    "summary": _summary,
    "experience": _experience,
    "military": _military,
    "education": _education,
    "skills": _skills,
    "languages": _languages,
    "extras": _extras,
}


def build_html(cv: dict) -> str:
    name = e(cv.get("name") or "Candidate")
    headline = f'<div class="headline">{e(cv["headline"])}</div>' if cv.get("headline") else ""

    contact = cv.get("contact") or {}
    order = ["location", "phone", "email", "linkedin", "website"]
    parts = [f"<span>{e(contact[k])}</span>" for k in order if contact.get(k)]
    contact_html = f'<div class="contact">{"".join(parts)}</div>' if parts else ""

    section_order = cv.get("section_order") or DEFAULT_ORDER
    body = "".join(_RENDERERS[s](cv) for s in section_order if s in _RENDERERS)

    return (
        "<!doctype html><html><head><meta charset='utf-8'>"
        f"<style>{_CSS}</style></head><body>"
        f'<div class="header"><div class="name">{name}</div>{headline}{contact_html}</div>'
        f"{body}</body></html>"
    )
