# 子组织的文档操作符（其中之一）

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_sub_org_is_isnot_in_list_v2-zh-cn.png" alt="子组织的文档操作符（其中之一）, 版本 2" width="634"><figcaption><p>版本 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org-list/v1/zh.mp4" %}

**视频:** 卡片: 文档属于多个子组织之一 · 0:34 · [字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org-list/v1/zh.vtt)

<details>

<summary>文字稿</summary>

**文档属于多个子组织之一** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org-list/v1/zh.mp4#t=0.25)

以下任一子组织卡把文档与子组织列表比较。选择是或不是，再选一个或多个子组织，例如 Hamburg plant 和 Munich plant。

**列表中之一** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org-list/v1/zh.mp4#t=16.65)

文档属于所选子组织之一时，是成立；一个都不属于时，不是成立。如果文档没有子组织，卡片会走它的错误路径。

**示例：两个工厂的发票** · [0:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org-list/v1/zh.mp4#t=26.383)

例如，两个德国工厂的发票交给德国的会计团队。Vienna office 的文档不会到达这一步。

</details>

## 目的：

此工作流卡片用于检查文档是否属于多个子组织中的一个。它不是将文档与单个子组织进行比较，而是与一个列表进行比较，因此一张卡片即可覆盖一组需要以相同方式处理的子组织。工作流会根据结果沿着真条件或假条件继续。

如需与单个子组织进行比较，可以使用卡片 **子组织的文档操作符**。

## 卡片组件：

1. **操作符**
   * **描述：** 定义文档应属于所列子组织之一，还是不属于其中任何一个。
   * **选项：**
     * **是：** 如果文档的子组织是所列子组织之一，则条件为真。
     * **不是：** 如果文档的子组织不在列表中，则条件为真。
2. **子组织**
   * **描述：** 与文档进行比较的子组织列表。
   * **详细信息：** 可以选择组织中的一个或多个子组织。系统比较的是文档所分配到的子组织。

## 功能：

* **条件评估：** 系统读取文档的子组织，并检查它是否是卡片上所选子组织之一。
* **执行操作：**
  * **条件为真：**\
    选择 **是** 时，文档的子组织在列表中；选择 **不是** 时，它不在列表中。工作流将沿着真条件继续，例如将文档转给负责这些子组织的团队，或应用仅适用于这些子组织的规则。
  * **条件为假：**\
    如果条件不满足，工作流将沿着假条件继续，例如应用通用规则或将文档转到其他地方。
* **缺少数据：** 如果文档未分配到任何子组织，或卡片上未选择任何子组织，卡片不会评估条件。它会在工作流日志中报告缺少的数据，而不是沿着假条件继续。

## 设置和配置：

* 可以从 **文档** 类别中添加卡片，然后选择操作符（**是** 或 **不是**），并在 **子组织** 字段中选择要检查的子组织。最后设置继续条件（真或假），以决定工作流的下一步。

## 结论：

“子组织的文档操作符（其中之一）”工作流卡片让一个条件即可同时覆盖多个子组织。当多个子组织共享相同的处理规则时，这能让工作流保持简洁，并确保文档在正确的组织上下文中得到处理。

**相关指南** · [理解并配置工作流卡片](../../../workflow-learning-path/card-reference-standard.md) · [工作流日志](../../../workflow-logs.md)
