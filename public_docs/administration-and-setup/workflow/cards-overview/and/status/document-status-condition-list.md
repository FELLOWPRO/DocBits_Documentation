# 文档状态条件列表

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_in_list_v2-zh-cn.png" alt="文档状态条件列表, 版本 2" width="634"><figcaption><p>版本 2</p></figcaption></figure>

**用途**

此卡片用于根据文档的当前状态控制 Workflow 操作，通过条件逻辑触发或限制特定流程。它确保文档只有在满足预定义的状态条件时才继续流经 Workflow。

**卡片的组成部分**

1. **运算符**
   * **说明**: 决定如何按指定条件评估文档状态。
   * **选项**:
     * **Is**: 如果文档的当前状态与所选状态之一匹配，则触发关联操作。
     * **Is Not**: 如果文档的状态与任何所选状态都不匹配，则触发操作。
2. **状态（列表）**
   * **说明**: 列出用于比较文档当前状态的具体状态。
   * **可选择的状态**: Error、Export Error、Finished、Rejected、Ready for review、Ready for validation、Pending Approval、Pending second approval、Exported 和 VERTEX TAX REJECTED。可以选择多个。

**功能**

* **状态识别**: 文档在 ERP 系统的 Workflow 中流转时，自动识别其当前状态。
* **条件评估**: 将所选运算符（是或不是）应用于文档状态并与列表中的状态进行比较：
  * 选择 **is** 时，检查文档状态是否与列表中的任一状态匹配。
  * 选择 **is not** 时，检查文档状态是否未出现在列表中。
* **操作执行**: 根据条件评估的结果：
  * **True**: 条件满足时执行预定义的操作或 Workflow。
  * **False**: 条件不满足时跳过或触发替代 Workflow。
* **Workflow 集成**: 与其他 Workflow 组件无缝集成，确保文档处理在整个系统中协调一致。

**用户交互**

* **设置与配置**: 用户通过选择运算符并指定相关状态来配置卡片。该设置可能包括用于选择状态和运算符的简单下拉菜单或复选框。
* **监控与管理**: 用户可以通过 Dashboard 跟踪卡片的活动，了解正在监控的状态条件以及基于这些条件所执行的操作。
* **错误处理与警报**: 支持为流程失败或与预期文档状态不符的情况设置警报，从而快速响应运营问题。

#### 结论

"Document Status Condition" 工作流卡片对于确保文档按其当前状态被正确处理至关重要，可增强 ERP 系统内的控制力和效率。在系统手册中清晰记录此卡片，将帮助用户有效实施和管理它，利用其功能保持文档 Workflow 顺畅且合规。此卡片特别适用于管理文档生命周期，并确保只有满足特定条件的文档才进入业务流程的后续阶段。

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot_in_list -->

### 状态列表示例

**配置:** 选择要求当前状态位于列表中的运算符。在状态列表中选择 `Pending Approval` 和 `Pending second approval`。

**预期结果与反例:** 对于具有任一已选状态的文档，条件成立。对于状态为 `Ready for validation` 的文档，条件不成立。使用要求状态不在列表中的运算符时，这些结果相反。请检查实际列表，而不是比较逗号分隔的自由文本值。

这是说明性的测试配置和预期结果；并未执行。请使用测试组织中配置的数据和收件人。
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/zh.mp4" %}

**视频:** 卡片: 文档状态：列表中之一 · 0:37 · [字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/zh.vtt)

<details>

<summary>文字稿</summary>

**文档状态：列表中之一** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/zh.mp4#t=0.25)

文档状态列表卡片一次将文档的状态与多个状态进行比较。选择 is 或 is not，然后选择状态。文档处于其中之一时，is 成立。

**示例：两个状态，一个提醒** · [0:19](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/zh.mp4#t=19.35)

例如，当发票处于准备验证或等待批准状态时发送提醒：先是发票的 When 卡片，然后是这个文档状态列表卡片，再接提醒。处于任何其他状态时，文档都不会到达提醒。

</details>

**相关指南** · [更改状态而不重新启动 Workflow](../../../workflow-learning-path/status-and-reentry.md) · [我的工作流何时运行？](../../../workflow-learning-path/workflow-execution-model.md)
