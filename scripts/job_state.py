#!/usr/bin/env python3
"""Remember which jobs were already sent, so reposts are not sent again.

    job_state.py check <url> <company> <title>   -> prints NEW or SEEN (reason)
    job_state.py add   <url> <company> <title>
    job_state.py list
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

STATE = Path.home() / "job-scout" / "seen_jobs.json"
TRACKING = {"ref", "refid", "source", "src", "gh_src", "trk", "trackingid", "lever-source", "lever-origin"}
REPOST_DAYS = 120  # same company + title within this window counts as a repost


def norm_url(url: str) -> str:
    s = urlsplit(url.strip())
    query = [(k, v) for k, v in parse_qsl(s.query)
             if k.lower() not in TRACKING and not k.lower().startswith("utm_")]
    host = s.netloc.lower().removeprefix("www.")
    return urlunsplit(("https", host, s.path.rstrip("/"), urlencode(sorted(query)), ""))


def norm_text(text: str) -> str:
    text = re.sub(r"\([^)]*\d[^)]*\)", " ", text.lower())  # "(25156)" style req numbers
    return " ".join(re.findall(r"\w+", text))


def load() -> list[dict]:
    # A damaged file raises on purpose: treating it as empty would resend everything.
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else []


def find(jobs: list[dict], url: str, company: str, title: str) -> str | None:
    cutoff = time.time() - REPOST_DAYS * 86400
    for j in jobs:
        if norm_url(j["url"]) == norm_url(url):
            return "same link"
        if (j["sent_at"] > cutoff and norm_text(j["company"]) == norm_text(company)
                and norm_text(j["title"]) == norm_text(title)):
            return "same company and title (repost)"
    return None


def main() -> None:
    cmd, args = sys.argv[1], sys.argv[2:]
    jobs = load()
    if cmd == "list":
        print(json.dumps(jobs, ensure_ascii=False, indent=2))
    elif cmd == "check" and len(args) == 3:
        reason = find(jobs, *args)
        print(f"SEEN ({reason})" if reason else "NEW")
    elif cmd == "add" and len(args) == 3:
        url, company, title = args
        jobs.append({"url": url, "company": company, "title": title, "sent_at": int(time.time())})
        STATE.parent.mkdir(parents=True, exist_ok=True)
        tmp = STATE.with_suffix(".tmp")
        tmp.write_text(json.dumps(jobs, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(STATE)
        print("saved")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
