# ZUGFeRD + Swiss QR 代码字段映射

## 概述

许多瑞士发票是同时包含 ZUGFeRD XML 数据和 Swiss QR 代码的 PDF。DocBits 会读取这两个来源并将其合并，因此即使 XML 中某个字段为空，IBAN、金额和付款参考等付款信息也是完整的。来自 XML 的值绝不会被覆盖。

使用本页可了解哪个来源填充哪个字段，以及当付款字段缺失或来自意外来源时应检查什么。

## 前提条件

* 开启 **Settings → Document Processing → Module → Bar-Code / QR Code Extraction**。未开启时，DocBits 不会读取 QR 代码，仅使用 ZUGFeRD XML。请参阅 [Bar-Code / QR Code Extraction](../../../document-processing/module/bar-code-qr-code-extraction/README.md)。
* 发票必须是内嵌 ZUGFeRD XML 和 Swiss QR 账单的 PDF。有关 QR 代码本身，请参阅 [Swiss QR 账单](../../../document-processing/module/bar-code-qr-code-extraction/swiss-qr-code.md)。

## 工作原理

1. **ZUGFeRD XML 提取：** DocBits 首先从嵌入的 ZUGFeRD XML 中提取字段。
2. **Swiss QR 代码检测：** 条码服务检测并解析 Swiss QR 代码。
3. **合并：** 使用 Swiss QR 数据填充空字段。已有值的字段会被保留。
4. **可追溯性：** 完整的 QR 代码数据与文档一起存储在 `qr_code_data` 中，因此您可以核实某个值的来源。

## 字段映射表

### Swiss QR 代码 → DocBits 字段映射

| Swiss QR 字段 | DocBits 字段 | 说明 |
| :--- | :--- | :--- |
| IBAN | `supplier_iban` | 债权人的 IBAN（例如 CH9300762011...） |
| 金额 | `total_amount` | 付款金额（例如 1234.56） |
| 币种 | `currency` | 币种代码（CHF 或 EUR） |
| 参考编号 | `payment_reference` / `esr_reference` | QR 参考编号或 ESR 编号 |
| Creditor.Name | `supplier_name` | 供应商公司名称 |
| Creditor.AddressLine1 | `supplier_address` | 街道地址 |
| Creditor.PostalCode | `supplier_plz` | 邮政编码 |
| Creditor.City | `supplier_city` | 城市名称 |
| Creditor.Country | `supplier_country` | 国家/地区代码（CH） |
| Debtor.Name | `company_name` | 付款方公司名称 |
| Debtor.AddressLine1 | `company_street` | 付款方街道地址 |
| Debtor.PostalCode | `company_plz` | 付款方邮政编码 |
| Debtor.City | `company_city` | 付款方城市 |

## 示例：样例发票

### 输入文档

*   **PDF**：包含嵌入式 ZUGFeRD 1.0 XML 和 Swiss QR 代码条码的发票

### 提取的 Swiss QR 代码数据

<details>

<summary>显示提取的 QR 数据（技术性）</summary>

```json
{
  "supplier_iban": "CH9300762011623852957",
  "amount_to_pay": 1234.56,
  "currency": "CHF",
  "esr_reference": "210000000003139471430009017",
  "supplier_name": "Sample Company GmbH",
  "supplier": {
    "name": "Sample Company GmbH",
    "address_line_1": "Musterstrasse",
    "address_line_2": "123",
    "postal_code": "8000",
    "city": "Zürich",
    "country": "CH"
  },
  "recipient": {
    "name": "Demo Customer AG",
    "address_line_1": "Beispielweg 45",
    "postal_code": "3000",
    "city": "Bern",
    "country": "CH"
  }
}
```

</details>

### 字段提取结果

**方法**列显示每个值是如何获得的（参见下方代码）。

| 字段 | 值 | 来源 | 方法 |
| :--- | :--- | :--- | :--- |
| `supplier_iban` | CH9300762011623852957 | ZUGFeRD XML | ED |
| `total_amount` | 1234.56 | ZUGFeRD XML | ED |
| `currency` | CHF | ZUGFeRD XML | ED |
| `supplier_name` | Sample Company GmbH | ZUGFeRD XML | ED |
| `supplier_address` | Musterstrasse 123 | ZUGFeRD XML | ED |
| `payment_reference` | 210000000003139471430009017 | Swiss QR | SWISS_QR |
| `supplier_plz` | 8000 | Swiss QR | SWISS_QR |
| `supplier_city` | Zürich | Swiss QR | SWISS_QR |

## 提取方法代码

每个提取的字段都会记录其值是如何获得的：

| 方法代码 | 说明 |
| :--- | :--- |
| **ED** | 电子文档：值来自结构化 XML（ZUGFeRD、XRechnung、Peppol）。 |
| **SWISS_QR** | 值来自 Swiss QR 代码。 |
| **OCR** | 值通过文本识别从打印页面读取。 |
| **ML** | 值由机器学习提取找到。 |

## 合并优先级

1. **ZUGFeRD XML** 优先级最高（结构化且可靠的数据）
2. **Swiss QR 代码** 用于填充空字段（付款数据准确性有保障）
3. **OCR/ML** 用于提取电子数据源中不存在的字段

## 支持的 Swiss QR 代码变体

* Swiss QR 账单格式（ISO 20022）
* QR-IBAN 格式（以 30、31 开头）
* 标准 IBAN 格式
* 支持或不支持结构化参考编号（QRR、SCOR）
