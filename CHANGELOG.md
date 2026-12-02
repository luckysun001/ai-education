# 更新日志

本文件记录「开源 AI 实战指南」的重要变更。

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/)，版本语义：

- **主版本号**：内容体系重构，或学习路径发生变化
- **次版本号**：新增章节/模块，或大范围内容更新
- **修订号**：错误修正、链接修复、措辞调整

> ⚠️ 工具名称、模型版本与价格会随时间变化。文档中涉及具体产品的地方均标注了「最后更新」时间，
> 实际请以各产品官网为准。

---

## [v2.3] — 2026-12-02

新增在线阅读站点：46 篇文档从「只能在 GitHub 逐个点开」变成可搜索、带侧边导航的文档站。

### 新增

- **MkDocs Material 静态站点**
  - `mkdocs.yml`：按三个子项目组织导航（行业百宝箱 / 职业技能 / 无代码实验室），启用中文搜索、深色模式、代码复制
  - `scripts/sync_docs.py`：把散落在根目录与各子项目目录的 Markdown 收集到临时 `docs/`（已 gitignore），保持「一份源文件、两种呈现」
  - `.github/workflows/docs.yml`：推送 `main` 自动构建并以 `--strict` 模式部署到 GitHub Pages
  - `requirements-docs.txt`：锁定 mkdocs / mkdocs-material / pymdown-extensions 版本区间
  - 线上地址：https://luckysun001.github.io/ai-education/

### 修正

- 中文标题锚点在 MkDocs 1.6 下会被丢弃（生成 `_1`/`_2` 这类 id），改用 `pymdownx.slugs` 的 Unicode slug，
  使站内目录链接与 GitHub 的锚点规则一致
- `ai-career-accelerator/learning-paths/README.md` 指向 `#按职业角色分类` 的链接失效——该标题含 emoji，
  实际锚点是 `#-按职业角色分类`（GitHub 上同样失效），已修正
- `check_links.py` 跳过 `docs/`、`site/` 等构建产物目录，避免对生成的副本重复校验

---

## [v2.2] — 2026-10-17

补齐此前标注为「占位 / 正在编写」的章节，并修正字数徽章与实测不符的问题。

### 新增

- **通用技能与工具清单**（`ai-career-accelerator/general-skills/README.md`）
  - AI 工具选择指南：用「订阅费 ÷ 时薪」算回本时间，再给值得/不值得付费的三类场景
  - Prompt 核心技能清单：10 个技巧分两梯队，前 5 条覆盖 80% 日常场景
  - 效率提升清单：4 类最该交给 AI 的事、3 类别指望它的事，以及 7 天挑战
  - 避坑指南：6 个高频错误（把输出当事实、一次性丢大段材料、贴机密、被第一版带跑等）

- **学习路径**（`ai-career-accelerator/learning-paths/README.md`）
  - 30 天入门计划：每天 30 分钟，四周从「会用」到「用稳」，含每周产出
  - 14 天专项提升：拆解 → 调教 → 固化，攻破 3 个本职业高频场景
  - 7 天团队落地：摸底 → 定边界 → 选场景 → 做模板 → 工作坊，附失败模式对照表

- **工具推荐**（`ai-industry-toolkit/tools/README.md`）：从占位章节改为**选型方法论**——
  先选类别再选工具、四类工具速查表（含常见坑）、5 个问题定选型的决策表、三种组合用法
- **实战案例**（`ai-industry-toolkit/use-cases/README.md`）：3 个可复用案例
  （周报提速 / 会议纪要改造 / 客服工单分类），每个按「背景-方案-成效-复盘」四段写，
  并给出三个案例的共同经验

### 修正

- 字数徽章改为实测值（此前与内容不符）：职业加速器 9.4万 → **8.0万**，
  行业工具包 5.9万 → **11.2万**，无代码实验室 5万 → **3.7万**

---

## [v2.1] — 2026-10-10

面向 2026 年的一次**时效性刷新**。方法论部分（Prompt 黄金法则、CoT、Few-shot、迭代优化）保持不变，
更新集中在工具、模型与新能力层。

### 新增

- **AI 智能体（Agent）入门**（`ai-industry-toolkit/getting-started/04-ai-agent.md`）
  - 智能体与普通 AI 助手的区别：一个「说」，一个「做」
  - 三类你现在就能用上的智能体：大模型自带智能体模式、AI 编程智能体、零代码搭建平台
  - 核心方法：给智能体下指令要讲「**目标 + 约束 + 交付形式**」，而不是一步步教它怎么做
  - 安全提醒：涉及钱、删除、对外发送的动作必须人工确认

- **MCP 是什么**（`ai-industry-toolkit/getting-started/05-mcp.md`）
  - 用「AI 工具的 USB-C 接口」解释统一连接标准
  - N×M 集成税 → N+M 的省事逻辑
  - 普通人只需判断「这个授权该不该给」，附最小权限原则

### 更新

- **常用工具介绍**（`03-common-tools.md`）重写
  - 按「能力分层 + 选型方法」组织，不再罗列易过时的精确版本号与价格
  - 新增「推理模式」「AI 智能体」两节
  - 代码类工具改按「AI 编辑器 / 命令行智能体 / 国产」三类划分
- `ai-industry-toolkit/industries/finance/README.md` 推荐工具表刷新，补充国产模型与 AI 搜索工具
- 统一加入「最后更新：2026 年 10 月」时间锚点，便于后续维护
- 版本徽章 v2.0 → v2.1

### 修复

- 清理硬编码年份示例：`02-prompt-engineering.md` 的「2024 年 AI 行业发展趋势」→「最近一年」
- `finance/README.md` 模板占位符「[2024 年 Q1]」→「[最新一期]」

### 工程

- 新增 `.github/workflows/ci.yml`（多版本 Python CI），CI 首次在远程生效

---

## [v2.0] — 2026-08-12

### 新增

- `.github/scripts/check_links.py`：自动校验文档内相对链接，防止断链再次累积

### 修复

- 修复 **35 处断链**：跨仓链接改为绝对 URL、修正相对路径深度错误

### 更新

- 补齐 `ai-industry-toolkit` 下的 `tools/` 与 `use-cases/` 章节

---

## [v1.1] — 2026-08-10

### 修复

- 修复 CONTRIBUTING.md 及各分册 README 中不存在的组织链接（原 `opensource-ai-projects` 组织不存在，
  统一改为 `luckysun001/<仓库>` 实际地址）

---

## [v1.0] — 2026-07-13

首个正式版本发布，包含三个子项目：

- 🏭 **AI 行业应用百宝箱**：8 个行业的应用指南
- 💼 **AI 职业技能加速器**：7 个职业的技能手册
- 🧪 **无代码 AI 实验室**：6 个模块的实战教程

合计 15 个行业与职业、20 万+ 字、100+ 个可直接使用的场景 Prompt。

---

[v2.1]: https://github.com/luckysun001/ai-education/compare/v2.0...v2.1
[v2.0]: https://github.com/luckysun001/ai-education/compare/v1.1...v2.0
[v1.1]: https://github.com/luckysun001/ai-education/compare/v1.0...v1.1
[v1.0]: https://github.com/luckysun001/ai-education/releases/tag/v1.0
