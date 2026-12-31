# 子组织的文档操作符

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_sub_org_is_isnot_v2-zh-cn.png" alt="子组织的文档操作符, 版本 2" width="634"><figcaption><p>版本 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org/v1/zh.mp4" %}

**视频:** 卡片: 文档属于某个子组织 · 0:35 · [字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org/v1/zh.vtt)

<details>

<summary>文字稿</summary>

**文档属于某个子组织** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org/v1/zh.mp4#t=0.25)

文件属于下属组织卡检查文档属于哪个子组织。选择是或不是，然后选择子组织，例如 Munich plant。

**恰好一个子组织** · [0:15](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org/v1/zh.mp4#t=15.183)

卡片只比较这一个子组织。如果文档没有子组织，卡片会走它的错误路径。要一次检查多个子组织，请使用以下任一子组织卡。

**示例：一个工厂的发票** · [0:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-sub-org/v1/zh.mp4#t=26.416)

例如，Munich plant 的发票交给慕尼黑的会计团队。其他子组织的文档不会到达这一步。

</details>

## 目的：

此工作流卡片用于评估文档是否属于特定子组织。根据评估结果，工作流可以继续，也可以根据文档是否关联到指定子组织触发不同的操作。

## 卡片组件：

1. **操作符**
   * **描述：** 定义文档是否必须属于指定子组织。
   * **选项：**
     * **是：** 条件为真时，文档必须属于指定子组织。
     * **不是：** 条件为真时，文档不得属于指定子组织。
2. **子组织**
   * **描述：** 指定用于与文档进行比较的子组织。
   * **详细信息：** 此处应填写子组织标识符。系统会检查文档是否属于指定子组织。

## 功能：

* **条件评估：** 系统会评估文档是否属于指定子组织，并将文档的子组织与用户提供的子组织进行比较。
* **执行操作：**
  * **条件为真：**\
    如果文档属于指定子组织，工作流将沿着真条件继续。这可能会触发后续操作，例如将文档路由到特定部门、应用针对该子组织的规则，或启用适用于该子组织的功能。
  * **条件为假：**\
    如果文档不属于指定子组织，工作流将沿着假条件继续。这样可以执行其他操作，例如发送通知、停止工作流，或应用子组织范围之外的通用规则。

## 设置和配置：

* 用户通过选择保存子组织的文档字段，并指定要检查的子组织来配置此卡片。然后从下拉列表中选择操作符，以定义文档是否必须属于该子组织。最后，用户设置继续条件（真或假），以决定工作流的下一步。

## 结论：

**子组织的文档操作符**工作流卡片仅对属于特定子组织的文档执行操作。因此，各工厂或各法律实体不同的规则可以放在同一个工作流中。

<!-- workflow-card-practical-example-20261021 -->

## 实际例子

**何时使用：** 路由属于一个业务部门的文档。

**配置：** 选择子组织`Demo North` 和等于运算符。

**预期结果及反例：**`Demo North`中的文档通过。 `Demo South` 中的文档失败。

这是说明性配置和预期结果。使用测试组织中配置的字段、用户和组；这并不是说这个例子已经被执行了。

**相关指南** · [理解并配置工作流卡片](../../../workflow-learning-path/card-reference-standard.md) · [工作流日志](../../../workflow-logs.md)
