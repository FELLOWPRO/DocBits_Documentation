---
description: "DocBits 对丹麦 OIOUBL 2.1 电子文档的支持"
---

# 🇩🇰 丹麦 OIOUBL

{% hint style="info" %}
**使用此格式前请注意。** OIOUBL 与 Peppol BIS 是不同的业务规范。仅凭 UBL 语法无法确定国家业务规范。国家概览：[丹麦](denmark.md)。
{% endhint %}

| 属性                 | 值                                            |
| -------------------- | --------------------------------------------- |
| **国家 / 地区**      | 丹麦                                         |
| **文档类型**         | 发票（Faktura）、贷项通知单                   |
| **格式**             | XML（UBL 2.1）                                |
| **标准**             | OIOUBL 2.1（Offentlig Information Online UBL） |
| **区域设置**         | `da_DK`                                       |

OIOUBL（Offentlig Information Online UBL）是基于 UBL 2.1 的丹麦电子发票标准。向丹麦公共部门实体开具发票时必须使用该标准，该标准也广泛用于 B2B 交易。DocBits 通过检测 `<cbc:CustomizationID>OIOUBL-2.1</cbc:CustomizationID>` 来识别 OIOUBL 2.1 文档。配置文件标识符 `urn:www.nesubl.eu:profiles:profile5:ver2.0` 表示 NES（北欧子集）发票配置文件。

## 在哪里找到

打开 **设置 → 文档处理 → 文档类型**，选择文档类型并打开 **电子文档**。在那里可以看到 DocBits 为此格式执行的三个步骤（转换、提取路径、预览）。请参阅[电子文档和 EDI 配置](../README.md)。

## DocBits 提供的内容

| 组件                 | 状态       |
| -------------------- | ---------- |
| 预览                 | ✅ 支持     |
| 字段提取             | ✅ 支持     |
| 转换                 | ✅ 支持     |

以上是 DocBits 为此格式提供的步骤。它们不认证数字签名，也不代表已被税务机关或网络接受。上线前请使用您自己贸易伙伴的有代表性文件进行测试。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/denmark-oioubl-preview.png" alt="DocBits 中的丹麦 OIOUBL 2.1 发票预览"><figcaption><p>DocBits 中丹麦 OIOUBL 2.1 发票（Faktura）的默认预览</p></figcaption></figure>

## 字段映射

表格显示 DocBits 从 XML 文件的哪个位置读取各个值（XPath 列）。大多数读者只需要查看第一列和最后一列：DocBits 字段及其说明。

### 发票头字段

| DocBits 字段          | 源 XML 元素                                                                        | 说明                                             |
| ---------------------- | ---------------------------------------------------------------------------------- | ------------------------------------------------ |
| `invoice_id`           | `cbc:ID`                                                                           | 发票编号                                         |
| `invoice_date`         | `cbc:IssueDate`                                                                    | ISO 8601 开具日期                                |
| `due_date`             | `cbc:DueDate`                                                                      | 付款到期日                                       |
| `invoice_type`         | `cbc:InvoiceTypeCode`                                                              | UNCL 1001 代码（380=发票，381=贷项通知单）       |
| `currency`             | `cbc:DocumentCurrencyCode`                                                         | 始终为 `DKK`（丹麦克朗）                         |
| `purchase_order`       | `cac:OrderReference/cbc:ID`                                                        | 买方采购订单参考编号                             |
| `buyer_reference`      | `cbc:BuyerReference`                                                               | 买方内部参考号 / EAN 地点编号                    |
| `note`                 | `cbc:Note`                                                                         | 付款说明或备注自由文本                           |
| `net_amount`           | `cac:LegalMonetaryTotal/cbc:TaxExclusiveAmount`                                    | 不含增值税的净额                                 |
| `tax_amount`           | `cac:TaxTotal/cbc:TaxAmount`                                                       | 增值税总额（标准税率为 25%）                     |
| `total_amount`         | `cac:LegalMonetaryTotal/cbc:PayableAmount`                                         | 含增值税的总额                                   |
| `tax_rate`             | `cac:TaxTotal/cac:TaxSubtotal/cac:TaxCategory/cbc:Percent`                         | 增值税税率（%）                                  |
| `supplier_name`        | `cac:AccountingSupplierParty/cac:Party/cac:PartyName/cbc:Name`                     | 供应商公司名称                                   |
| `supplier_id`          | `cac:AccountingSupplierParty/cac:Party/cac:PartyIdentification/cbc:ID`             | CVR 编号（例如 `DK12345678`）                    |
| `supplier_vat`         | `cac:AccountingSupplierParty/cac:Party/cac:PartyTaxScheme/cbc:CompanyID`           | 增值税 / CVR 编号                                |
| `supplier_address`     | `cac:AccountingSupplierParty/.../cbc:StreetName`                                   | 供应商街道地址                                   |
| `supplier_city`        | `cac:AccountingSupplierParty/.../cbc:CityName`                                     | 供应商城市                                       |
| `supplier_postal_code` | `cac:AccountingSupplierParty/.../cbc:PostalZone`                                   | 供应商邮政编码                                   |
| `supplier_country`     | `cac:AccountingSupplierParty/.../cbc:IdentificationCode`                           | ISO 国家代码（`DK`）                            |
| `customer_name`        | `cac:AccountingCustomerParty/cac:Party/cac:PartyName/cbc:Name`                     | 客户公司名称                                     |
| `customer_id`          | `cac:AccountingCustomerParty/cac:Party/cac:PartyIdentification/cbc:ID`             | CVR 编号                                         |
| `customer_vat`         | `cac:AccountingCustomerParty/cac:Party/cac:PartyTaxScheme/cbc:CompanyID`           | 增值税 / CVR 编号                                |
| `customer_address`     | `cac:AccountingCustomerParty/.../cbc:StreetName`                                   | 客户街道地址                                     |
| `customer_city`        | `cac:AccountingCustomerParty/.../cbc:CityName`                                     | 客户城市                                         |
| `customer_postal_code` | `cac:AccountingCustomerParty/.../cbc:PostalZone`                                   | 客户邮政编码                                     |
| `customer_country`     | `cac:AccountingCustomerParty/.../cbc:IdentificationCode`                           | ISO 国家代码（`DK`）                            |
| `iban`                 | `cac:PaymentMeans/cac:PayeeFinancialAccount/cbc:ID`                                | 银行账户 / IBAN                                 |
| `bic`                  | `cac:PaymentMeans/cac:PayeeFinancialAccount/cac:FinancialInstitutionBranch/cbc:ID` | BIC/SWIFT 代码                                   |

### 行项目表（`INVOICE_TABLE`）

行路径：`cac:InvoiceLine`

| 列            | 源 XML 元素                | 说明                    |
| ------------- | --------------------------- | ----------------------- |
| `POSITION`    | `cbc:ID`                    | 行序号                  |
| `DESCRIPTION` | `cac:Item/cbc:Name`         | 项目名称 / 描述         |
| `QUANTITY`    | `cbc:InvoicedQuantity`      | 开票数量                |
| `UNIT_PRICE`  | `cac:Price/cbc:PriceAmount` | 不含增值税的单价        |
| `NET_AMOUNT`  | `cbc:LineExtensionAmount`   | 不含增值税的行总额      |

## 分类规则

DocBits 通过匹配 `CustomizationID` 元素来检测 OIOUBL 2.1 文档：

| 电子文档类型             | 模式                                                        |
| ------------------------ | ----------------------------------------------------------- |
| OIOUBL 2.1               | `<cbc:CustomizationID>OIOUBL-2\.1\s*</cbc:CustomizationID>` |

UBL 2.1 命名空间 `urn:oasis:names:specification:ubl:schema:xsd:Invoice-2` 中的根元素为 `<Invoice>`（或 `<CreditNote>`）。

## 相关内容

* [eDocs 格式、版本和国家指南](README.md)
* [OIOUBL 2.1](oioubl-2-1.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
* [支持的电子文档](./)
