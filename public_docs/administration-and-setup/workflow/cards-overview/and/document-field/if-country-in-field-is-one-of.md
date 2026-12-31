# 字段中的国家是否属于列表

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_country_in_field_is_isnot_continue_v2-zh-cn.png" alt="字段中的国家是否属于列表, 版本 2" width="634"><figcaption><p>版本 2</p></figcaption></figure>

当额外处理步骤需要适用于指定国家的文档时，可使用此条件，例如德国和法国。此卡将文档字段中的国家值与配置的国家列表进行比较。

**位置：** 标准工作流 → 附加条件（AND）→ 文档字段。后续动作在 THEN 中单独配置。

## 配置 — 版本 2

| 设置 | 值 |
| --- | --- |
| 字段 | 包含国家名称的现有文本字段 |
| 运算符 | `is` |
| 国家列表 | `Germany, France` |
| 继续值 | `true` |

<!-- workflow-card-practical-example-20261021 -->

## 实际示例

| 字段中的国家值 | 预期条件结果 |
| --- | --- |
| `Germany` | 满足 |
| `France` | 满足 |
| `United States` | 不满足 |

以代码格式显示的国家名称是本例的固定输入值。

## 限制与检查

选择 `false` 不会反转比较结果。采用此设置时，即使国家匹配，也不会产生满足条件的结果。若要检查相反条件，请选择 **Is Not** 并将继续值设为 `true`。

请单独处理缺失字段和空的国家值；这些情况可能返回数据缺失结果，而不是普通的不匹配结果。

对 2026 年十月 22 日开发版本的源代码检查表明，`DE`、`DEU` 等 ISO 输入会发生转换错误。因此，本例使用完整国家名称。请针对您安装的版本单独验证 ISO 代码的处理。

**相关指南** · [选择 Field is、Docfield is 或 Compare two Fields](../../../workflow-learning-path/field-conditions.md) · [理解并配置工作流卡片](../../../workflow-learning-path/card-reference-standard.md)
