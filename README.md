# job-scout

A job-search assistant that runs in your own Claude. It reads your CV, asks what you want,
searches twice a day, and emails you each match with a tailored CV and cover letter. It
never invents experience and never applies for you.

## You need
- The Claude desktop app with the Code tab (paid Claude plan)
- Python 3, and Chrome or Edge
- Gmail (optional; without it results are saved to a folder)

## Install
1. `git clone https://github.com/amitlev/job-scout ~/.claude/skills/job-scout`
   (you need access to the repo), or unzip it so that the folder is at `~/.claude/skills/job-scout/`
   (Windows: `%USERPROFILE%\.claude\skills\job-scout\`).
2. Open the Claude app, Code tab, start a new session, and type:
   `/job-scout set up my job search`
3. Attach your CV when asked and answer the questions.

Runs use your plan's usage limits. Your CV and history stay in `~/job-scout/` on your
computer; your CV is read by Claude, and the emails go through your own account.
