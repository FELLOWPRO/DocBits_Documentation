---
description: Learning path from beginner to expert
---

# 从入门到专家的学习路径

七个级别带您从第一次查看工作流设计器，走到能够独立修改一个正在运行的工作流。每个级别都说明一个目标、您在自己测试组织中执行的步骤，以及一个可以检查的结果。请按顺序完成，并亲自搭建每个练习：每一级都建立在前一级所做配置的基础之上。

1. [入门与执行模型](./#level-1)
2. [您的第一条规则](./#level-2)
3. [字段、类型与边界](./#level-3)
4. [业务规则与审批](./#level-4)
5. [高级控制流与子工作流](./#level-5)
6. [计算、集成与导出](./#level-6)
7. [变更管理与专家运维](./#level-7)

## 开始之前

* 一个您自己的测试组织，其中有一张合成发票。切勿在客户文档上练习。
* 您的角色、Workflow 许可证和 Advanced 授权，在第 1 级之前检查。
* 您导入的练习在测试完成前保持禁用状态。
* 完整的 JSON 数据属于 **Advanced Test → Custom Data**。
* 真实的审批和集成需要单独的测试用户和目标；设计器中的测试不能替代它们。

## 1. 入门与执行模型 <a href="#level-1" id="level-1"></a>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-01-admin/v1/zh.mp4" %}

[观看带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=docs-workflow-learning-step-01-admin) · [下载字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-01-admin/v1/zh.vtt)。

**目标：** 了解什么会启动工作流，以及测试结果能说明什么、不能说明什么。

1. 检查组织、您的访问权限、Workflow 模块和 Advanced 授权。
2. 用自己的话说明 When–And–Then，然后解释线性规则在何处结束，以及 Advanced 图如何改为沿着已连接的输出继续执行。
3. 区分设计器中看起来相似的四个概念：文档类型过滤器、执行事件、保存和激活。

**完成标准：** 您能说明一条规则在什么情况下才会被考虑，以及哪项证据能区分模拟与在真实文档上的运行。

**详情：** [工作流何时运行？](workflow-execution-model.md) · [修改状态而不重新启动工作流](status-and-reentry.md)

## 2. 您的第一条规则 <a href="#level-2" id="level-2"></a>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-02-admin/v1/zh.mp4" %}

[观看带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=docs-workflow-learning-step-02-admin) · [下载字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-02-admin/v1/zh.vtt)。

**目标：** 在不触碰任何文档的情况下，让一条规则从设计器走到可检查的结果。

1. 在 Advanced Builder 中构建：When Invoice → And invoice\_id = WF-TRAINING-001 → And total\_amount > 1000 → Then wf\_training\_route = REVIEW。这种规模的线性规则不需要控制节点。
2. 保存它，然后打开规则列表并确认它仍处于禁用状态，因为保存新规则可能已经将其启用。Advanced Test 是单独的执行界面：它评估设计器中的图，而不是已启用的规则。
3. 用完整数据对 999、1000 和 1000.01 运行 Advanced Test。写下每种情况的字段类型、运算符和所选输出，然后增加一个金额完全缺失的用例。

**完成标准：** 只有 1000.01 会到达 REVIEW，缺少金额会以错误结束而不是成为普通的低于限额结果，并且完成时规则已再次关闭。

**详情：** [高级案例研究：发票路由](advanced-workflow-case-study.md) · [工作流培训套件](workflow-training-kit.md)

## 3. 字段、类型与边界 <a href="#level-3" id="level-3"></a>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-03-admin/v1/zh.mp4" %}

[观看带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=docs-workflow-learning-step-03-admin) · [下载字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-03-admin/v1/zh.vtt)。

**目标：** 在相信条件返回的结果之前，了解它究竟比较了什么。

1. 针对缺失字段、`null`、空文本、空白、`false`、`0`、`"0"` 和 `"false"` 测试空值检查，并记录其中哪些算作空。
2. 用两种方式计算同样的 2 percent 容差：一次以 PO 为参考（PO 100，文档 102.02），一次以文档为参考。
3. 在 PO 卡片上切换 Any 和 All，并统计实际比较了多少行。

**完成标准：** 您能从值、类型、参考和可用数据解释 true、false 和 error。在 PO 卡片的 version 5 中，没有可比较行的文档是数据错误，而不是成功的审批。

**详情：** [选择 Field is、Docfield is 或 Compare two Fields](field-conditions.md) · [让公差和采购订单参考方向明确](tolerances-and-po.md)

## 4. 业务规则与审批 <a href="#level-4" id="level-4"></a>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-04-admin/v1/zh.mp4" %}

[观看带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=docs-workflow-learning-step-04-admin) · [下载字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-04-admin/v1/zh.vtt)。

**目标：** 通过决策表把发票交给正确的人，然后运行一个等待首位审核人的审批链。

**练习 1：带直接分配的决策表**

1. 创建一个决策表，包含两条不能同时匹配的规则：1000 及以下为审核人 A，1000 以上为审核人 B，使用 `cost_center=4711` 和 `total_amount`。
2. 在 **Decision Table has Returns** version 3 中，设置 `store_data=wf_store_data`。使用 **Assign document based on decision table** 和 `assignee_type=user` 分配文档，并使用您测试组织中真实存在的用户。
3. 测试匹配、无匹配、多重匹配和无效用户 ID 的情况，并把无匹配和分配错误路由到明确的回退处理。在文档本身上接受该分配。

**练习 2：不带直接分配的按序审批**

1. 用按序卡片创建第二条独立规则：审核人 A 的按序分配卡片在 order 10，然后审核人 B 的按序任务卡片在 order 20。本次运行中不要使用直接分配，因为经检查的收尾逻辑会在同一运行中已直接分配文档时跳过首位按序接收人。
2. 以 A 的身份审批，然后确认 B 只在 A 的决定被处理后收到文档，再以 B 的身份审批。
3. 在新的运行中以 A 的身份拒绝，确认没有发生导出，然后测试无法解析任何接收人时会发生什么。

**完成标准：** 您能区分责任人、任务、通知和真正的审批；A→审批→B→审批 按此顺序发生；A 的拒绝阻止了导出；缺少接收人不算已完成的审批。

**详情：** [追踪决策表直到分配](decision-table-routing.md) · [区分分配、任务与按序审批](assignment-task-sequential.md)

## 5. 高级控制流与子工作流 <a href="#level-5" id="level-5"></a>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-05-admin/v1/zh.mp4" %}

[观看带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=docs-workflow-learning-step-05-admin) · [下载字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-05-admin/v1/zh.vtt)。

**目标：** 正确汇合并行路径，并把工作交给另一个工作流。

1. 在确实会到达的两个检查上比较 ALL、ANY 和 OR：ALL 需要每个来源都有匹配输出，ANY 和 OR 只需要一个，而同一来源的绿色加橙色仍算一个来源。
2. 观察运行没有走的分支，如 case MERGE-04：Advanced Test 仍会评估等待中的合并，而正常运行在前驱始终未到达时会跳过它。
3. 运行 v2 案例研究的七个用例（above、below、boundary、just-above、missing、invalid-number、other-invoice），然后用 Run Workflow 调用您自己的一个未启用工作流，并打开目标自己的路径。

**完成标准：** 您能解释第 2 步中 MERGE-04 在测试与运行之间的差异、来源如何计数，以及错误传播到哪里。Run Workflow 调用返回绿色仍然需要检查目标。这里的 V2 指案例研究图的第二版：每条路由的状态卡片直接连接到共享的完成卡片，没有等待中的 OR 节点。

**详情：** [正确连接 Wait ALL、Wait ANY 和 OR](control-nodes.md) · [理解 Run Workflow、目标条件和错误](run-workflow.md) · [高级案例研究：发票路由](advanced-workflow-case-study.md)

## 6. 计算、集成与导出 <a href="#level-6" id="level-6"></a>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-06-admin/v1/zh.mp4" %}

[观看带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=docs-workflow-learning-step-06-admin) · [下载字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-06-admin/v1/zh.vtt)。

**目标：** 计算值、从外部系统获得结果，并且只在真实审批之后导出。

1. 计算一列并对整个表格做前后比较，包括正则不匹配的行和除以零的行。
2. 写下与外部系统的回写约定：哪个文档字段接收结果、由哪个卡片或扩展写入该处，以及之后如何检查已存储的值。仅 HTTP 200 不算结果。
3. 用您自己的导出配置规划审批后的导出，并记录您将在接收方检查什么。

**完成标准：** 下游字段值、接收方回执和 ERP 处理各有其证据。模拟或排队的导出不是交付。

**详情：** [计算表格列并检查正则依赖关系](table-calculations.md) · [验证 API 调用和下游响应的使用](api-response-contract.md) · [选择导出变体、待处理任务检查和最终状态](export-lifecycle.md)

## 7. 变更管理与专家运维 <a href="#level-7" id="level-7"></a>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-07-admin/v1/zh.mp4" %}

[观看带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/zh/a2f5a2bc854a48c7/index.html?v=docs-workflow-learning-step-07-admin) · [下载字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-learning-step-07-admin/v1/zh.vtt)。

**目标：** 修改一个不是您构建的工作流，并且能够撤销这次修改。

1. 在动手之前导出工作流并记下卡片版本。
2. 修改后，重复正向、反向、错误和边界用例，并再运行一次同一用例。
3. 把第一个失败追溯到一个输入和一个配置，并保留已保存的导出作为回退路径。

**完成标准：** 您能接受该变更、恢复已保存的配置，并带着证据比较一次新的文档运行。写下原因、更正以及仍然存在的限制。

**详情：** [系统地诊断工作流问题](workflow-troubleshooting.md) · [理解并配置工作流卡片](card-reference-standard.md)

## 检查您的理解

| 问题                                                           | 回答                                                                                                                   |
| -------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| Field is v2 中 false 算空吗？                                  | 是。数字 0 和文本 "false" 不算空。                                                                                     |
| 绿色的 OR 测试能保证文档运行吗？                               | 不能。在已检查的 case MERGE-04 中，测试会评估合并，而当某个前驱始终未到达时，文档运行会跳过该合并。                    |
| Run Workflow 能调用未启用的目标吗？                            | 能，对于已检查的显式调用。仍需检查目标条件和结果。                                                                     |
| HTTP 200 会自动暴露 api.response.cost\_center 吗？             | 不会。经检查的操作不提供这种自动 JSON 输出约定。                                                                       |
| 绿色测试能证明导出已收到吗？                                   | 不能。文档执行、接收方回执和 ERP 处理需要各自的证据。                                                                  |

## 记录您接受的内容

从[工作流培训套件](workflow-training-kit.md)下载 `workflow-training-kit-v2.zip`，解压并打开 `acceptance-record-template.json`。这是一份空白记录，不是用来导入的东西；同一个 ZIP 还包含各级引用的测试数据、预期结果和已保存的测试响应。

填写您测试了什么以及您如何得知：场景、配置（工作流导出哈希、卡片版本）、您的预期、您观察到的结果，以及您拥有哪类证据。把 Advanced Test 中的测试、隔离的来源检查、真实文档运行、接收方回执和 ERP 处理区分开，并把您尚未测试的步骤标记为未完成。
