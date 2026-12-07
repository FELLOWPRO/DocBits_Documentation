# 示例脚本

这些示例展示了文档处理中的典型脚本任务。每个示例都包含简短说明、其适用的触发方式、完整脚本、解释以及所用函数。

{% hint style="warning" %}
**使用前请先调整。**这些示例只是起点，并非成品解决方案。字段名（例如 `supplier_id`、`purchase_order`、`net_amount`）、表格和列名、查找表、用户组、阈值、币种和税码都只是占位符，您需要将它们调整为适合您自己的文档类型和组织的内容。在为正式文档启用每个脚本之前，请先在测试组织中使用具有代表性的文档进行测试。
{% endhint %}

## 在哪里创建脚本

脚本隶属于某个文档类型。打开 **设置 → 文档类型**（**文档处理**组），在文档类型上选择 **Scripts**，然后使用 **New**。您在那里选择的**触发方式**决定脚本何时运行。请参阅[启用和管理脚本](../../script-activation-and-management.md)和[测试脚本](../../testing-scripts.md)。

## 触发方式 <a id="triggers"></a>

下面的触发方式名称就是脚本编辑器提供的名称，只有一个例外：`ON_AUTO_LOOKUP_POPULATION` 由系统在查找填充字段时启动，在编辑器中**无法选择**。示例主要使用 `AFTER_FORMATTING` 和 `ON_FIELD_CHANGE`。

| 触发方式 | 脚本何时运行 |
| --- | --- |
| `AFTER_EXTRACTION` | 在从文档中提取出值之后。 |
| `BEFORE_TRANSFORMATION`、`AFTER_TRANSFORMATION` | 在转换步骤之前或之后。 |
| `BEFORE_PO_MATCHING` | 在采购订单匹配之前。 |
| `BEFORE_VALIDATION`、`AFTER_VALIDATION` | 在验证步骤之前或之后。 |
| `BEFORE_FORMATTING`、`AFTER_FORMATTING` | 在值（日期、金额）被格式化之前或之后。`AFTER_FORMATTING` 是对刚处理完的文档进行检查和计算的常用选择；每次处理运行一次。 |
| `ON_FIELD_CHANGE` | 每当用户在验证界面中更改字段时，这样“必填条件”等规则在用户操作期间保持最新。 |
| `ON_TABLE_CHANGE` | 每当用户更改表格时。 |
| `ON_AUTO_LOOKUP_POPULATION` | 当查找自动填充字段时。在编辑器中无法选择。 |
| `ON_SAVE` | 当用户保存文档时。 |
| `APPROVAL` | 在审批步骤中。 |
| `ALL` | 在大多数触发点，并且始终在特定触发方式的脚本之后。请谨慎使用，因为这样脚本会运行得非常频繁。 |

## 按用例分类的示例

### 数据验证
- [供应商查询验证](lookup-supplier-validation.md) — 根据主数据验证供应商
- [表格金额总和验证](table-sum-validation.md) — 验证行项目合计是否与净额一致

### 自动化
- [自动采购订单匹配](auto-po-matching.md) — 启动自动采购订单匹配
- [基于条件自动导出](status-auto-export.md) — 跳过低风险发票的验证（请谨慎使用）
- [到期日计算](due-date-calculation.md) — 计算付款期限并跳过周末

### 业务规则
- [税码检测](tax-code-detection.md) — 根据文档文本和金额推导税码
- [高额发票任务](task-high-amount.md) — 为大额发票创建审批任务
- [动态必填字段](dynamic-required-fields.md) — 根据币种调整必填字段

### 全文与向量搜索
这些示例需要为您的组织启用全文搜索（请参阅[全文搜索与向量搜索函数](../fulltext-search-functions.md)）。
- [重复发票检测](duplicate-invoice-detection.md) — 查找可能重复的发票
- [相似文档检测](similar-document-detection.md) — 对高度相似的文档显示提示
- [合规文本搜索](compliance-text-search.md) — 利用归档查找此前使用过合规用语的供应商
- [ERP 供应商验证](erp-vendor-validation.md) — 根据 ERP 主数据验证供应商
- [从文档历史记录填充缺失字段](fill-missing-fields-from-history.md) — 根据更早的文档建议供应商名称

### 更多示例
- [计算费用总额](calculating-total-charges-script-for-docbits-1.md) — 汇总运费和包装费金额
- [删除空行](delete-lines-with-empty-quantity-and-amount.md) — 删除空行并检查净额
- [格式化与合并字段](more-examples.md) — 补齐参考编号，构建扩展发票编号
- [USD 默认货币](usd-as-default-currency.md) — 设置并检查默认货币
