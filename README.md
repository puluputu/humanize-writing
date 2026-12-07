# Humanize Writing

A model-agnostic writing skill and local heuristic linter. It helps an AI assistant audit and improve writing for clarity, specificity, voice, and natural variation.

**It is not an AI detector.** The scanner reports patterns worth reviewing; it cannot establish authorship, reliably distinguish AI from human writing, or guarantee a detector outcome.

## What is included

- `SKILL.md` — full instructions for any AI assistant.
- `prompts/compact-prompt.txt` — short prompt for systems with limited instruction space.
- `prompts/system-prompt.txt` — reusable system/project prompt.
- `AGENTS.md` — repository-level agent instructions.
- `scripts/audit_tells.py` — dependency-free Python heuristic linter with text and JSON output.
- `tests/` — standard-library unit tests.
- `RESEARCH.md` — research notes, evidence limits, and references.

## Use with any AI

The core instructions are plain Markdown/text, so they do not depend on a vendor-specific skill format.

1. Open `SKILL.md`.
2. Add it to your assistant's project instructions, system prompt, custom instructions, or knowledge files.
3. If the assistant supports agent skills, place the whole directory in its skills folder.
4. If there is a strict prompt limit, copy `prompts/compact-prompt.txt`.

Works as a prompt package with ChatGPT, Claude, Gemini, Copilot, and local/open-source models. Exact upload paths and context limits vary by product.

## Run the scanner

Requires Python 3.9+ and no third-party packages.

```bash
python scripts/audit_tells.py draft.md
python scripts/audit_tells.py draft.md --json
cat draft.md | python scripts/audit_tells.py --stdin
python -m unittest discover -s tests -v
```

The scanner ignores fenced code blocks and inline code for prose checks. Markdown list counts are still computed from the original lines.

## GitHub upload

### Option A: GitHub website
1. Create a new repository on GitHub.
2. Choose a repository name, such as `humanize-writing`.
3. Upload the files and folders from this directory.
4. Commit the upload.

### Option B: Git command line

```bash
git init
git add .
git commit -m "Initial release: model-agnostic writing skill"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/humanize-writing.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. The repository is prepared locally; it has not been published to GitHub.

## Design rules

- No vendor API calls or credentials.
- No model-specific syntax in the core skill.
- No external Python dependencies.
- Heuristics are diagnostic prompts for human review, not scores of "humanness".
- Preserve meaning and evidence; never add fake anecdotes, errors, or citations.

## License

MIT. See `LICENSE`.
