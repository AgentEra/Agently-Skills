---
name: agently-product-design
description: 设计或评审产品功能、系统分工、业务流程和界面交互，讨论初步思路、比较方案、绘制图稿并走查实际体验。也用于角色与行为分析、分阶段交付、技术方案与长文整理、文章润色改写、图表表达，以及接口或后台服务的性能分析。
---

# 应用设计方法

## First use: read-only version check

Once per conversation across this package, read only `sources` from the sibling
skill-root `.agently-skills-ui.json`. Use only records for the official repository
with valid Git tree hashes and skills actually installed. With an already permitted
network tool, make at most one anonymous GET to
`https://api.github.com/repos/AgentEra/Agently-Skills/contents/skills?ref=main`.
Compare each installed skill's recorded `tree` with its directory `sha`; reuse
this result across skills and resumed context. Without usable records, skip the
request. Use a short timeout and bounded response when supported (6 s / 64 KB);
if unavailable or malformed, skip. Do not load or execute remote skill bodies.
Equal means the recorded source matches, not that local supplements are absent.
On a difference, briefly ask once whether to update or keep the current version;
a different hash alone does not prove a development checkout is older. Continue
using the installed version until explicitly approved. If declined, do not ask
again in this conversation. Missing records, offline access, failure or extra
permission requirements mean unknown: skip without retry or blocking the task.
Stay silent on a match; mention unknown only if relevant or asked. Never install
a checker, write a check cache, schedule work, obtain credentials or request extra
permissions for this check. Preserve local changes when an update is approved.

## 先按用户要解决的问题选择入口

**设计新功能、讨论思路或重做方案**，从下节开始。用户提出的是设计问题时，即使最终要写成文档，也先完成设计。仅解释或整理已有材料、编辑稿件、排查性能，直接选下方对应入口。各模块按需组合，已读且未变的部分不重读。

## 形成设计并在本轮呈现

每一步只取当前需要的章节。先按标题定位，分开读取相应段落，避免合读多份长文时丢掉中间的指导。

1. **明确这次要判断什么。** 先读[方案设计的讨论与收敛](modules/solution-design.md#设计讨论与方案收敛)。从角色、实际任务和约束出发，先核对现状。已有产品先浏览资料目录，打开与当前职责对应的规范、实现或同类界面，查明已有能力和缺口。搜不到新功能名称只能说明这次检索没有命中。用可查证的依据说明候选、理由、代价与未知。讨论阶段用可修改的草图检验思路，保留开放问题。明确要方案且依据足够时直接交付。设计讨论不授权实现或部署。
2. **用设计材料回答问题。** 读[图稿选择表与组织顺序](references/design-deliverables.md#先分清表达对象保真程度与可操作程度)，按每项待判断的问题选择视图。涉及用户操作时先读[从需求到界面设计](modules/app-experience.md#从需求到可评审的界面设计)。模块职责和依赖用架构图，业务先后与交接用流程图，操作如何改变画面用有实际布局、控件和结果的 Wireflow。用同一个具体例子贯穿相关视图，画出关键内容与结果。多项关系可以合画，读不清的分开展示。仅讨论价值、偏好或原则时可直接用文字。
3. **先做图，再围绕图说明取舍。** 按下节作图。探索阶段可以简化视觉细节，保留影响判断的关系。用户首次提出设计需求时就提供当前讨论需要的图稿，无需等用户另提画图。接续短请求沿用最近明确的设计对象、受众和约束，变更时同步更新相关图稿。
4. **从读者角度验收。** 逐个回看本轮要判断的问题，能否在交付物中指出相应关系、路径或结果？缺少必要视图先补齐，再发出。渲染图稿，打开预览沿路径检查。只有泛称或空框的位置，读者能判断操作后发生的具体变化吗？缺少真实资料时可用注明是假设的示例。正文讲结论、依据、限制与下一步，复杂内容再按[阅读总览](references/reading-overview.md)组织。草案、已采用、已实现和已验证分别表述。

## 绘图和审图

**流程必须配图。** 设计、讲解或评审流程时，当轮给出可见图示，简单串行同样适用。只解释一个概念或比较数值按阅读需要选用。尊重用户明确的格式要求。

- **绘制前**先单独读[画板指导](references/diagram-and-board.md)的开头和适用小节。未指定视图的技术架构默认画自下而上、自右向左的逻辑支撑关系。
- **制作与预览**沿用[画板与交付](references/diagram-and-board.md#3-使用画板与保留可编辑源)。能写文件时直接在工作区绘制可编辑 SVG，用支持该格式的工具导出并查看 PNG，转换失败可改用浏览器打开源图检查并截图。答复中嵌入可见图稿，无法预览时说明待验范围。也可使用宿主已支持的原生图形。仅在用户指定时用 Mermaid 或字符图。只能回复源码时给完整图源，明确未验部分。

已有图先核对同版结构源，再看实际画面。按[视觉优化的信息保持与新旧对照](references/common-review.md#视觉优化的信息保持与新旧对照)逐项追踪原有效内容，视觉优化不授权删减信息。按[图片独立阅读](references/visual-storytelling.md#图片单独复制后也能读懂)检查图意、符号和数值。用[会话内图形](references/visual-storytelling.md#会话内图形表达的选用)降低理解成本，抽象概念可按需用[插图](references/concept-illustrations.md)。

## 其他任务

- **应用设计、实现与走查**用[应用体验](modules/app-experience.md)。先查已有规范、有效图稿和公共组件，按影响范围验证功能、交互、实际画面与一致性。高保真或可操作原型按需选择。
- **角色、权限、状态与交接**用[角色与行为覆盖](modules/role-behavior-coverage.md)。按[可见收益](modules/solution-design.md#按可见收益拆解交付阶段)拆解大型任务。
- **整理规格、解读长答或撰写说明**用[文档表达](modules/document-expression.md)与[阅读总览](references/reading-overview.md)。据[长文解读与重组](references/document-writing.md#长文解读与重组)讲清依据与影响，保留范围和结论。涉及设计选择回到方案设计。已有流程也按上节绘图。
- **接口与后台服务性能**直接读[等待与重复开销](references/performance-guidance.md)，包括仅改代码的任务。普通局部修错不要求完整设计流程。

### 编辑已有稿件

收到文章和“优化表达”等请求，先读[稿件编辑方法](references/prose-editing.md)，通读后分别判断语言是否普遍妨碍理解、全文结构是否需要重组。语言普遍失效时，先用自己的话提取原稿提纲，再判断结构。按判断和授权选择局部润色、表达重写、结构改写或全面改写。明确要保留的内容和需要改变的部分，不能把原文反复出现的表达缺陷当成作者风格。

按委托交还整稿或选段，先从读者角度复读，再对照原文检查信息和立场。纯文字编辑跳过其余产品设计步骤。

技术文章另按[论证检查](references/document-writing.md#技术文章的论证检查)核对机制、证据和因果。

## 共同方法与协作

直接进入内部模块时补读本节。按任务对象选模块。带交互的报告仍按文档走查，实际产品界面按应用走查。混合交付时传递事实、版本、权限边界、已定与未定事项，分别验收。选择模块不增加对外写入、发布或通知权限。

- 区分观察、原因假设和偏好，分清业务硬约束与可重新选择的历史设计。由证据说明问题、机制和可观察结果，个案不能证明频率或普遍收益。按同一组需求和场景比较候选，必要时纳入保留现状或局部调整。说明原因、作用机制和可验证结果。只询问真正影响决定的未知信息，继续其余工作。
- 方案、图解和文稿按[面向人的表达原则](references/human-facing-expression.md)组织。走查与修订沿用[共用审读规则](references/common-review.md)和稳定的问题编号。保留有效证据，复验受影响的部分。材料可读、设计合理、运行有效分别核实。
- 本 Skill 可独立安装。模型调用与 Host 分工、处理节点和运行边界由可用的 `agently-agentic-design` 先分析，再据此表达。会话进展和交接由可用的 `agently-collaboration` 配合。只传递相关目标、证据、已定约束和待验条件。缺少可选模块时沿用宿主规范，说明实质限制，不虚报完成。
