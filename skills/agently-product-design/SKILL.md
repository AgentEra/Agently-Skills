---
name: agently-product-design
description: 从需求形成或评审产品与技术方案，明确功能、角色、系统分工、业务流程和界面交互。也用于分阶段交付、图稿和文档设计、应用体验走查、接口与后台性能分析。包括改变产品行为的旧稿修订。仅改表达或解读材料优先用 agently-writing-and-editing。
---

# 应用设计方法

## 按用户要拿到的结果直接进入

已有方案、图稿或多轮讨论时，先按[判断已有成果如何使用](references/common-review.md#判断已有成果如何使用)确定改动范围。仅整理或转交已定成果时，从有效稿件出发，按[文档表达](modules/document-expression.md)交付。

沿用前文明确的对象、受众、约束与已定事项。凡需决定产品如何运行、谁负责或哪些操作改由系统处理，先按设计检查受影响的部分。仅改善可读性或转写已定方案时保留原有设计。

- **决定如何设计或评审现有方案**。即使最终要写成文档，也先按[设计](#形成设计并在本轮呈现)检验方案。只解释概念、价值或偏好时按需用文字。
- **根据已有材料另作说明、速查或导读**。先单独读[阅读总览与长文解读](references/reading-overview.md)组织成稿。逐条核对原文中改变结果的条件，分清哪些结果到此结束、哪些允许继续。讲流程仍须[配图](#绘图和审图)。
- **修订原稿的表达**。走[编辑已有稿件](#编辑已有稿件)，纯文字编辑跳过产品设计步骤。
- **画图、改图或讲解流程**。按[绘图和审图](#绘图和审图)交付。**接口与后台服务性能**，包括直接改代码，查[等待与重复开销](references/performance-guidance.md)。

只读适用章节。长资料先定位标题，分开取回所需段落。若回传截断，补读缺少的部分。已读且未变化的内容直接复用。

## 形成设计并在本轮呈现

已有产品先沿资料目录核对相应规范、实现和同类界面。**改变职责、状态归属、权限或其他业务运行方式，按重大功能更新处理**，包括以修订旧稿交付的变更。先查[现行架构与变更影响](modules/solution-design.md#现行架构与变更影响)，用架构图对照复用与新增，解释哪些边界决定了方案，再展开入口、交互与规则。让读者在评审稿开头就能看到这张图。

按[方案设计的讨论与收敛](modules/solution-design.md#设计讨论与方案收敛)推进。检索未命中不能证明功能缺失。探索时给出候选、依据、代价与未知，只问影响选择的关键问题。设计、讨论或确认方向时，若其他做法可能改变取舍，主动查找同类问题的成熟实践和相关前沿研究，[与当前方案比较](modules/solution-design.md#在同一需求基准上比较)。明确要方案时标明假设，交付完整评审稿。拟提纲时按[成稿用途](references/common-review.md#按用途选择结构与标题)组织正文。评审稿用便于查找和引用的专业主题组织章节，场景和示例就近解释方案。讨论不授权实施、部署或分享。

按[图稿选择表](references/design-deliverables.md#先分清表达对象保真程度与可操作程度)选择必要视图。涉及用户操作时先看[从需求到界面设计](modules/app-experience.md#从需求到可评审的界面设计)。

按本轮要判断的关系，**先画出可供讨论的设计，再写答复**。用户只要初步思路时交草图，已确定的约束与开放问题分开说。后续变更同步更新。

| 需要判断 | 在图上验证 |
| --- | --- |
| 操作如何改变界面 | Wireflow 让读者从触发控件看出哪里变了、什么仍保留。涉及返回、切换或恢复时能找到入口并判断结果。连线优先用自然曲线箭头。仅判断单个界面时可用一幅线稿 |
| 谁负责或依赖谁 | 架构图中的职责边界、连接及方向 |
| 如何处理和交接 | 流程图中的顺序、条件、责任与结果，简单流程也展示 |

交付前逐个指出待判断的问题在图稿和正文中怎样得到回答。按[角色与行为](modules/role-behavior-coverage.md)走查。遮住新功能内部的步骤，首次使用者能在原工作界面找到它吗？已有活动进行中时，能判断如何继续、退出和找回结果吗？界面用具体示例呈现变化，资料不足时标明假设。缺少关键视图先补齐。短追问继承原任务，变更后同步更新相关视图。

## 绘图和审图

单独读[画板指导](references/diagram-and-board.md)，用同一示例串起必要视图。默认在工作区绘制 SVG，渲染、打开并沿路径复核，答复嵌入可见图稿，再解释取舍。也可用宿主原生图形。只有用户明确指定才用 Mermaid 或字符图。

## 需要深入时

- 独立文档的撰写与读者走查用[文档表达](modules/document-expression.md)。
- 方案取舍、机制或按收益分阶段，查[方案设计](modules/solution-design.md)。权限与多人交接，查[角色与行为](modules/role-behavior-coverage.md)。
- 页面结构、布局、操作与运行走查，查[应用体验](modules/app-experience.md)。沿用现有规范和公共组件，分别验证功能、交互、实际画面与同类一致性。交互报告按文档检查。

## 编辑已有稿件

直接用[稿件编辑方法](references/prose-editing.md)。通读后独立判断语言与结构。语言普遍难懂时先提取不沿用原句的提纲，再判断结构。按授权与判断选择局部润色、表达重写、结构改写或全面改写。把原文中为核心概念取的名称直接带入初稿，让读者通过解释理解原名。反复出现的表达缺陷也要改。逐段润色并对照原稿，按委托交还整稿或选段。技术文章补查[论证与因果](references/document-writing.md#技术文章的论证检查)。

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
