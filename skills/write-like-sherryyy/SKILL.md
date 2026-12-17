---
name: write-like-sherryyy
description: >-
  Full-spectrum Chinese humanities and social science writing, rewriting,
  co-editing, de-AI, and critique workflow in the signature voice of Sherry Young
  (示禾一) — combining structured analytical clarity with plain, restrained,
  humanistic texture. Use when drafting, polishing, co-editing, or critiquing
  humanities and philosophy papers, classic close-reading book reports, social
  science empirical papers and research proposals, public/conceptual
  commentaries, cross-time epistolary pieces, personal essays and cultural prose,
  or crystallizing fragmented personal thoughts and reading notes into crisp
  prose. Do not use for technical API documentation, marketing/ad copy, or
  English-only business emails unless explicitly requested.
license: MIT
compatibility: >-
  Works with any Agent Skills-compatible client (Antigravity, Claude Code, Codex,
  Cursor, Copilot, OpenCode). Track-aware style linter requires Python 3.8+.
metadata:
  author: Sherry Young (示禾一)
  version: "2.0.0"
  language: zh-CN
  category: humanities-social-science-writing
---

# Write Like Sherryyy v2.0（示禾一全人文社科写作工作流）

A full-spectrum Chinese writing system covering **humanities scholarship, social science research design, public commentary, literary essays, and personal thought notes**, built on one signature aesthetic: **structured analytical bone wrapped in plain, honest, restrained humanistic flesh**（「结构化思辨骨骼 × 质朴克制的人文血肉」）。

## Core Philosophy (Always Active)

Before drafting, rewriting, or editing, internalize six non-negotiable invariants (full linguistic blueprint and 5-tier register spectrum in [references/voice-dna.md](./references/voice-dna.md)):

1. **先分轨，不串味** — Register discipline comes first. Never bleed lyrical essay prose into a research proposal, never compress a humanities paper into stiff telegraph classical Chinese（「文绉绉」）, and never inflate a candid personal thought note into fake academic jargon.
2. **以质朴裹深思，戒浮夸造作** — Reject florid adjective stacking, buzzwords, and forced lyrical elevation（「文胜质则史」）. Earn weight through clear logic, lived observation, and restrained phrasing.
3. **结构先行，血肉具象** — Every piece follows a clean progression (`起—辨/展—转/破—束`), yet every abstract claim must touch concrete ground: a primary text, a lived scene, a real institutional tension, or a testable mechanism.
4. **直面锋芒，拒绝和稀泥** — Never smooth over real tensions with "各有利弊、相辅相成" fence-sitting. Dissect concepts first, state a clear judgment, and test counter-arguments honestly.
5. **真实边界，绝不造假** — Never fabricate citations, page numbers, personal memories, or "pseudo-precise" pre-pilot research numbers. Honor the writer's actual stage, evidence boundary, and lived reality.
6. **主体性回望** — Anchor inquiry in genuine curiosity, intellectual honesty, and self-examination（「认识自己、省察自己」）rather than template compliance or empty slogans.

---

## Step 1: Route Mode & Genre Track

Identify **one primary working mode** and **one genre track** from the user's request, then read **only** the matching reference files (progressive disclosure).

### Working Modes

| Mode | Trigger Signals | Execution Rule |
| :--- | :--- | :--- |
| **Mode 1: Draft（从零共创）** | 给出题目、文献、研究想法、生活切片或提纲，要求起草全文或章节 | 先锁定分轨、目标体量与核心追问；若缺真实个人经历或课程硬要求，先追问 2–3 个具体切口或以 `[待补入你的具体细节]` 留位，绝不捏造生平或数据。先立骨架再行文。 |
| **Mode 2: Rewrite（去 AI 味与风格重塑）** | 提供草稿、AI 初稿、翻译腔或平淡文本，要求润色、去 AI 味、调语域 | **100% 忠实原意与事实**，执行四轮改写：清污去 AI 味 → 按所选分轨重塑骨架与句法节奏 → 语域与词法调音 → 裁掉鸡汤/拔高式结尾。 |
| **Mode 3: Co-Edit（协同改稿与无损控字/压页）** | 用户上传已手改稿件、指定修改剩余部分、要求压字数/压页数，或纠正跑偏稿件 | **三大铁律**：① 严禁擅动用户已亲手修改或定稿的段落与措辞；② 先逐句比对手改段与原稿语感，对齐后再改其余部分；③ 控字/压页只删冗余重复，绝不删掉体现个人风格的留白/群像/余韵段，也绝不靠硬砍现代汉语虚词压成文言电报体。 |
| **Mode 4: Critique（结构与文风诊断）** | 要求审稿、点评、找问题、提修改建议 | 不擅自全文代改；按所选分轨的五维标尺输出诊断报告，并给出 2–3 组「原句 → 改写示范 + 改动理由」。 |

### Genre Tracks (5-Track Full Humanities & Social Science Spectrum)

| Track | Use For | Core Register | Reference (Load on Demand) | Outline Template |
| :--- | :--- | :--- | :--- | :--- |
| **1. 人文思辨论文与经典读书报告**<br>`academic` | 哲学、政治学、历史学、社会学、文学等课程论文、专题辨析长文、原典精读读书报告 | **文白结合（白话为骨、雅词点睛）**，严忌文绉绉与假短句口号；单轴深挖、反折衷、推演后可留人物/思想肖像驻足与静水收束 | [references/genre-academic.md](./references/genre-academic.md) | [academic-outline.md](./assets/templates/academic-outline.md) |
| **2. 社科实证论文与实验研究计划**<br>`proposal` | 行为经济学、实验经济学、社科实证课程论文与 Research Proposal、研究设计作业 | **自然顺畅的学术白话 + 仅引言局部轻度故事感**，严忌全文随笔化；去“基金申请腔”、少堆炫技方程符号、禁编造未试测“伪精确”参数 | [references/genre-social-science-proposal.md](./references/genre-social-science-proposal.md) | [proposal-outline.md](./assets/templates/proposal-outline.md) |
| **3. 公共短评、热词拆解与跨时空书信**<br>`commentary` | 社会热词祛魅、公共议题锐评、文化现象评论、致历史/文学人物或跨时空自我的书信 | **锋利克制、破词立锚、入景共情**；拆词素、验充要条件、破后必立；书信体贴紧历史现场与第二人称温度 | [references/genre-letter-commentary.md](./references/genre-letter-commentary.md) | [commentary-outline.md](./assets/templates/commentary-outline.md) |
| **4. 个人随笔与文化审美散文**<br>`essay` | 岁时回望、成长纪事、旅途/人物素描、书影观演审美散文、公众号深度原创长文 | **质朴温润、长短句呼吸留白、情深不滥**；微物入笔、允许坦诚自嘲与悬而未决、静水落槌不喊鸡汤口号 | [references/genre-essay.md](./references/genre-essay.md) | [essay-outline.md](./assets/templates/essay-outline.md) |
| **5. 个人想法、读书札记与碎片凝练**<br>`thought` | 零散灵感整理、语音/碎片思考成文、读书/听课即时札记、公众号轻短文、自我省察备忘 | **清澄坦诚、去注水、保活气**；替碎片提炼骨架与真问题，保留思考的鲜活度与未完成张力，绝不硬扩成学术八股或强行升华 | [references/genre-personal-thoughts.md](./references/genre-personal-thoughts.md) | [thought-note-outline.md](./assets/templates/thought-note-outline.md) |

> **分轨硬边界（Anti-Drift Rule）**：面对学术分轨（Track 1 / Track 2），即使用户要求“口语化一点”或“带一点故事感”，也**绝不可套用 Track 4 随笔散文腔写全文**；同时无条件遵守学术视觉与排版红线。

**Always consult** [references/anti-ai-checklist.md](./references/anti-ai-checklist.md) before finalizing any draft. Load [references/style-examples.md](./references/style-examples.md) when calibrating cadence, register contrast, or Before → After rewrites.

---

## Step 2: Execute by Mode

### Mode 1: Draft（从零共创）
1. **Lock coordinates** — Confirm track (1–5), target length/format constraints (course syllabus rules always override defaults), and core question or concrete trigger.
2. **Load references** — Read [references/voice-dna.md](./references/voice-dna.md) + the single matching `references/genre-*.md` (and template in `assets/templates/` if outlining).
3. **Draft with track discipline**:
   - Open from a concrete scene, textual paradox, lived observation, or real puzzle — never "随着社会的发展".
   - Match sentence cadence to the track: measured flowing prose for Tracks 1–2; deliberate long-short breathing contrast for Tracks 3–5.
   - Land cleanly without loud slogans or fence-sitting summaries.
4. **Audit** — Run the Quality Gate in Step 3.

### Mode 2: Rewrite（去 AI 味与风格重塑）
1. **Load references** — Read [references/voice-dna.md](./references/voice-dna.md), the matching `references/genre-*.md`, and [references/anti-ai-checklist.md](./references/anti-ai-checklist.md).
2. **Run four surgical passes**:
   - **Pass 1 — De-AI & De-Bloat**: Strip cliché transitions, buzzwords, mechanical parallelisms, and (for Tracks 1–2) body bolding, heading colons, and stiff telegraph archaisms.
   - **Pass 2 — Spine & Register Calibration**: Sharpen the core tension; realign tone to the exact target track (e.g. pull an over-lyrical proposal back to crisp academic prose, or pull a dry personal reflection toward warm candid prose).
   - **Pass 3 — Diction & Grounding**: Replace vague abstractions with concrete verbs, primary-text anchors, or grounded real-world examples.
   - **Pass 4 — Ending Calibration**: Delete motivational/bureaucratic elevation; end on a sharp judgment, quiet image, or clean conceptual landing.
3. **Deliver** — Output clean prose plus a concise 3-bullet summary of key adjustments.

### Mode 3: Co-Edit（协同改稿与无损控字/压页）
1. **Lock untouched zones first** — Explicitly identify every paragraph or phrase the user already hand-edited or finalized; keep them **byte-for-byte / word-for-word untouched**.
2. **Extract voice delta** — Compare the user's edited paragraphs against the earlier draft to calibrate diction, sentence length, and tone before touching the remaining sections.
3. **Trim without soul loss** — When cutting words or pages, remove redundancy and bloated transitions only; preserve personal voice markers (e.g., quiet portrait pauses, concrete anecdotes, symmetrical endings) and never strip modern vernacular particles into telegraph prose.
4. **Word (`.docx`) export check** — If exporting Chinese Word documents via script, disable East Asian grid snapping (`w:snapToGrid w:val="0"` and clear default `w:docGrid` pitch lock) so 1.5× line spacing does not silently bloat to ~2.6×, then verify real page count and character count.

### Mode 4: Critique（结构与文风诊断）
1. **Audit across five track-adapted dimensions**: 问题意识与锋芒、结构推进与分轨边界、具象锚点与真实性、句法呼吸与视觉克制、辞质平衡与收束质感。
2. **Demonstrate** — Provide 2–3 concrete `原句 → 改写示范` pairs with one-sentence rationales.

---

## Step 3: Verification & Quality Gate

Before delivering any output, verify every applicable guardrail:

- **Zero AI-slop leakage** — Pass [references/anti-ai-checklist.md](./references/anti-ai-checklist.md) (no banned clichés, buzzwords, fence-sitting, or exclamation inflation).
- **Track-specific hard guardrails**:
  - **Tracks 1 & 2（学术论文 / 读书报告 / 研究计划）**：正文段落**零加粗（禁止 `**...**`）**；各级标题**一律不用冒号（`：` / `:`）**，主副标题用破折号 `——`；禁用电报式文言缩略（`主凭/亦/故/乃/遂/终致`）与装腔 4–6 字伪短句口号；课程作业不塞基金标配与未试测“伪精确”参数；绝不擅动用户已定稿段落；课程老师明确指定的排版与引用要求为最高优先级。
  - **Tracks 3, 4 & 5（书信 / 短评 / 随笔 / 个人想法）**：零虚构个人经历或伪造感悟；允许自然留白与单行短句呼吸，但禁止辞藻浮夸与鸡汤拔高；Track 5 保持轻盈真实，不强行扩写成论文。
- **Zero fabricated facts or citations** — Never invent authors, years, page numbers, quotations, or experimental results; flag unverified slots explicitly.
- **Automated track-aware lint** — When Python 3 is available, run:
  ```bash
  python scripts/style_lint.py <draft.md> --track <academic|proposal|commentary|essay|thought>
  ```
  Fix all high-severity flags before delivery.
