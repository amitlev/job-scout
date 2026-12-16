# One search run

Read `~/job-scout/profile.md` and the CV in `~/job-scout/cv/`.

## Find
Use web search and fetch; see `sources.md`. Search local roles and, if wanted, fully
remote ones. For remote: "remote-friendly" or hybrid is not remote. Drop only postings
that explicitly exclude the user; label the rest `home_country`, `work_authorization` or
`not_stated` (include `not_stated` only if the profile says so).

## Verify every job (mandatory)
A search snippet proves nothing. Fetch the posting itself (or an exact mirror, such as
the company's applicant-tracking page) and confirm it shows that title as open now. If it
errors, says it is closed, or lands on a generic careers page, drop it. Never guess a URL.

## Filter
`python3 scripts/job_state.py check "<url>" "<company>" "<title>"` and skip `SEEN`.
Apply the profile's exclusions. Quality over quantity; zero matches is a valid result.

## For each match
1. Learn what the company does, its size or stage. Say so if you cannot find out.
2. Tailored CV: write JSON per `cv_schema.md`, then
   `python3 scripts/render_cv.py cv.json ~/job-scout/out/<date>/<Name>_<Company>_CV.pdf`
   Check the PDF is 1-2 pages and keeps the real experience; a near-empty CV is a bug.
3. Cover letter: JSON per `letter_schema.md`, then `scripts/render_letter.py`.
4. Write `job.json`, then
   `python3 scripts/build_email.py job.json <cv.pdf> <letter.pdf>`
5. Send with the email connector: `to` = the profile address, using the printed subject,
   htmlBody and attachments exactly. The attachment `content` is a file reference
   (`sha256:...`). If the send tool does not support file references, never type base64:
   send without attachments and give the file paths in the body.
6. After a successful send: `python3 scripts/job_state.py add "<url>" "<company>" "<title>"`.

## End of run
- Nothing sent and the run worked: email "No new positions" with the sources checked.
- Something failed (sources unreachable, rendering, sending): say exactly what, and email
  that if email works. Do not report "no new positions" for a run that broke.
- With delivery set to folder, write `~/job-scout/out/<date>/summary.html` instead.
- Finish with a short list of what was sent.
