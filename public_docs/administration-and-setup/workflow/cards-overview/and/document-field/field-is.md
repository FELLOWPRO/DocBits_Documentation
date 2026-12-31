# 检查文档字段是否存在及是否有值

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_docfield_status_v1-zh-cn.png" alt="检查文档字段是否存在及是否有值, 版本 1" width="634"><figcaption><p>版本 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_docfield_status_v2-zh-cn.png" alt="检查文档字段是否存在及是否有值, 版本 2" width="634"><figcaption><p>版本 2</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/zh.mp4" %}

**视频:** 卡片: 字段是否为空 · 0:42 · [字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/zh.vtt)

<details>

<summary>文字稿</summary>

**字段是否为空** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/zh.mp4#t=0.25)

字段是卡片检查文档的某个字段是否为空。选择字段，例如采购订单，以及状态：为空或不在文档中，或者在文档中且非空。

**缺失也算作空** · [0:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/zh.mp4#t=18.716)

字段没有值、只有空格、复选框未勾选或列表为空时，都算作空。不在文档中的字段也算作空。状态符合时，卡片为真；否则为假。

**示例：没有采购订单** · [0:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-docfield-status/v1/zh.mp4#t=31.716)

例如，没有采购订单的发票会交给负责无订单发票的审批人。有采购订单的发票走另一条路径，例如订单匹配。

</details>

## 何时使用

使用此卡片检查文档字段是否为空或不存在。例如，发票缺少发票号码，需要进一步检查。此卡片是一项条件；后续操作需要另行配置。

**位置：** 标准工作流 → 附加条件（AND）→ 文档字段。

## 配置 — 版本 2

| 设置 | 示例值 |
| --- | --- |
| 字段 | `invoice_id` — 发票号码 |
| 字段状态 | 为空或不存在（`field_empty`） |

请选择组织中实际配置的字段。`field_not_empty` 选项检查字段是否包含值。

<!-- workflow-card-practical-example-20261021 -->

## 实际示例

| 示例值 | `field_empty` 的预期结果 |
| --- | --- |
| 字段为空或不存在 | 条件成立 |
| `DEMO-001` | 条件不成立 |
| 号码已填写但不正确 | 条件不成立 — 字段仍然包含值 |

这些示例展示预期结果。如需验证号码本身是否正确，请另加适合内容的条件；此卡片检查字段状态。版本 2 会先去除文本开头和结尾的空白，再判断字段是否为空。

## 管理员示例视频

视频展示在工作流构建器中哪里可以找到此卡片，以及它如何识别缺少发票号码的文档。管理员、办公室和配音均为合成内容；操作演示使用测试账号中的真实 DocBits 界面。示例展示预期结果。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/zh.mp4" %}

[打开带中文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/zh-theme-v4.html)

[阅读文字稿](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-field-status-admin/v1/zh.txt)

**相关指南** · [选择 Field is、Docfield is 或 Compare two Fields](../../../workflow-learning-path/field-conditions.md) · [理解并配置工作流卡片](../../../workflow-learning-path/card-reference-standard.md)
