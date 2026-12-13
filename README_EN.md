# Write Like Sherryyy (`write-like-sherryyy`)

[![Agent Skills Standard](https://img.shields.io/badge/Agent_Skills-agentskills.io-blue.svg)](https://agentskills.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Language: zh-CN](https://img.shields.io/badge/Target_Prose-zh--CN-red.svg)](#)

> **Structured philosophical clarity wrapped in plain, warm, restrained literary prose.**
>
> An open-source [Agent Skill](https://agentskills.io/) distilling the personal Chinese writing voice of **Sherry Young (示禾一)** — and a forkable blueprint for turning any writer's personal corpus into a portable, progressive-disclosure AI writing skill.

[中文文档 (README.md)](./README.md) · [Fork & Build Your Own Writing Skill (METHODOLOGY.md)](./METHODOLOGY.md)

---

## Why This Exists

Out-of-the-box LLMs tend to write Chinese prose in two caricatures: florid, over-elevated melodrama, or sterile corporate/AI templates ("总而言之", "相辅相成", "底层逻辑").

**Write Like Sherryyy** (`write-like-sherryyy`) encodes an authentic human writing voice distilled from real essays, cultural prose, cross-time epistolary pieces, and humanities/philosophy papers:

- **Plainness Carrying Depth**: Rejects ornate filler; earns resonance through concrete sensory details and light classical cadence.
- **Dialectical Spine**: Dissects concepts before debating, poses crisp diagnostic questions, and refuses lazy fence-sitting compromises.
- **Breathable Rhythm**: Balances layered sentences with sudden short-line pauses and quiet, understated endings.
- **Progressive Disclosure**: Keeps `SKILL.md` lean and dynamically loads only the matching genre reference (`essay`, `academic`, or `letter-commentary`).

---

## Modes & Genre Tracks

### 3 Working Modes
1. **Draft**: Co-create from scratch with an outline-first workflow (strictly prohibits fabricating personal memories or citations).
2. **Rewrite / De-AI**: 4-pass surgical upgrade preserving 100% of original meaning while eliminating AI-isms, buzzwords, and motivational clichés.
3. **Critique**: 5-dimension manuscript diagnosis with targeted `Before → After` rewrite demonstrations.

### 3 Genre Tracks (`references/`)
- **Track A — Essays & Cultural Prose** (`genre-essay.md`): Personal reflections, seasonal memoirs, reading/art essays.
- **Track B — Humanities & Philosophy Papers** (`genre-academic.md`): Conceptual disambiguation, dual-question engines, thought experiments, and the signature "human portrait before synthesis".
- **Track C — Cross-Time Letters & Conceptual Commentary** (`genre-letter-commentary.md`): Historical/literary epistles and sharp deconstructions of modern buzzwords.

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

### Optional Style Linter

Run the zero-dependency Python 3 linter to catch AI clichés, buzzwords, fence-sitting phrases, and flat rhythm in Chinese drafts:

```bash
python skills/write-like-sherryyy/scripts/style_lint.py path/to/draft.md
```

---

## Forking for Your Own Voice

Want to open-source a writing skill for your own voice? Fork this repository and follow the 5-step distillation guide in [METHODOLOGY.md](./METHODOLOGY.md) (corpus curation → voice DNA extraction → genre routing → negative constraints → privacy scrubbing).

---

## License

MIT License — see [LICENSE](./LICENSE). All public excerpts in `references/` have been strictly scrubbed of personal identifying information.
