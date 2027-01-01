# 将状态更改为

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v1.png" alt="Workflow card Status: Change Status to Status, version 1" width="634"><figcaption><p>版本 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v2.png" alt="Workflow card Status: Change Status to Status, version 2" width="634"><figcaption><p>版本 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v3.png" alt="Workflow card Status: Change Status to Status, trigger Workflows, version 3" width="634"><figcaption><p>版本 3</p></figcaption></figure>

## 用途

**Change Status to** 卡片将文档设置为新状态，例如将其送往审批或将其标记为已拒绝。你可以在 workflow designer 的 **Then → Status** 下找到它。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.mp4" %}

**视频：** 更改状态卡片与循环防护 · 0:44 · [字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.vtt)

<details>

<summary>文字稿</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.mp4#t=0.25)

Change status 卡片将文档设置为新状态，例如 Rejected。

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.mp4#t=10.116)

Trigger workflows 决定接下来会发生什么。当它开启且新状态是会启动 workflow 的状态（例如 Ready for validation）时，workflow 会为这个文档再次运行。

**关闭：不循环** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.mp4#t=23.05)

如果某个 workflow 设置的状态会再次启动同一个 workflow，它就可能循环运行。当该状态更改不应启动任何 workflow 时，请关闭 Trigger workflows。

**示例：拒绝，不重新启动** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/zh.mp4#t=35.416)

例如：某项检查失败，此卡片将状态设置为 Rejected 并关闭 Trigger workflows，因此不会重新启动任何东西。

</details>

## 设置

### Status

文档将获得的状态。你可以选择：

| Status | 含义 |
| --- | --- |
| **Error** | 文档被标记为存在错误。 |
| **Rejected** | 文档被拒绝。 |
| **Ready for validation** | 文档等待用户在 validation 中检查。 |
| **Pending Approval** | 文档等待审批。 |
| **Pending second approval** | 文档等待第二次审批。 |
| **Archived** | 文档被移动到归档。当它被恢复时，会重新获得之前的状态。 |
| **Finished** | 文档处理完成。 |
| **Exported** | 文档已导出但仍保持打开，例如以便它仍能被送回审批。 |

设置状态并不会执行其背后的步骤。例如，**Pending second approval** 并不意味着有人已经给出了第一次审批。

### Trigger Workflows (仅版本 3)

决定该状态更改是否可以启动 workflow。

* **false：** 此次状态更改不会启动任何 workflow。除非另一个 workflow 应以新状态继续处理该文档，否则请使用此选项。
* **true：** DocBits 会启动其条件与新状态下文档匹配的 workflow。它们在当前 workflow 结束后启动。该卡片不会等待它们，也不会显示它们是否成功；请查看 workflow logs。

请始终选择一个值。使用 **true** 时，请确保包含此卡片的 workflow 本身不匹配新状态，否则它会运行第二次。参见 [不重启 workflow 的情况下更改状态](../../../workflow-learning-path/status-and-reentry.md)。

## 卡片版本

| 版本 | 设置 | 更改后是否启动 workflow |
| --- | --- | --- |
| **1** | Status | 是，总是启动 |
| **2** | Status | 是，总是启动 |
| **3** | Status, Trigger Workflows | 仅当 **Trigger Workflows** = **true** 时 |

版本 1 和 2 的工作方式相同。版本 3 增加了 **Trigger Workflows**，因此你可以决定新状态是否启动其他 workflow。新的 workflow 请使用版本 3。如果把现有卡片从版本 3 切换回较旧的版本，**Trigger Workflows** 不再适用，每次状态更改都可能再次启动 workflow。

## 注意事项

* **相同状态，没有影响。** 如果文档已经具有所选状态，则不会发生任何变化，也不会启动任何 workflow。
* **Archived 从不启动 workflow**，在任何版本中都是如此。
* **Webhooks 不受影响。** 无论为 **Trigger Workflows** 选择什么，文档状态更改的 Webhooks 都会发送。
* **更改可能被拒绝。** 如果你的组织锁定了已完成的文档，**Finished** 文档只能移至 **Archived** 或 **Error**。其他任何更改都会被拒绝，状态保持原样，workflow log 会显示错误。
* **测试只是模拟。** 在 workflow designer 的卡片测试或 Advanced Test 中，后续卡片会看到新状态，但状态不会被保存，也不会启动任何 workflow。

## 示例

**目标：** 在检查之后，将发票发送至审批。

1. 条件：**Document type** 为 _Invoice_ 且 **Document status** **Is** **Ready for validation**。
2. **Change Status to** (版本 3)：**Status** = **Pending Approval**，**Trigger Workflows** = **false**。

**结果：** 发票移至 **Pending Approval** 并等待审批。此次更改不会启动其他 workflow，并且由于文档不再是 **Ready for validation**，此 workflow 不会再次运行。
