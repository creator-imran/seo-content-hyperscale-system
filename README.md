# SEO Content Hyperscale System

> **A brand-replicable, evidence-disciplined editorial production system for Claude Code.**
> One pipeline — intake → live keyword research → outline → draft → humanization →
> machine-enforced QA → branded publish-ready DOCX. Point it at any brand with one
> config file.

[![CI](https://github.com/creator-imran/seo-content-hyperscale-system/actions/workflows/ci.yml/badge.svg)](https://github.com/creator-imran/seo-content-hyperscale-system/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/system%20tests-56%2F56-2e7d32)](tests/test_system.py)

## What this is

A **Claude Code skill** (`/hyperscale`) plus a brand engine. It produces 2,000+ word,
SEO/AEO-optimized thought-leadership articles the way a senior editorial team would:
research-first, evidence-only, funnel-aware (ToFU/MoFU/BoFU), in a defined brand voice,
delivered as a publish-ready branded Word document — with a **deterministic linter**
standing between the draft and the deliverable.

The architecture separates two layers cleanly:

| Layer | What | Where |
|---|---|---|
| **Engine** (generic, versioned here) | The 9-step workflow, ground rules, anti-AI-writing guide, SEO/AEO handbook, 97-item QA logic, funnel templates | `engine/` + `skills/hyperscale/SKILL.md` |
| **Brand** (per client, never in this repo) | Voice/persona, ICP, service areas + keyword clusters, CTA pages, colors | one `brand-profile.json` → generated into `~/.config/content-hyperscale/brands/<slug>/` |

Same engine, any brand. Deploying for a new client = filling one JSON file.

## Why it's different

1. **Machine-enforced editorial rules.** Em-dashes, banned vocabulary, vague
   qualifiers, citation artifacts, keyword over-optimization — `tools/lint_article.py`
   FAILs the article before it ships. Prompt-only QA leaks; a 30-line regex doesn't.
2. **Evidence discipline.** No fabricated statistics, no invented search volumes —
   unverifiable data is named as pending, never estimated. Every claim carries a named
   source.
3. **Research-first.** Mandatory live keyword research (DataForSEO MCP) and a four-step
   competitive knowledge-base process (E-E-A-T, HCU, Information Gain) before a single
   word of body copy.
4. **Anti-AI-pattern writing.** A dedicated humanization layer removes the documented
   signatures of AI text (em-dashes, "Despite these challenges…", synonym-cycling,
   significance inflation) and applies deliberate human voice patterns.
5. **Replicable by design.** The brand profile schema + generator means the system
   carries zero hardcoded brand identity.

## Install

Requirements: [Claude Code CLI](https://claude.ai/claude-code) · Python 3.10+ ·
`python-docx` (installer handles it) · optional: DataForSEO account for live keyword data.

```powershell
# Windows
git clone https://github.com/creator-imran/seo-content-hyperscale-system.git
powershell -ExecutionPolicy Bypass -File seo-content-hyperscale-system\install.ps1
```

```bash
# macOS / Linux
git clone https://github.com/creator-imran/seo-content-hyperscale-system.git
bash seo-content-hyperscale-system/install.sh
```

## Set up your brand (one-time per brand)

1. Answer [`brand-profile/QUESTIONNAIRE.md`](brand-profile/QUESTIONNAIRE.md) and fill a
   `brand-profile.json` (start from
   [`brand-profile/examples/acme-cloudworks.json`](brand-profile/examples/acme-cloudworks.json) — fictional).
2. Build it:
   ```
   python ~/.claude/skills/hyperscale/generator/build_brand.py --profile my-brand.json
   ```
   This validates the profile and generates the brand's keyword reference, ICP
   framework, and DOCX format spec under `~/.config/content-hyperscale/brands/<slug>/`.
   Multiple brands? Build each, then switch:
   `python ~/.claude/skills/hyperscale/scripts/brand.py switch <slug>`

> **Tip:** an SEO audit output (e.g. from
> [claude-seo-pro](https://github.com/creator-imran/claude-seo-pro)) maps almost 1:1
> onto the profile — business profile → identity/ICP, keyword research → service-area
> clusters, competitor gaps → AEO questions.

## Produce an article

```
claude
/hyperscale write an article on <topic> targeting "<primary keyword>", MoFU, ~2200 words
```

The pipeline runs: intake (9 fields, sensible defaults offered) → classification →
competitive knowledge base → live keyword research → outline (with a 5-point
introduction gate, paused for your approval) → draft → humanization → **lint** →
branded DOCX. You get the `.docx` path, SEO title/meta/slug, the lint verdict, and a
keyword table with literally-counted densities.

Lint any article yourself, any time:
```
python ~/.claude/skills/hyperscale/tools/lint_article.py article.md --keyword "your keyword" --brand <slug>
```

## Repo map

```
skills/hyperscale/SKILL.md   the orchestrator (the 9-step pipeline)
engine/                      12 brand-agnostic editorial governance docs
brand-profile/               schema + questionnaire + fictional example
generator/build_brand.py     brand-profile.json -> deployed brand instance
scripts/brand.py             active-brand manager (show/list/switch)
scripts/make_docx.py         branded publish-ready DOCX renderer
tools/lint_article.py        the deterministic editorial linter
tests/ + .github/workflows/  CI: 56-assertion suite + linter self-test + DOCX smoke
```

## Privacy & data

Brand profiles and generated brand docs live in `~/.config/content-hyperscale/` on the
operator's machine — **never in this repo**. The example brand is fictional. Article
content goes to Anthropic (Claude does the writing) and, when enabled, keyword queries
go to DataForSEO. Nothing else, no telemetry.

## License

MIT — see [LICENSE](LICENSE). The editorial methodology draws on public SEO/AEO
research (Holistic SEO methodology, Google's quality guidance, documented AI-writing
signature research) and original work by the maintainer.
