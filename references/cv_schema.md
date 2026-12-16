# CV JSON schema

Passed to `scripts/render_cv.py`. All fields optional except `name`. This schema is
presentation-only — the renderer styles whatever it's given, in the order below by
default. Content, wording, and section selection are the caller's decision.

```json
{
  "name": "Full Name",
  "headline": "Positioning line under the name (e.g. target title / specialty)",
  "contact": {
    "email": "name@example.com",
    "phone": "+972-5X-XXX-XXXX",
    "location": "City, Country",
    "linkedin": "linkedin.com/in/handle",
    "website": "optional personal site"
  },
  "summary": "2-4 sentence professional summary tailored to the target role.",
  "experience": [
    {
      "title": "Job title",
      "company": "Company name",
      "location": "optional",
      "start": "2021",
      "end": "Present",
      "bullets": ["Real achievement or responsibility, quantified where possible.", "..."]
    }
  ],
  "military": {
    "role": "Role/title",
    "unit": "Unit name",
    "rank": "optional",
    "start": "2012",
    "end": "2015",
    "bullets": ["..."]
  },
  "education": [
    {"degree": "B.Sc. Computer Science", "institution": "University", "year": "2016", "details": "optional"}
  ],
  "skills": ["Technical skill", "..."],
  "languages": ["Hebrew (native)", "English (fluent)"],
  "extras": [
    {"heading": "Certifications", "items": ["..."]}
  ],
  "section_order": ["summary", "experience", "military", "education", "skills", "languages", "extras"]
}
```

## Default section order

`summary -> experience -> military -> education -> skills -> languages -> extras`

This mirrors the `israeli-job-market` skill's recommended Israeli CV structure. Omit
`military` and/or `education` entirely if the candidate's real CV doesn't include them —
never invent a degree or service record to fill the section. Override the order via
`section_order` for other markets/conventions; the renderer does not enforce it.

## Non-negotiable rule

Only use facts genuinely present in the candidate's source CV or explicitly given by
them. Reordering and rewording are fine; inventing employers, titles, dates, degrees,
military service, or skills is not.
