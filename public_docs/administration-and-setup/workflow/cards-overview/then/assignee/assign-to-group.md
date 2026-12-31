# 分配至组

<figure><img src="../../../../../.gitbook/assets/workflow_card_doc_group_assign_v2-zh-cn.png" alt="分配至组, 版本 2" width="634"><figcaption><p>版本 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_doc_group_assign_v3-zh-cn.png" alt="分配至组, 版本 3" width="634"><figcaption><p>版本 3</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-group/v1/zh.mp4" %}

**视频:** 卡片: 将文档分配给组 · 0:44 · [字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-group/v1/zh.vtt)

<details>

<summary>文字稿</summary>

**将文档分配给组** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-group/v1/zh.mp4#t=0.25)

分配给组卡把文档交给一个组：选择组，例如 Accounts payable。版本三通过版本标签选择，它增加了第二个设置：是否改由决策表来选择组。

**使用决策树：优先采用决策表的组** · [0:21](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-group/v1/zh.mp4#t=21.683)

开启使用决策树后，卡片会采用 Workflow 中前面的决策表卡返回的组。如果决策表没有返回组，就由卡片上的组接收文档。版本二始终分配卡片上的组。

**示例：组来自决策表，卡片上的组作后备** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-group/v1/zh.mp4#t=35.583)

例如，决策表按供应商返回组，分配卡使用它。找不到组时，由 Accounts payable 接收发票。

</details>

## 用途：

**“Assign to Group”（分配至组）**工作流卡片可将文档分配给系统中的特定**组**，确保文档由合适的团队处理，从而简化工作流。后续版本增强了此功能，并引入决策树功能，以便动态分配组。

## 卡片组件：

1. **组**
   * **描述：**指定要分配文档的**组**。
   * **详情：**从可用**组**的下拉列表中选择。

## **版本 3 中的其他组件**

1. **决策树（仅限版本 3）**
   * **描述：**通过决策树动态确定应将文档分配到哪个**组**。
   * **选项：**
     * **真：** 启用决策树处理。
     * **假：** 禁用决策树处理。

## 功能：

* **条件评估：** 仅当 **“当”** 和 **“且”** 的评估结果均为真时，此卡片才会执行操作。
* **文档分配：**将文档分配给所选**组**。在**版本 3**中，如果启用了**决策树**，则由其动态确定目标组。

## 设置与配置：

* **选择组：**从下拉列表中选择要分配文档的**组**。
* **使用决策树（仅限版本 3）：**如果要使用**决策树**动态分配组，请启用此选项。

## 结论：

**“Assign to Group”（分配至组）**工作流卡片可自动将文档分配给预定义的**组**，加强团队协作。**版本 3**新增了根据决策树逻辑动态分配组的功能。

<!-- workflow-card-practical-example-20261021 -->

## 实际例子

**何时使用：** 将文档放入共享审阅队列中。

**配置：** 选择已配置的组`Demo Finance`。

**预期结果及反例：**文档被分配到所选组。这是文档分配，而不是创建额外任务或电子邮件的承诺。

这是说明性配置和预期结果。使用测试组织中配置的字段、用户和组；这并不是说这个例子已经被执行了。

**相关指南** · [P1：区分文档分配、任务与顺序审批](../../../workflow-learning-path/assignment-task-sequential.md) · [工作流日志](../../../workflow-logs.md)
