# Write Like Sherryyy（示禾一写作风格 Agent Skill）

[![Agent Skills Standard](https://img.shields.io/badge/Agent_Skills-agentskills.io-blue.svg)](https://agentskills.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Language: zh-CN](https://img.shields.io/badge/Language-zh--CN-red.svg)](#)

> **「结构化思辨骨骼 × 质朴温润的人文血肉」**
>
> 一套提炼自 **Sherry Young（示禾一）** 多年真实写作语料的开源 Agent Skill，同时也是一个**可供任意写作者 Fork 复刻的「个人写作风格 Skill」开源范式**。

[English Version (README_EN.md)](./README_EN.md) · [如何 Fork 打造你自己的写作 Skill (METHODOLOGY.md)](./METHODOLOGY.md)

---

## 这是什么？

通用大模型写作往往陷入两种极端：要么堆砌华丽空洞的辞藻与鸡汤（「文胜质则史」），要么滑向机械排比、和稀泥与塑料黑话（「总而言之」「相辅相成」「底层逻辑」）。

**Write Like Sherryyy** (`write-like-sherryyy`) 遵循 [Agent Skills 开放标准](https://agentskills.io/) 与 **渐进式披露（Progressive Disclosure）** 架构，从横跨随笔、文化散文、跨时空书信与哲学课程论文的真实作品中，系统提炼出可复现的写作基因、文体分轨规则、反 AI 味红线与句法自检工具。

### 风格底色速览

- **以质朴裹深思**：克制辞藻浮华，用精准的日常物象与自然间杂的古典韵味撑起文字质感。
- **双螺旋结构**：既有清晰的哲学思辨骨架（辨名 → 双问推进 → 边界检验），又不失温润克制的人文体温。
- **拒绝和稀泥**：直面概念张力与现实无力感，不写圆滑的「各有利弊、相辅相成」。
- **长短句呼吸感**：铺陈长句蓄势后以极短的独立句落槌定格，结尾静水收束、留白余韵。
- **主体性回望**：聚焦自我省察、从外部合理化规则中抽离，回到「生命的零度」。

---

## 三大工作模式 × 三大文体分轨

Skill 会根据你的指令自动路由工作模式，并**仅按需加载**对应文体的参考文档（不浪费上下文 Token）：

| 工作模式 | 解决什么问题 | 触发方式示例 |
| :--- | :--- | :--- |
| **Mode 1 · Draft（从零共创）** | 给定选题、素材或提纲，按 Sherry 的思维路径先立骨架再成文（绝不捏造虚假生平） | `用 write-like-sherryyy 帮我起草一篇关于「独处与闲暇」的随笔` |
| **Mode 2 · Rewrite（Sherry 化润色 / 去 AI 味）** | 100% 忠实原意，四轮精修去除 AI 腔、黑话、和稀泥与强行拔高 | `用 write-like-sherryyy 把下面这段草稿去 AI 味并润色成 Sherry 风格` |
| **Mode 3 · Critique（文风与结构诊断）** | 五维体检文章结构、锋芒、具象锚点、节奏与辞质平衡，输出 2–3 处改写示范 | `用 write-like-sherryyy 诊断这篇论文的逻辑和文风，不要直接全文重写` |

| 文体分轨 | 适用场景 | 按需加载文件 |
| :--- | :--- | :--- |
| **Track A · 随笔与文化散文** | 成长纪事、岁时回望、人物/旅途素描、读书观演随笔、文化审美散文 | `references/genre-essay.md` |
| **Track B · 人文社科与哲学论文** | 哲学/思想史/伦理学论文、概念辨析、思想实验拟答与「冷峻推演后的精神肖像」 | `references/genre-academic.md` |
| **Track C · 跨时空书信与思辨短评** | 致历史/文学人物书信、热词祛魅与拆解、现代性规则反思 | `references/genre-letter-commentary.md` |

---

## 快速安装

兼容 **Antigravity、Claude Code、Codex、Cursor、GitHub Copilot、OpenCode** 等所有支持 `SKILL.md` 开放标准的 AI 客户端。

### 方式一：通过 `skills` CLI 一键安装（推荐）

```bash
# 安装到当前项目
npx skills add sherryyoung070501/Writing-Skills_v1_Sherry-Young

# 全局安装（对所有项目生效）
npx skills add sherryyoung070501/Writing-Skills_v1_Sherry-Young -g
```

### 方式二：手动复制到对应 Agent 的 Skills 目录

克隆本仓库后，将 `skills/write-like-sherryyy` 目录复制到你的客户端目录即可：

- **Antigravity**：`.agents/skills/write-like-sherryyy/` 或 `~/.gemini/config/skills/write-like-sherryyy/`
- **Claude Code**：`.claude/skills/write-like-sherryyy/` 或 `~/.claude/skills/write-like-sherryyy/`
- **Cursor / Codex / 通用 Agent**：`.agents/skills/write-like-sherryyy/`

### 可选：运行本地风格自检脚本

仓库内置零依赖的 Python 3 风格扫描器，可自动检测草稿中的 AI 味起手式、黑话、和稀泥句式、感叹号通胀以及长短句节奏单一问题：

```bash
python skills/write-like-sherryyy/scripts/style_lint.py path/to/your-draft.md
```

---

## 仓库目录结构

```text
Writing-Skills_v1_Sherry-Young/
├── README.md                                  # 中文说明文档
├── README_EN.md                               # English documentation
├── METHODOLOGY.md                             # 可复用方法论：如何 Fork 打造你自己的写作 Skill
├── LICENSE                                    # MIT 开源协议
├── .claude-plugin/
│   ├── plugin.json                            # 插件元数据（兼容 Claude Code / Antigravity）
│   └── marketplace.json                       # Marketplace 索引配置
└── skills/
    └── write-like-sherryyy/
        ├── SKILL.md                           # 核心路由与操作指令（渐进式披露入口）
        ├── references/
        │   ├── voice-dna.md                   # 跨文体共通写作基因与高频词群
        │   ├── genre-essay.md                 # 分轨 A：随笔与文化散文
        │   ├── genre-academic.md              # 分轨 B：人文社科与哲学学术论文
        │   ├── genre-letter-commentary.md     # 分轨 C：跨时空书信与思辨短评
        │   ├── anti-ai-checklist.md           # 去 AI 味黑名单与交付前五问红线
        │   └── style-examples.md              # 严格脱敏后的技法拆解与 Before→After 改写对照
        ├── assets/
        │   └── templates/
        │       ├── essay-outline.md           # 随笔/散文起稿骨架模板
        │       ├── academic-outline.md        # 哲学/社科论文推演模板
        │       └── commentary-outline.md      # 书信/热词短评骨架模板
        └── scripts/
            └── style_lint.py                  # 零依赖中文去 AI 味与节奏自检脚本
```

---

## 如何 Fork 打造属于你的个人写作 Skill？

本仓库不仅是一套可直接使用的写作 Skill，更是一份完整的**「个人风格蒸馏模板」**。如果你也想把自己的随笔、博客、论文或日记沉淀为可复用的 AI 写作 Skill：

1. 点击右上角 **Fork** 本仓库；
2. 完整阅读 [METHODOLOGY.md](./METHODOLOGY.md)，按五步法整理你的代表性语料、提炼风格不变量（Voice DNA）、划分文体分轨、建立负向红线；
3. 替换 `skills/write-like-sherryyy/` 为你自己的 Skill 目录与 `references/` 内容，并务必完成隐私脱敏审计。

---

## 隐私与版权声明

- 本开源仓库中的所有范例与拆解均已严格剔除个人学号、真实院校班级、具体地理门牌与亲友姓名等隐私信息，仅保留公开笔名 **Sherry Young（示禾一）** 与纯方法论/技法级示范。
- 本项目采用 [MIT License](./LICENSE) 开源；欢迎引用、改造或基于本框架构建属于你自己的写作 Skill。
