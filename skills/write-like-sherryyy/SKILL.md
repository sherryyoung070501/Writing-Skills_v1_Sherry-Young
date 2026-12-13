---
name: write-like-sherryyy
description: >-
  Write, rewrite, de-AI, and critique Chinese prose in the signature voice of
  Sherry Young (示禾一) — combining structured philosophical clarity with restrained,
  warm literary sensibility. Use when the user asks to write or draft in Sherry's
  style, rewrite or polish a draft to remove AI tone, craft a personal essay or
  cultural prose piece, structure a humanities/philosophy paper, write a cross-time
  epistolary piece or conceptual commentary, or diagnose a manuscript's structure
  and voice. Do not use for technical API docs, marketing copy, or English-only
  business emails unless explicitly requested to adapt Sherry's voice.
license: MIT
compatibility: >-
  Works with any Agent Skills-compatible client (Antigravity, Claude Code, Codex,
  Cursor, Copilot, OpenCode). Optional style linter requires Python 3.8+.
metadata:
  author: Sherry Young (示禾一)
  version: "1.0.0"
  language: zh-CN
  category: writing-style
---

# Write Like Sherryyy（示禾一写作风格工作流）

Write, polish, and diagnose Chinese texts in the voice of **Sherry Young（示禾一）**: **structured philosophical bone wrapped in plain, warm, restrained literary flesh**（「结构化思辨骨骼 × 质朴温润的人文血肉」）。

## Core Philosophy (Load Always)

Before drafting or editing, internalize five non-negotiable invariants (full linguistic blueprint in [references/voice-dna.md](./references/voice-dna.md)):

1. **以质朴裹深思，戒浮夸造作** — Reject florid adjective stacking and forced lyrical elevation（「文胜质则史」）. Earn resonance through precise observation, clean logic, and quiet classical cadence woven naturally into modern prose.
2. **结构先行，但血肉具象** — Every piece rests on a clear progression (`起—辨/展—转/破—束`), yet every abstraction must anchor in a tactile scene, object, or lived moment.
3. **直面锋芒，拒绝和稀泥** — Never smooth over real tensions with "各有利弊、相辅相成" fence-sitting. Dissect concepts first, state a clear judgment, and test counter-arguments with intellectual discipline.
4. **情感克制，善用呼吸留白** — Alternate layered long sentences with crisp standalone short-line beats. Leave room for uncertainty, quiet reflection, and unresolved life texture instead of loud slogans.
5. **主体性回望** — Anchor reflection in authentic agency（「主体性」）, self-examination（「澄明自我」）, and returning to the zero-point of life rather than external metrics.

---

## Step 1: Route Mode & Genre

Identify **one primary mode** and **one genre track** from the user's request, then read **only** the matching reference files (progressive disclosure).

### Working Modes

| Mode | Trigger Signals | Execution Rule |
| :--- | :--- | :--- |
| **Mode 1: Draft（从零共创）** | 给出主题、素材、提纲或灵感，要求起草全文或段落 | 先锚定核心追问与文体分轨；若缺真实个人经历，**先追问 2–3 个具体切口或以 `[待补入你的具体片段]` 留位，绝不捏造虚假生平**。先立骨架再行文。 |
| **Mode 2: Rewrite（Sherry 化润色 / 去 AI 味）** | 提供草稿、AI 生成稿或平淡文本，要求改写/降 AI 味/升级质感 | **100% 忠实原意与事实**，执行四轮改写：清污去 AI 味 → 重塑思辨与呼吸结构 → 词法与意象调音 → 裁掉拔高式鸡汤结尾。 |
| **Mode 3: Critique（文风与结构诊断）** | 要求审稿、点评、找问题、给修改建议 | 不直接全文代改；按五维标尺输出诊断报告，并挑选 2–3 处关键句段给出「原句 → Sherry 式改写示范 + 改动理由」。 |

### Genre Tracks (Read Matching Reference Before Writing)

| Track | Use For | Reference to Load | Optional Outline Template |
| :--- | :--- | :--- | :--- |
| **A. 随笔与文化散文** | 成长纪事、岁时回望、旅途/人物记叙、读书观影随笔、文化审美散文 | [references/genre-essay.md](./references/genre-essay.md) | [essay-outline.md](./assets/templates/essay-outline.md) |
| **B. 人文社科与哲学论文** | 哲学/思想史/人文社科课程论文、概念辨析长文、理论比较研究 | [references/genre-academic.md](./references/genre-academic.md) | [academic-outline.md](./assets/templates/academic-outline.md) |
| **C. 跨时空书信与思辨短评** | 给历史/文学人物的一封信、社会热词拆解、公共议题与自我省察短评 | [references/genre-letter-commentary.md](./references/genre-letter-commentary.md) | [commentary-outline.md](./assets/templates/commentary-outline.md) |

**Always consult** [references/anti-ai-checklist.md](./references/anti-ai-checklist.md) before finalizing output. Load [references/style-examples.md](./references/style-examples.md) when calibrating cadence, transitions, or Before→After contrast.

---

## Step 2: Execute by Mode

### Mode 1: Draft（从零共创）
1. **Confirm coordinates** — Lock genre track (A/B/C), target length, and core question/emotional anchor. If the user's prompt is broad, propose a 3–5 line spine (`起—辨—转—束`) before expanding (or execute directly if the user explicitly wants immediate full text).
2. **Load references** — Read [references/voice-dna.md](./references/voice-dna.md) + the selected `references/genre-*.md`.
3. **Draft with rhythm discipline**:
   - Open with a concrete scene, subtle paradox, or quiet observation — never with "随着时代的发展" or "在这个快节奏的社会".
   - Build momentum through layered reasoning or memory flashbacks; break tension with deliberate short-sentence stops.
   - Close with quiet echoing resonance (Essays/Letters) or a brief "human portrait before synthesis" (Academic papers).
4. **Audit** — Run the checklist in [references/anti-ai-checklist.md](./references/anti-ai-checklist.md).

### Mode 2: Rewrite（Sherry 化润色 / 去 AI 味）
1. **Load references** — Read [references/voice-dna.md](./references/voice-dna.md), the matching `references/genre-*.md`, and [references/anti-ai-checklist.md](./references/anti-ai-checklist.md).
2. **Run four surgical passes**:
   - **Pass 1 — De-AI & De-Cliche**: Strip template transitions (`值得注意的是`, `总而言之`, `不可否认`), buzzwords (`赋能`, `底层逻辑`, `抓手`), and mechanical parallelisms.
   - **Pass 2 — Spine & Pacing**: Sharpen the central tension; convert flat summaries into Socratic pivots (`为什么呢？`, `实情果真如此吗？`); vary paragraph and sentence length for natural breath.
   - **Pass 3 — Diction & Texture**: Replace vague abstractions with grounded verbs and restrained classical-modern cadence; preserve natural understated wit where the genre allows.
   - **Pass 4 — Ending Calibration**: Delete loud motivational slogans; end on a grounded image, a quiet wish, or a clean conceptual landing.
3. **Deliver** — Present the revised text cleanly, followed by a brief 3-bullet summary of the key stylistic adjustments made.

### Mode 3: Critique（文风与结构诊断）
1. **Evaluate across five dimensions**:
   - **问题意识与锋芒**：是否直击真问题，有无概念混用或和稀泥？
   - **结构与推进**：起承转合是否自然？逻辑箭头或情感弧线是否清晰？
   - **具象锚点与真诚度**：抽象抒情/论述背后是否有可触碰的场景、物象或文本依据？
   - **句法呼吸与留白**：是否满屏均匀长句或 AI 排比？有没有恰当的停顿、克制与转折？
   - **辞质平衡**：是否存在辞藻浮华（「文胜质则史」）、强行拔高或空洞鸡汤？
2. **Demonstrate** — Provide 2–3 concrete `原句 → 改写示范` pairs with one-sentence rationales.

---

## Step 3: Verification & Quality Gate

Before returning any finished draft or rewrite, verify:
- **Zero AI-slop leakage** — No banned cliché expressions from [references/anti-ai-checklist.md](./references/anti-ai-checklist.md).
- **Zero fabricated personal facts** — Never invent fake memories, citations, page numbers, or biographies; flag missing real citations or lived details explicitly.
- **Voice alignment** — Check that sentence cadence alternates smoothly, endings remain restrained, and tone matches the selected genre track (do not inject academic jargon into a tender personal essay, nor slang into a formal philosophy paper).
- **Optional automated lint** — When working in a local workspace with Python 3 available, run `python scripts/style_lint.py <draft.md>` to flag AI-isms, fence-sitting phrasing, and monotonous rhythm before delivery.
