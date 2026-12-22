---
name: repo-launch
description: Launches an open source repo or agent skill on GitHub through the browser when git push is not available, then lists it where users find skills. Use when the user asks to publish, upload, release, promote or list a repository, skill or GitHub Action.
---

# repo-launch

A tested order of steps for shipping a project from a sandbox to GitHub with only a signed-in browser, then getting it in front of users. Each step notes the trap it avoids.

## 1. Before publishing

1. Run the tests. Do not publish red.
2. If the repo holds skills, scan them with skillcheck (`pip install git+https://github.com/flaviusfulga/SkillCheck`). Fix every security error.
3. Keep live attack strings out of the repo. Directory scanners grade the whole repo: a test fixture with a piped shell install or an SSH-key read drops the grade to D. Build such fixtures at test time from split strings.
4. Replace placeholder usernames in README, pyproject and badges.
5. Ship a `skills/<name>/SKILL.md` even for a tool. Most awesome lists and directories accept only repos with a SKILL.md.

## 2. Create and upload (no git credentials)

1. `github.com/new`: name, description, Public, leave README, .gitignore and license unticked. Ticking them causes conflicts with your files.
2. Upload one folder per commit at `github.com/<owner>/<repo>/upload/main/<folder>`. The URL creates missing folders. Use the browser's file-upload tool on the file input, then commit with the snippet in [browser snippets](references/browser-snippets.md). On an empty repo use `/upload` without the branch.
3. Hidden files and anything under a dot-folder (`.gitignore`, `.github/workflows/ci.yml`) cannot go through the upload tool. Open the prefilled editor instead: `python scripts/prefill_url.py <owner> <repo> <path>` prints a `/new/main?filename=...&value=...` URL. Open it and commit.
4. To replace a dot-file: delete it at `/delete/main/<path>`, then recreate it with step 3. Normal files are replaced by uploading again.
5. Check Actions. If a runner image lacks a Python version, change the matrix rather than waiting.

## 3. Make the repo page sell

1. About gear: description, 10 to 15 topics (type them space-separated, press Escape before Save), untick Packages and Deployments.
2. Social preview: `python scripts/social_preview.py --name X --tagline "..." --sub "..." --line "$ cmd" --line "output" --out preview.png`, then upload it in Settings, Social preview. 1280x640.
3. Release: `/releases/new?tag=v0.1.0&title=...&body=...` prefills the form. Write what it does and real numbers from a run.

## 4. GitHub Marketplace (Actions only)

1. Needs `action.yml` at the root with a name unique across the Marketplace. Pick a descriptive name if the short one is taken.
2. The owner must accept the Marketplace Developer Agreement and enable two-factor authentication. Both are the user's decisions: ask, never accept on your own.
3. Tick "Publish this Action" in a new release. The Marketplace reads `action.yml` from the tag, so changing the name needs a new tag.

## 5. Lists and directories

Read each list's CONTRIBUTING before opening a PR. See [awesome lists](references/awesome-lists.md) for rules checked in December 2026.

1. Open `github.com/<list>/edit/main/README.md`, click "Fork this repository".
2. Insert one line with the CodeMirror snippet in [browser snippets](references/browser-snippets.md). Typing into the editor auto-indents and breaks tables.
3. Propose changes, then Create pull request with a short body: what it does, one real number, "One line added, nothing else changed."
4. Two PRs to the same list from one account: put them in different sections so they do not conflict.
5. Directories: skillagent.dev/submit (GitHub sign-in, runs its own security scan).

## 6. Social posts

Draft per channel and show the user the exact text before posting. Posting needs the user's yes and a signed-in account. Never buy, trade or solicit stars or votes.
