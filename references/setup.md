# First-time setup

Ask a few questions at a time, not all at once. Do not search until setup is done.

0. **Language.** Before anything else, ask which language they want to talk in. Ask in
   English, and in the language they wrote in if it is different. Switch to it at once
   and write `Conversation language:` at the top of `profile.md`.
1. **CV.** Ask them to attach it (PDF, Word or text). Copy it to `~/job-scout/cv/`. Read
   it back as a short summary and ask what is wrong, outdated, or should be left off
   (old unrelated jobs often hurt). Ask for a LinkedIn PDF export only if useful.
2. **What to look for.** Target titles, seniority, field, industries to avoid,
   companies to skip, places they already applied (and the outcome).
3. **Where.** Country and city, on-site / hybrid / remote. If remote is wanted: country
   of residence, citizenship or work permits, contractor or employer-of-record OK,
   acceptable working hours, and whether to include postings that do not say where
   candidates may be located (they get flagged).
4. **Pay.** Minimum gross, currency, monthly or yearly.
5. **Writing.** CV and cover letter language (separate from the conversation language;\n   English is the usual default), tone, anything they want every cover letter to mention.
6. **Delivery.** Recommend Gmail: they connect it themselves in the Claude app under
   connector settings. Any other email connector with a send tool that accepts
   attachments also works. No email at all is fine: files and a summary go to
   `~/job-scout/out/`. Ask for the one address to send to.
7. **Schedule.** Default 08:30 and 18:30, at most 5 jobs per run.
8. **Anything still unclear** from the CV or answers: ask now.

Write it all to `~/job-scout/profile.md` under clear headings, show it, get an OK.

## Check the machine
- `python3 --version` works.
- `python3 scripts/render_cv.py` on a two-line test CV produces a PDF (needs Chrome,
  Chromium, Brave or Edge). If not, say what to install.

## Test run
Do one run with `references/run.md`, limited to 1 job. Before the first email, show the
address and what will be attached, and wait for a yes. Have them confirm it arrived with
both PDFs and that the link opens.

## Schedule
Only after the test works and they say yes: create one scheduled task (scheduled-tasks
tool, cron `30 8,18 * * *` or their times) with the prompt:

> Use the job-scout skill to do one scheduled search run. Read ~/job-scout/profile.md.
> Send results only to the address in that file.

Then tell them:
- Runs happen while the Claude app is open and the computer is awake; a missed run
  happens at next launch.
- Press **Run now** once on the task and choose "always allow" for the prompts, or later
  runs will stall waiting for approval.
- Say "stop the job emails" at any time.
- No email at all for a day or two means something broke (often a sign-out); open the
  app and look at the task's last run.
If there is no scheduling tool, say so; they can ask for a run whenever they like.
