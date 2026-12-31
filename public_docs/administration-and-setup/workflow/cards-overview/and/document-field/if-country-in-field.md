# 字段中的国家/地区

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_field_country_code_continue_v2-zh-cn.png" alt="字段中的国家/地区, 版本 2" width="634"><figcaption><p>版本 2</p></figcaption></figure>

预期用途：根据国家分组决定是否进行额外处理。以下示例描述一条判断国家是否属于欧盟的业务规则。

## 当前限制 — 源代码检查日期：2026 年 10 月 22 日

使用地区选择的原生变量类型进行本地源代码测试时，此卡在比较国家之前就会失败，并返回 `missing_variable` 或 `error`。使用完整国家名称也无法绕过此问题。尚未确认此版本在已部署的后端上能够成功执行。

**位置：** 标准工作流 → 附加条件（AND）→ 文档字段。后续动作在 THEN 中单独配置。

## 配置 — 版本 2

| 设置 | 值 |
| --- | --- |
| 字段 | 包含国家名称的现有文本字段 |
| 运算符 | `is` |
| 地区 | 欧盟（EU） |
| 继续值 | **真** |

<!-- workflow-card-practical-example-20261021 -->

## 预期示例 — 使用前先验证修复

启用此规则前，请在您安装的版本中验证修复和两个示例情况。下表描述预期业务规则，并不代表已经确认执行成功。

| 字段中的国家值 | 预期国家分组 |
| --- | --- |
| `Germany` | 欧盟内 |
| `United States` | 欧盟外 |

以代码格式显示的国家名称是本例的固定输入值。

## 限制与检查

选择 **假** 不会反转比较结果。采用此设置时，即使国家匹配，也不会产生满足条件的结果。若要检查相反条件，请选择 `isnot` 并将继续值设为 **真**。

请单独处理缺失字段和空的国家值；这些情况可能返回数据缺失结果，而不是普通的不匹配结果。

`DE`、`DEU` 等输入的 ISO 转换问题与此问题相互独立。将 ISO 代码改为完整国家名称并不能修复地区选择错误。

提供的分组（包括 EU、Schengen 和 NAFTA）来自此卡的实现。在将分组用于业务规则前，请检查您所用版本中包含的国家。

**相关指南** · [选择 Field is、Docfield is 或 Compare two Fields](../../../workflow-learning-path/field-conditions.md) · [理解并配置工作流卡片](../../../workflow-learning-path/card-reference-standard.md)
