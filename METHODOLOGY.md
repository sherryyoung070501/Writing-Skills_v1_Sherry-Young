# Methodology：如何 Fork 本仓库打造一套属于你的开源写作 Skill

> 写得「像自己」从来不是一句「请模仿某某风格」就能实现的 Prompt 魔法，而是一次对自身语言、思维与审美边界的反向工程。本文档整理了我在构建 **Write Like Sherryyy** (`write-like-sherryyy`) 时用过的一套方法论，方便你直接 Fork 本仓库，制作并开源属于你自己的个人写作 Skill。

---

## 第一步：语料选集（Curate Your Corpus）

不要把你写过的所有碎片一股脑塞给模型。最理想的提炼样本是 **8–15 篇你真心满意、且跨越不同文体或阶段的代表作**：

- **核心主文体（5–8 篇）**：如你的随笔、长博客、专栏散文。
- **跨文体补充（3–6 篇）**：如课程论文、书影评、演讲稿、书信或深度评论——跨文体比对最能照出你「无论写什么都改不掉的底层思维惯性」。
- **标出演变节点**：如果你早期和近期文风发生过明显转向（例如从辞藻华丽转向质朴平实），务必注明 **以哪一阶段为当前理想基准**，否则模型会把你早已淘汰的旧习惯当成特色来模仿。

---

## 第二步：提炼「风格不变量」（Extract Voice DNA）

把所有语料放在一起，不要只看「常用词」，而要从以下 **五个层次** 提炼跨文体共通的 `references/voice-dna.md`：

1. **思维推进方式（Cognitive Spine）**：你习惯怎么开篇？从故事切入还是从悖论切入？如何拆解概念、推进转折？
2. **情绪温度与边界（Emotional Register）**：你是热烈的、冷峻的、克制的，还是带点自嘲幽默？你在什么时候会主动「收住」？
3. **句法与节奏（Cadence & Pacing）**：你的长短句比例如何？有没有习惯性的独立短句停顿、设问句、对称句或特殊标点？
4. **词法与母题（Lexical Compass）**：哪些动词、转场词、文化意象或哲学母题在你笔下反复自然浮现？
5. **绝对禁区（Anti-Patterns）**：你最讨厌哪类表达？（例如 AI 腔、营销黑话、强行拔高、和稀泥折衷。）**负向约束往往比正向形容词管用十倍。**

---

## 第三步：设计「渐进式披露」架构（Progressive Disclosure）

遵循 [agentskills.io](https://agentskills.io/) 开放标准，不要把上万字风格规范全部塞进一个庞大的 `SKILL.md`：

- **`SKILL.md`（保持精炼，建议 150–300 行）**：只放 YAML 元数据、核心审美公理、工作模式路由表（Draft / Rewrite / Critique）以及指向 `references/` 的相对链接。
- **`references/`（按需加载）**：把不同文体（如随笔、论文、评论）、去 AI 味红线、脱敏改写对照拆分成独立 Markdown 文件，让 Agent 按用户任务只读取必需文件。
- **`assets/templates/`**：提供可复用的起稿骨架。
- **`scripts/`**：把机械可验证的规则（禁用词、感叹号密度、长短句标准差）写成零依赖脚本，让风格校验从「玄学」变成可量化检查。

---

## 第四步：构建 `Before → After` 对照范例

相比空泛地说「语言要克制、有思考深度」，给 Agent **3–5 组高质量的 `平淡/AI 稿 → 你的风格改写稿 + 一句话改动理由`**，风格还原度会立竿见影地跃升。

---

## 第五步：开源前的隐私脱敏审计（Mandatory Privacy Audit）

在执行 `git push` 公开仓库之前，务必对仓库内所有文件执行全量敏感词扫描，剔除：

- 真实姓名（如仅愿使用笔名）、联系方式或敏感身份信息；
- 具体院校/院系/班级编号、家庭或宿舍门牌地址；
- 未经授权的亲友、同学、师长姓名或可识别的私人事件细节；
- 原始未脱敏语料全文（建议在开源仓库中仅保留脱敏后的代表性句段拆解与重构示例，原始私人语料留存在本地即可）。

---

## 快速 Fork 操作清单

1. Fork 本仓库并重命名为 `<your-name>-writing-skill`；
2. 将 `skills/write-like-sherryyy/` 重命名为 `skills/write-like-<your-name>/`（全小写与连字符）；
3. 更新 `SKILL.md` 顶部的 `name`、`description`、`metadata.author`；
4. 更新 `.claude-plugin/plugin.json` 与 `.claude-plugin/marketplace.json` 中的名称与路径；
5. 替换 `references/` 下的 `voice-dna.md`、各分轨文体指南、`anti-ai-checklist.md` 与 `style-examples.md`；
6. 根据你的语言红线微调 `scripts/style_lint.py`；
7. 更新 `README.md` 中的安装命令仓库路径，完成隐私检查后推送至 GitHub，即可通过 `npx skills add <your-github-username>/<repo-name>` 分享给所有人使用。
