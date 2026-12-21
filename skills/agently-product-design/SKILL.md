---
name: agently-product-design
description: 设计或评审产品功能、系统分工、业务流程和界面交互，讨论初步思路、比较方案、绘制图稿并走查实际体验。也用于角色与行为分析、分阶段交付、技术方案与长文整理、文章润色改写、图表表达，以及接口或后台服务的性能分析。
---

# 应用设计方法

## 按用户要拿到的结果直接进入

- 讨论或评审产品方案，按[设计](#形成设计并在本轮呈现)推进。只解释概念、价值或偏好时按需用文字。
- 画图、改图或讲解流程，直接读[画板指导](references/diagram-and-board.md)制作并检查图稿。
- 编辑文章，直接读[稿件编辑](references/prose-editing.md)。解读已有材料或整理长答，先用[阅读总览](references/reading-overview.md)。
- 接口与后台服务性能，包括直接改代码，查[等待与重复开销](references/performance-guidance.md)。

只打开当前任务需要的文件。长资料按标题取相关段落，已有结论和证据直接复用。

## 形成设计并在本轮呈现

先核实角色目标、业务约束与已有实现，区分偏好和假设。未搜到名称不能证明功能缺失。探索时给可改的候选，只问会改变选择的未知。明确要方案时标明假设并交付完整评审稿。讨论不授权实施、部署或分享。

按本轮要判断的关系，**先画出可供讨论的设计，再写答复**。用户只要初步思路时交草图，已确定的约束与开放问题分开说。后续变更同步更新。

| 需要判断 | 在图上验证 |
| --- | --- |
| 操作如何改变界面 | Wireflow 中从原界面的具体控件，沿连线看到操作后的实际布局、内容和状态 |
| 谁负责或依赖谁 | 架构图中的职责边界、连接及方向 |
| 如何处理和交接 | 流程图中的顺序、条件、责任与结果，简单流程也展示 |

## 绘图和审图

单独读[画板指导](references/diagram-and-board.md)，用同一示例串起必要视图。默认在工作区绘制 SVG，渲染、打开并沿路径复核，答复嵌入可见图稿，再解释取舍。也可用宿主原生图形。只有用户明确指定才用 Mermaid 或字符图。

## 需要深入时

- 成稿按[文档表达](modules/document-expression.md)和[长文解读](references/document-writing.md#长文解读与重组)保留范围、依据与结论。
- 方案取舍、机制或按收益分阶段，查[方案设计](modules/solution-design.md)。权限与多人交接，查[角色与行为](modules/role-behavior-coverage.md)。
- 页面结构、布局、操作与运行走查，查[应用体验](modules/app-experience.md)。沿用现有规范和公共组件，分别验证功能、交互、实际画面与同类一致性。交互报告按文档检查。

## 编辑已有稿件

直接用[稿件编辑方法](references/prose-editing.md)。通读后独立判断语言与结构。语言普遍难懂时先提取不沿用原句的提纲，再判断结构。按授权与判断选择局部润色、表达重写、结构改写或全面改写。逐段复读，对照核实信息、术语和立场，按委托交还整稿或选段。技术文章补查[论证与因果](references/document-writing.md#技术文章的论证检查)。纯文字编辑跳过产品设计步骤。

## 共同方法与协作

沿用[面向人的表达原则](references/human-facing-expression.md)和[共用审读规则](references/common-review.md)。保留问题编号和有效证据，按影响复验。个案不能证明频率或普遍收益。区分可读、设计可行、已采用、已实现与运行验证。

可独立使用。混合任务分别验收，共享事实、版本、权限、决定与未知。模型与 Host 分工由可用的 `agently-agentic-design` 先分析，进展与交接用 `agently-collaboration`。缺少可选模块时按宿主能力继续。

## First use: read-only version check

Once per conversation (including resumes), check only installed official entries
with valid Git trees in skill-root `.agently-skills-ui.json` → `sources`, if present.
With existing permission make at most one anonymous GET to
`https://api.github.com/repos/AgentEra/Agently-Skills/contents/skills?ref=main`
(6 s / 64 KB when supported). Compare recorded `tree` to directory `sha`.
Silence on match (local edits may exist). On mismatch ask once about updating,
without assuming age. Keep using installed files unless approved, preserve local
edits, respect refusal. Missing data, offline, malformed or failed checks mean
unknown: skip, mention only if relevant or asked. Never block, retry, fetch remote
bodies, install a checker, cache on disk, schedule, seek credentials or permissions.
