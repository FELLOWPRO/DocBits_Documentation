# 文档状态条件列表

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_in_list_v2-zh-cn.png" alt="文档状态条件列表, 版本 2" width="634"><figcaption><p>版本 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/zh.mp4" %}

**视频:** 卡片: 文档状态：列表中之一 · 0:31 · [字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/zh.vtt)

<details>

<summary>文字稿</summary>

**文档状态：列表中之一** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/zh.mp4#t=0.25)

文档状态列表卡一次把文档的状态与多个状态进行比较。选择是或不是，然后选择这些状态。文档处于其中之一时，是成立。

**示例：两个状态，一个提醒** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/zh.mp4#t=17.383)

例如，发票处于待验证或待批准状态时发送提醒：先是发票的当卡，然后是这个文档状态列表卡，再接提醒。处于任何其他状态时，文档都不会到达提醒。

</details>

## 何时使用

当多个单据状态都应满足同一个附加条件时，使用此卡片。例如，在第一轮审批或第二轮审批期间继续执行同一项后续操作。卡片检查单据的当前状态是否属于所选列表；它不会更改单据状态。工作流的触发器和后续操作需分别配置。

**位置：** 标准工作流 → 附加条件（AND）→ 状态 → 状态列表卡片。

## 配置（版本 2）

| 设置 | 视频中的配置 |
| --- | --- |
| 运算符 | **是** — 当前状态属于所选列表 |
| 状态列表 | 待批准（`validated_pending_approval`）和等待第二次批准（`approved_pending_second_approval`） |

**可选状态：** 错误、导出错误、已完成、被拒绝、准备审核、准备验证、待批准、等待第二次批准、已导出和顶点税被拒绝。可以选择多个。

选择列表成员比较的运算符，再在多选列表中选择两个审批状态。关闭列表后，确认卡片显示了两个选项。一张单据只需处于其中任意一个状态，无需同时具有两个状态。

**当前界面用语：** 录制版本中显示“是 位于”。这里表示“当前状态属于以下任一所选状态”，与空间位置无关。这一界面译文尚待改进；视频保留实际界面。

选择 **不是** 时，条件在当前状态不属于列表时成立。状态列表应通过实际多选控件配置。

<!-- workflow-card-practical-example-20261021 -->
<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot_in_list -->

## 实用示例

将第一轮审批和第二轮审批合并为一个条件。对于视频中的 **是** 和上述两个状态：

| 单据的当前状态 | 预期结果 |
| --- | --- |
| 待批准（`validated_pending_approval`） | 条件成立 |
| 等待第二次批准（`approved_pending_second_approval`） | 条件成立 |
| 已导出（`exported`） | 条件不成立 |

这些是示例的预期结果。**不是** 会反转上述成员匹配结果。单据缺少状态时，版本 2 返回 `NOT_FOUND_IN_DOCUMENT`，而不是正常的“条件不成立”；卡片缺少状态列表配置时返回 `MISSING_VARIABLE`。

## 管理员示例视频

视频介绍何时使用此卡片、如何找到并选择两个审批状态，以及如何检查最终配置。管理员、办公室和配音均为合成内容；操作演示使用测试账号中的真实 DocBits 界面。结果示例为说明性预期结果。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-document-status-list-admin/v1/zh.mp4" %}

[打开带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-document-status-list-admin/v1/zh-theme-v4.html)

[阅读文字稿](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-document-status-list-admin/v1/zh.txt)

**相关指南** · [更改状态而不重新启动 Workflow](../../../workflow-learning-path/status-and-reentry.md) · [我的工作流何时运行？](../../../workflow-learning-path/workflow-execution-model.md)
