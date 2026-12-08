# AI Job Interview Simulator

Practice for the oral exam: an AI interviewer asks questions about AI concepts for an
entry-level business role, waits for each answer, and ends with feedback on strengths,
knowledge gaps, incorrect answers and what to review.

The repository holds two versions:

| Version | Where | How it works |
|---|---|---|
| **Website** | `docs/index.html` | Static page that calls the Google Gemini API. Two questions (basic, then harder), one at a time, then feedback. |
| **Project** | `AGENTS.md` + `.agents/skills/interview-simulator/SKILL.md` | Runs in a coding agent on your computer (Codex, Claude Code, GitHub Copilot, etc.). About five minutes: 6 questions from basic to difficult, grounded in the transcripts in `knowledge/`, then feedback. |

```
AGENTS.md                                   project instructions: "start interview" launches the skill
CLAUDE.md                                   points Claude Code to AGENTS.md
.agents/skills/interview-simulator/SKILL.md the interview procedure (questions, rules, feedback, saving)
knowledge/INDEX.md                          the 26 sources, file names and difficulty levels
knowledge/transcripts/                      the transcripts (knowledge base)
interview-transcripts/                      completed interviews are saved here
docs/index.html                             the website
```

## Website version

1. Get a free Gemini API key at <https://aistudio.google.com/apikey>.
2. Open the site, paste the key, click **Start interview**.
3. Answer question 1, then question 2. The feedback appears after the second answer.
4. Click **Download transcript** to save the interview as a Markdown file.

The key is typed into the page and sent only from your browser to Google. It is never stored in
the repository. ("Remember the key" keeps it in your browser's local storage on that device only.)

**Publishing on GitHub Pages:** push this repository to GitHub → *Settings → Pages* →
*Build and deployment: Deploy from a branch* → branch `main`, folder `/docs` → *Save*.
After a minute the site is live at `https://<your-username>.github.io/<repository-name>/`.

## Project version

1. Save the transcripts in `knowledge/transcripts/` with the file names listed in
   `knowledge/INDEX.md`.
2. Open this folder in your coding agent (for example run `codex` or `claude` in the folder,
   or open it in VS Code with Copilot agent mode).
3. In a new chat, type **start interview**. The agent reads `AGENTS.md`, loads the skill and asks
   the first question.
4. Answer each question. After question 6 you get the feedback, and the transcript is saved to
   `interview-transcripts/`.

Commands during the interview: **skip** (don't know), **stop** (end early and get feedback).
