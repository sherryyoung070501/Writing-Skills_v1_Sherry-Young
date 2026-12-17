# Write Like Sherryyy v2.0（示禾一全人文社科写作 Agent Skill）

[![Agent Skills Standard](https://img.shields.io/badge/Agent_Skills-agentskills.io-blue.svg)](https://agentskills.io/)
[![Version: 2.0.0](https://img.shields.io/badge/Version-2.0.0-orange.svg)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Language: zh-CN](https://img.shields.io/badge/Language-zh--CN-red.svg)](#)

> 「**结构化思辨骨骼 × 质朴克制的人文血肉**」
>
> 基于 **Sherry Young（示禾一）** 跨文体写作实践沉淀而成的开源中文人文社科全类写作 Agent Skill——覆盖人文思辨论文、经典读书报告、社科实证与实验研究计划、公共短评、跨时空书信、个人随笔与碎片想法凝练。

[English Version](./README_EN.md)

---

## 这是什么？

通用大模型写中文人文社科内容时，常见几种典型跑偏：随笔堆砌华丽空洞的辞藻与鸡汤（「文胜质则史」）；学术论文滑向满屏正文加粗、标题冒号、机械排比、和稀泥，或压字数压成发涩的「文绉绉」电报体；研究计划要么写成夸张的科研基金申请书并编造「伪精确」事前参数，要么一说「带一点故事感」就把整篇 Proposal 写成散文随笔；整理个人碎片想法时又喜欢强行注水扩写成假学术八股。

**Write Like Sherryyy v2.0**（`write-like-sherryyy`）遵循 [Agent Skills 开放标准](https://agentskills.io/) 与 **渐进式披露（Progressive Disclosure）** 架构，将人文社科全场景写作拆解为 **4 种工作模式 × 5 大文体分轨**，配合五档语域温度光谱、反 AI 味与学术视觉红线以及分轨自检脚本，既可个人日常高频使用，也面向广大人文社科写作者复用。

### 风格底色与 v2.0 核心升级

- **先分轨，不串味**：严格区分学术语域与表达语域——思辨论文走「文白结合（白话为骨、雅词点睛、严忌文绉绉）」；社科实证/研究计划走「自然学术白话 + 仅引言局部一点故事感」，严防全文随笔化；个人想法提纯不注水。
- **本科/青年学者实证作业去装腔**：删掉不必要的经费预算与甘特图标配，能用清晰白话和对比表讲透的机制不硬堆方程符号，严禁编造未试测的「伪精确」事前数字。
- **学术视觉与改稿硬红线**：学术论文与研究计划正文段落**零加粗（禁止 `**...**`）**、各级标题**一律不用冒号**、协同改稿**严禁擅动作者已定稿段落**，并内置 Word 导出关闭中文行网格吸附（`snapToGrid=0`）防坑提醒。
- **直面锋芒，拒绝和稀泥**：先公平呈现表层或折衷观点，再清晰切开概念与机制张力；收束克制、有余韵，不喊鸡汤口号。

---

## 四大工作模式 × 五大文体分轨

调用时自动匹配工作模式，并仅按需加载对应文体的参考文档，保持上下文轻盈高效：

### 四大工作模式

| 工作模式 | 解决什么问题 | 触发方式示例 |
| :--- | :--- | :--- |
| **Mode 1 · Draft（从零共创）** | 给定选题、文献、研究想法或生活切片，按「立意—骨架—成文」推进（不捏造生平、引文与假数据） | `用 write-like-sherryyy 帮我起草一篇经典精读读书报告 / 行为经济学实验研究计划` |
| **Mode 2 · Rewrite（去 AI 味与风格重塑）** | 100% 忠实原意，四轮精修去除 AI 腔、黑话、和稀泥、正文乱加粗与语域串味 | `用 write-like-sherryyy 给这段草稿去 AI 味，调成自然克制的学术白话` |
| **Mode 3 · Co-Edit（协同改稿与无损控字/压页）** | 严禁擅动你已手改的段落，先对齐你的手改语感再改其余部分，无损压字数/压页数不删个人风格段 | `照着我手改好的前两段语感修改剩余部分，不动我改过的文字，并无损压到 10 页内` |
| **Mode 4 · Critique（结构与文风诊断）** | 按对应分轨五维体检文章，输出问题清单与 2–3 处「原句 → 改写示范」，不擅自代改全文 | `用 write-like-sherryyy 诊断这篇论文的逻辑和语感，给出修改建议` |

### 五大文体分轨（全人文社科谱系）

| 文体分轨 | 适用场景 | 核心语感 | 按需加载文件 |
| :--- | :--- | :--- | :--- |
| **Track 1 · 人文思辨论文与经典读书报告** (`academic`) | 哲学、政治学、历史学、社会学、文学课程论文、专题辨析长文、经典原典精读读书报告 | 文白结合（白话为骨、雅词点睛、忌文绉绉与假短句）、单轴深挖、推演后留人物/思想肖像与静水收束 | `references/genre-academic.md` |
| **Track 2 · 社科实证论文与实验研究计划** (`proposal`) | 行为经济学、实验经济学、社科实证课程论文与 Research Proposal、实验设计方案 | 自然学术白话 + 仅引言局部一点故事感（严忌全文随笔化）、去基金腔、少堆公式、禁伪精确事前参数 | `references/genre-social-science-proposal.md` |
| **Track 3 · 公共短评、热词拆解与跨时空书信** (`commentary`) | 社会热词祛魅、公共议题锐评、文化现象评论、致历史/文学人物或跨时空自我的书信 | 锋利克制、破词立锚、历史现场感与第二人称温度、术语当场用人话落地 | `references/genre-letter-commentary.md` |
| **Track 4 · 个人随笔与文化审美散文** (`essay`) | 岁时回望、成长纪事、旅途/人物素描、书影观演审美散文、公众号深度原创长文 | 以质朴裹深思、长短句呼吸留白、坦诚自嘲与悬而未决、静水落槌不喊鸡汤 | `references/genre-essay.md` |
| **Track 5 · 个人想法、读书札记与碎片凝练** (`thought`) | 零散灵感整理、语音口述成文、读书/听课即时札记、公众号轻短文、自我省察备忘 | 清澄坦诚、提纯不注水、留住「嘴替感」与思维活气，绝不硬扩成学术八股 | `references/genre-personal-thoughts.md` |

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

- **Antigravity**：`.agents/skills/write-like-sherryyy/` 或 `~/.agents/skills/write-like-sherryyy/`
- **Claude Code**：`.claude/skills/write-like-sherryyy/` 或 `~/.claude/skills/write-like-sherryyy/`
- **Cursor / Codex / 通用 Agent**：`.agents/skills/write-like-sherryyy/`

### 运行分轨风格自检脚本（v2.0）

仓库附带零依赖 Python 3 分轨自检脚本，支持 `--track` 指定分轨（`academic | proposal | commentary | essay | thought`），自动扫描 AI 腔、套话黑话、和稀泥句式、感叹号通胀，并在学术分轨专项检查**正文段落加粗、标题冒号、文言电报词、装腔伪短句口号、基金腔词与伪精确小数阈值**：

```bash
python skills/write-like-sherryyy/scripts/style_lint.py path/to/your-draft.md --track academic
python skills/write-like-sherryyy/scripts/style_lint.py path/to/your-proposal.md --track proposal
python skills/write-like-sherryyy/scripts/style_lint.py path/to/your-essay.md --track essay
```

---

## 仓库目录结构

```text
Writing-Skills_v1_Sherry-Young/
├── README.md                                        # 中文说明文档
├── README_EN.md                                     # English documentation
├── LICENSE                                          # MIT 开源协议
├── .claude-plugin/
│   ├── plugin.json                                  # 插件元数据（v2.0.0）
│   └── marketplace.json                             # Marketplace 索引配置
└── skills/
    └── write-like-sherryyy/
        ├── SKILL.md                                 # 核心路由、4 种模式与 5 轨操作指令
        ├── references/
        │   ├── voice-dna.md                         # 写作基因库与五档语域温度光谱
        │   ├── genre-academic.md                    # Track 1：人文思辨论文与经典读书报告
        │   ├── genre-social-science-proposal.md     # Track 2：社科实证论文与实验研究计划
        │   ├── genre-letter-commentary.md           # Track 3：公共短评、热词拆解与跨时空书信
        │   ├── genre-essay.md                       # Track 4：个人随笔与文化审美散文
        │   ├── genre-personal-thoughts.md           # Track 5：个人想法、读书札记与碎片凝练
        │   ├── anti-ai-checklist.md                 # 去 AI 味黑名单与学术视觉/改稿硬红线
        │   └── style-examples.md                    # 精选技法拆解与 6 组 Before→After 改写对照
        ├── assets/
        │   └── templates/
        │       ├── academic-outline.md              # Track 1 哲学论文与经典读书报告双模板
        │       ├── proposal-outline.md              # Track 2 社科实证与实验研究计划模板
        │       ├── commentary-outline.md            # Track 3 书信与热词短评骨架模板
        │       ├── essay-outline.md                 # Track 4 随笔与文化散文骨架模板
        │       └── thought-note-outline.md          # Track 5 个人想法与读书札记模板
        └── scripts/
            └── style_lint.py                        # 零依赖分轨中文风格与学术红线自检脚本
```

---

## 开源协议（License）

本项目采用 [MIT License](./LICENSE) 开源。
