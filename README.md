# Claude skill examples — measured, fictional demos by Nercari

![README banner for claude-skill-examples with repo name, short benefit line, and skill file-tree motif.](docs/assets/banner-claude-skill-examples.png)

[![checks](https://github.com/Nercari/claude-skill-examples/actions/workflows/checks.yml/badge.svg)](https://github.com/Nercari/claude-skill-examples/actions/workflows/checks.yml)
[![Live demo](https://img.shields.io/badge/live%20demo-nercari.github.io-blue)](https://nercari.github.io/claude-skill-examples/)

**One repeat task, in your house format.** With a custom Claude skill (a `SKILL.md` folder), 5 of 5 outputs used the exact house format. Without it, 0 of 5 did, and that plain prompt did not mention the format. The content checks passed 5 of 5 both ways (`measurements/score.py`).

**Fiverr gigs coming soon** · **[See live demo](https://nercari.github.io/claude-skill-examples/)**

## What you get

- The skill folder: `SKILL.md` plus any helper files (see `SKILL.md`, `skills/meeting-notes/`)
- A deterministic checker for your rules (`measurements/score.py`)
- 5 test inputs with and without the skill, with format and content scored separately (`measurements/with/`, `measurements/without/`, `measurements/results.json`)
- Package checks that run in CI (`check.py` → 5/5)
- Install steps

Packages: ONE SKILL / TESTED SKILL / SKILL PACK (Fiverr gig coming soon).

![Result image: Velocrank Cycle Works fictional shop-reply skill. House format: 0 of 5 without the skill, 5 of 5 with it. Content checks: 5 of 5 both ways. The prompt without the skill did not mention the format. Source: measurements/score.py.](docs/assets/result-claude-skill-examples.png)

## What changed when the skill was on?

Outputs that pass, out of the same 5 inputs per skill:

| Skill | Rules | **Without** skill | **With** skill |
|---|---|---|---|
| `shop-reply` (Velocrank Cycle Works bike shop replies) | House format | 0/5 | **5/5** |
| | Content | 5/5 | 5/5 |
| `skills/meeting-notes` (Quillmere Plumbing meeting summaries) | House format | 0/5 | **5/5** |
| | Content | 5/5 | 5/5 |

**What the skill changes:** the output follows the house format, and the format lives in one file instead of being typed into each request. It did not improve the content score, which was already 5/5.

**The prompt without the skill did not mention the format.** It was "Write the customer reply for this message. Output only the reply." for shop-reply, and "Summarize these meeting notes." for meeting-notes (`measurements/run.sh`, `skills/meeting-notes/run.sh`). The shop's name and the sign-off were not in the input either, so the 0/5 shows what Claude does when nobody states the format. It does not show that Claude cannot follow the format. A prompt that spells it out was not tested.

**What the rules are:**
- shop-reply format: exact sign-off, Subject line only for email. Without the skill, all 5 missed the sign-off and the 3 emails had no Subject line.
- shop-reply content: 150 words or fewer, at most one "!", no emoji, no corporate phrases, **no $ amount that isn't in the owner's notes**.
- meeting-notes format: the four fixed sections in order, nothing before them, action items written as `[Owner] task (due: DATE)`.
- meeting-notes content: 200 words or fewer, no calendar date and no $ amount that isn't in the notes.

**How to reproduce:** `python3 measurements/score.py` scores the saved shop-reply outputs. `python3 skills/meeting-notes/check.py skills/meeting-notes/measurements/with` (or `without`) scores the meeting summaries. `measurements/run.sh` and `skills/meeting-notes/run.sh` run Claude again.

Static package checks: `python3 check.py` → **5/5**.

## How it works

1. You send the repeat task, a few real examples and your rules.
2. The rules go into `SKILL.md`; each rule also gets a check in the scorer (`measurements/score.py`).
3. The same inputs run without and with the skill (`measurements/run.sh`), and the scores go in the delivery.
4. You copy the skill folder into your Claude skills directory and can re-run the checker on your own inputs.

## Live demo

[nercari.github.io/claude-skill-examples](https://nercari.github.io/claude-skill-examples/) — landing page for the Velocrank Cycle Works skill demo, with schema, sitemap, robots (AI crawlers allowed) and `llms.txt` (`docs/pages/`).

## What this is and isn't

- **Sample data, labelled.** Velocrank Cycle Works and Quillmere Plumbing are fictional and not client work (`SAMPLE-NOTES.md`). The `examples/*/output.md` files are **hand-written fixtures used by the checker**, not a live model run. The with/without scores come from the dated 2026-10-14 runs in `measurements/`. The format and content split was added later by scoring those saved outputs again. Claude was not run again.
- **Limits.** Each input ran once per side. The skill's text was placed in the prompt for these runs (`measurements/run.sh`), so they do not test whether Claude picks up an installed skill by itself. The numbers show the skill met its rules on these 5 fixtures.
- **What the scorer cannot see.** It checks fixed patterns, not meaning. Read by hand, some outputs on both sides add small things that are not in the notes: two plain summaries add "(November)" and "(about 7%)", and one skill summary adds an open question of its own. The outputs are in the repo, so you can judge them yourself.
- **Your case.** Your inputs and rules will differ, so your pass rate may too.
- **No guarantee.** No business result, ranking or AI citation is promised.
- **Secrets.** No API keys or customer data are in this repo. For your skill, send sample data with private details removed; nothing you send is published.

## FAQ

### Can the skill invent prices?
The shop-reply checker fails any dollar amount that is not in the owner's notes. No invented price appeared in the saved runs, with or without the skill (`measurements/results.json`).

### How do I install a skill?
Copy the skill folder into your Claude skills directory (see `SKILL.md`). Then run the checker on your own fixtures.

## Docs

- `SKILL.md` and `skills/` — the skills as delivered
- `examples/` — sample inputs and outputs
- `measurements/` — the 5 fixtures, with/without runs, and the scorer
- `check.py` — CI package checks
- `docs/pages/` — the GitHub Pages site
- `llms.txt` — machine-readable summary for AI crawlers

Other showcases: [Claude Code setup](https://github.com/Nercari/claude-code-setup-example) · [SEO/GEO/AEO audit](https://github.com/Nercari/seo-geo-aeo-audit-demo) · [Nercari profile](https://github.com/Nercari/Nercari)

Delivery-only through Fiverr. No video calls, voice or face content.
