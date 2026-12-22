# repo-launch

**An Agent Skill that ships your repo to GitHub from a browser and gets it listed where skill users look.**

Built from two real launches ([SkillCheck](https://github.com/flaviusfulga/SkillCheck) and
[skillset](https://github.com/flaviusfulga/skillset)) done by an AI agent with no git credentials, only a
signed-in browser. Every trap it hit is written down so the next launch skips it.

## What the skill covers

1. **Pre-flight**: tests, a skillcheck scan, no live attack strings in fixtures (directory scanners grade the whole repo), a `SKILL.md` so lists accept it.
2. **Upload without git**: one folder per commit through `/upload/main/<folder>`, dot-files through prefilled `/new/main?filename=&value=` URLs, replacing dot-files by delete + recreate.
3. **Repo page**: topics, a generated 1280x640 social preview, a prefilled release.
4. **GitHub Marketplace** for Actions: unique name, the owner's agreement and 2FA, new tag after a rename.
5. **Awesome lists and directories**: rules of six lists checked December 2026, one-line PRs through the web editor, no conflicting PRs.
6. **Social posts**: drafts the user approves. No bought or traded stars.

## Bundled tools

| File | What it does |
|---|---|
| `scripts/prefill_url.py` | Prints a GitHub URL that opens the editor with a file filled in. For `.gitignore`, `.github/workflows/*` |
| `scripts/social_preview.py` | Renders the social preview: logo, name, tagline, terminal box with your real output |
| `references/browser-snippets.md` | JS for committing uploads and inserting a line into GitHub's CodeMirror editor |
| `references/awesome-lists.md` | Submission rules for six skill lists and skillagent.dev |

## Install

Copy `skills/repo-launch/` into your agent's skills folder, for example `~/.claude/skills/repo-launch`.
Then ask: "publish this repo on GitHub and list it".

The preview script needs Pillow: `pip install pillow`.

## Example

```bash
python skills/repo-launch/scripts/prefill_url.py me myrepo .github/workflows/ci.yml
python skills/repo-launch/scripts/social_preview.py --name myrepo --tagline "One line about it" \
  --line '$ myrepo run' --line '+42 files checked, 0 errors' --url github.com/me/myrepo --out preview.png
```

## License

MIT
