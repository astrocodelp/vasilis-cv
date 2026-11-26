# vasilis-cv

Personal landing page for Vasilis Drosatos. Plain HTML, CSS and vanilla JS, no build step. Deploys as a static site on Vercel.

## Install the skill

```sh
mkdir -p ~/.claude/skills/vasilis-cv && curl -sL https://vasilis-cv.vercel.app/SKILL.md -o ~/.claude/skills/vasilis-cv/SKILL.md
```

Then ask for `/vasilis-cv`.

## Preview locally

```sh
python3 -m http.server
```

## Files

- `SKILL.md` is the source of truth. The copy inlined in `index.html` must match it exactly; so must `skills/vasilis-cv/SKILL.md` and `.well-known/agent-skills/vasilis-cv/SKILL.md`.
- `index.html` (SKILL.md viewer), `portfolio.html`, `styles.css`, `skill.css`, `script.js`, `404.html`
- `me.jpg`, `og.jpg`, `favicon.svg`
- `llms.txt`, `robots.txt`, `sitemap.xml`
- `.well-known/agent-skills/index.json`
- `vercel.json`

## Editing the CV

1. Edit `SKILL.md`.
2. Run `python3 scripts/build.py` to regenerate `index.html`, then copy `SKILL.md` to `skills/vasilis-cv/` and `.well-known/agent-skills/vasilis-cv/`.
3. Run `python3 scripts/verify.py` (all checks must print True).
