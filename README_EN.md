# Write Like Sherryyy v2.0 (`write-like-sherryyy`)

[![Agent Skills Standard](https://img.shields.io/badge/Agent_Skills-agentskills.io-blue.svg)](https://agentskills.io/)
[![Version: 2.0.0](https://img.shields.io/badge/Version-2.0.0-orange.svg)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Language: zh-CN](https://img.shields.io/badge/Target_Prose-zh--CN-red.svg)](#)

> **Structured analytical bone wrapped in plain, honest, restrained humanistic flesh.**
>
> An open-source, full-spectrum Chinese humanities & social science writing [Agent Skill](https://agentskills.io/) crafted from the writing system of **Sherry Young (示禾一)** — spanning humanities papers, close-reading book reports, social science research proposals, public commentary, cross-time letters, personal essays, and personal thought notes.

[中文文档](./README.md)

---

## Why This Exists

Out-of-the-box LLMs tend to fail Chinese humanities and social science writing in predictable ways: melodramatic clichés in essays, bold-riddled paragraphs and stiff pseudo-classical shorthand ("文绉绉") in humanities papers, grant-proposal bloat and fabricated "pseudo-precise" pre-pilot parameters (or accidental lyrical prose drift) in research proposals, and forced academic inflation when organizing candid personal ideas.

**Write Like Sherryyy v2.0** (`write-like-sherryyy`) solves these systematically with a **4-Mode × 5-Track Progressive-Disclosure architecture**:

- **Strict Track Separation**: Keeps literary prose out of research proposals, bans stiff classical telegraphism and staccato slogans in academic papers, and crystallizes fragmented personal thoughts without inflating them into fake papers.
- **Academic Hard Guardrails**: Zero bolding (`**...**`) inside body paragraphs, zero colons (`:` / `：`) in headings, zero fabricated citations or pre-pilot "pseudo-precise" numbers, and strict preservation of user hand-edited paragraphs during co-editing.
- **Plainness Carrying Depth**: Clear logical spine, refusal of fence-sitting compromises ("各有利弊、相辅相成"), and quiet, grounded endings.
- **Track-Aware Linter**: Zero-dependency Python 3 checker (`--track academic|proposal|commentary|essay|thought`) tuned to each genre's actual rhythm and formatting rules.

---

## 4 Working Modes × 5 Genre Tracks

### 4 Working Modes
1. **Draft**: Outline-first co-creation grounded in real texts, lived observations, or testable mechanisms (zero fabricated facts, memories, or citations).
2. **Rewrite / De-AI**: 4-pass surgical editing preserving 100% of original meaning while stripping AI-isms, buzzwords, visual clutter, and register drift.
3. **Co-Edit (New in v2.0)**: Locks user hand-edited paragraphs byte-for-byte untouched, calibrates to the user's voice delta before revising remaining sections, and trims words/pages losslessly (plus Word `.docx` `snapToGrid=0` export checks).
4. **Critique**: Track-adapted 5-dimension audit with targeted `Before → After` rewrite demonstrations.

### 5 Genre Tracks (`references/`)
1. **Track 1 — Humanities Papers & Close-Reading Book Reports** (`genre-academic.md`): Balanced vernacular-with-classical-accents ("文白结合"), conceptual disambiguation, single-axis close reading, and restrained historical/intellectual portraits.
2. **Track 2 — Social Science Empirical Papers & Research Proposals** (`genre-social-science-proposal.md`): Crisp academic vernacular with light lived-experience storytelling strictly bounded to the opening motivation; de-grant-ified, table-over-equation, zero fabricated pre-pilot numbers.
3. **Track 3 — Public Commentary & Cross-Time Epistolary** (`genre-letter-commentary.md`): Sharp deconstruction of social buzzwords and immersive historical/literary letters.
4. **Track 4 — Personal Essays & Cultural Prose** (`genre-essay.md`): Sensory openings, breathable long-short sentence rhythm, honest self-reflection, and quiet endings.
5. **Track 5 — Personal Thoughts & Reading Notes** (`genre-personal-thoughts.md`): Crystallizes raw voice memos, reading sparks, and daily reflections into crisp, authentic pieces without bloat or preaching.

---

## Installation

Compatible with **Antigravity, Claude Code, Codex, Cursor, GitHub Copilot, and OpenCode**.

```bash
# Install into the current project via skills CLI
npx skills add sherryyoung070501/Writing-Skills_v1_Sherry-Young

# Or install globally
npx skills add sherryyoung070501/Writing-Skills_v1_Sherry-Young -g
```

Manual installation: copy `skills/write-like-sherryyy/` into `.agents/skills/` (or `.claude/skills/`).

### Track-Aware Style Linter

Run the zero-dependency Python 3 linter against any Markdown draft:

```bash
python skills/write-like-sherryyy/scripts/style_lint.py path/to/draft.md --track academic
python skills/write-like-sherryyy/scripts/style_lint.py path/to/proposal.md --track proposal
python skills/write-like-sherryyy/scripts/style_lint.py path/to/essay.md --track essay
```

---

## License

MIT License — see [LICENSE](./LICENSE).
