# Cover letter JSON schema

Passed to `scripts/render_letter.py`. Renders with the same header/typography as the CV
so the pair reads as a matched set.

```json
{
  "name": "Full Name",
  "contact": {
    "email": "name@example.com",
    "phone": "+972-5X-XXX-XXXX",
    "location": "City, Country",
    "linkedin": "linkedin.com/in/handle"
  },
  "date": "August 17, 2026",
  "greeting": "Dear <Company> Hiring Team,",
  "paragraphs": [
    "Opening: the role, the company, one line on why you're writing.",
    "Relevant experience mapped directly to what the posting asks for.",
    "One distinctive proof point (a real, specific accomplishment).",
    "If a required/preferred qualification is genuinely missing: name it honestly in one sentence, then pivot to a real, related strength. Do not skip this to avoid an awkward admission.",
    "Closing: interest, call to action, thanks."
  ],
  "signoff": "Sincerely,"
}
```

`paragraphs` are plain text (not HTML) — the renderer escapes and wraps them. Keep to
3-5 short paragraphs so the letter fits one page.

## The honesty paragraph

When the job posting lists a required or preferred qualification the candidate doesn't
have, don't write around it. One sentence naming it plainly, followed by a genuine
adjacent strength, reads better than silence and far better than a fabricated claim.
Never invent the bridging strength either — it must be real.
