# 设置为

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_set_field_to_text_v2-zh-cn.png" alt="设置为, 版本 2" width="634"><figcaption><p>版本 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/zh.mp4" %}

**视频:** 卡片: 将字段设置为文本 · 0:33 · [字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/zh.vtt)

<details>

<summary>文字稿</summary>

**将字段设置为文本** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/zh.mp4#t=0.25)

将字段设置为文本卡把一段文本写入文档的字段。选择字段，例如笔记，然后输入文本。

**文本替换旧值** · [0:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/zh.mp4#t=14.883)

文本会替换字段原来的内容，文档随之保存。如果文档无法保存，卡片会走它的错误路径。

**示例：笔记中写明原因** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-set-field-text/v1/zh.mp4#t=23.883)

例如，单价检查失败时，卡片把“请检查单价”写入笔记。验证人员一眼就能看出文档为何停下。

</details>

## **用途：**

此工作流卡片用于根据 **“当”** 和 **“且”** 中定义的条件，将文档中的指定字段自动设置为预定义的文本值。满足特定条件时，它可以确保字段填入一致的值，从而简化数据录入。

## **卡片组件：**

1. **字段名称**
   * **说明**：指定要更新为文本值的字段。
   * **详情**：如果满足 **“当”** 和 **“且”** 中的条件，所选字段将更新为指定的文本值。
2. **文本**
   * **说明**：定义条件判断为真时要设置到目标字段中的文本值。
   * **详情**：这可以是用户希望写入字段的自定义消息、状态或预定义值。文本应符合字段预期的输入格式（例如字母数字、日期或其他类型的文本信息）。

## **功能：**

* **条件评估**：系统会评估 **“当”** 和 **“且”** 中的条件：
  * 如果**两个条件都为真**，则执行 **“然后部分”** 中定义的操作。具体来说，目标字段（字段名称）将填入指定文本。
  * 如果 **“当”** 或 **“还有”** 部分任一条件为假，则不执行任何操作，字段保持不变。任一条件为假时，系统将完全跳过 **然后部分** 中的操作。
* **执行操作**：如果满足 **“当”** 和 **“且”** 中的两个条件，系统会自动将选定的文本值填入指定字段。如果不满足条件，则不会更改字段。

## **设置和配置：**

设置此卡片：

1. **选择字段**（字段名称），即要更新为文本值的字段。文档中的可用字段会列出供用户选择。
2. **指定文本值**，即条件为真时要写入目标字段的值。
3. 只有在 **“当”** 和 **“且”** 中的条件评估结果都为真时，才会执行此操作。

## **结论：**

**“将字段设置为文本”** 工作流卡片提供了一种简便方式，可根据预定义条件自动将文本值填入特定文档字段。这可以减少手动数据录入，确保文档处理的一致性，是自动化工作流和提高效率的实用工具。

<!-- workflow-card-practical-example-20261021 -->

## 实际例子

**何时使用：** 将路由结果写入文档字段。

**配置：**选择文本字段`routing_result`并将文本设置为`manual review`。

**预期结果及反例：** 该字段恰好包含`manual review`。随后的等于条件可以使用该值；它是一个文档字段而不是一个组织变量。

这是说明性配置和预期结果。使用测试组织中配置的字段、用户和组；这并不是说这个例子已经被执行了。

**相关指南** · [选择 Field is、Docfield is 或 Compare two Fields](../../../workflow-learning-path/field-conditions.md) · [理解并配置工作流卡片](../../../workflow-learning-path/card-reference-standard.md)
