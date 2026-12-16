# job-scout

A job-search assistant that runs in your own Claude. It reads your CV, asks what you want,
searches twice a day, and emails you each match with a tailored CV and cover letter. It
never invents experience and never applies for you.

## You need
- The Claude desktop app with the Code tab (paid Claude plan)
- Python 3, and Chrome or Edge
- Gmail (optional; without it results are saved to a folder)

## Install: let Claude do it
Open the Claude desktop app, go to the Code tab, start a new session and paste:

```text
Install the job-scout skill from https://github.com/amitlev/job-scout by following the
"Instructions for Claude" section of its README, then set up my job search.
```

Claude will ask which language you want to talk in, and permission to run a few\ncommands. Have your CV ready.

### Instructions for Claude
1. The skill folder is `~/.claude/skills/job-scout/` (Windows:
   `%USERPROFILE%\.claude\skills\job-scout\`). If it already exists and is a git clone of
   this repo, update it with `git pull --ff-only`. If it exists and is something else, stop
   and ask.
2. Otherwise `git clone https://github.com/amitlev/job-scout` into that folder. Without
   git, download `https://github.com/amitlev/job-scout/archive/refs/heads/main.zip`, ask
   the user first, and unzip it to that folder.
3. Read `SKILL.md` from the installed folder and follow it now, starting with
   `references/setup.md`. Do not wait for `/job-scout` to show up; later sessions have it.

## Install by hand
1. `git clone https://github.com/amitlev/job-scout ~/.claude/skills/job-scout`
2. In a new Code session type `/job-scout set up my job search`.

Runs use your plan's usage limits. Your CV and history stay in `~/job-scout/` on your
computer; your CV is read by Claude, and the emails go through your own account.
