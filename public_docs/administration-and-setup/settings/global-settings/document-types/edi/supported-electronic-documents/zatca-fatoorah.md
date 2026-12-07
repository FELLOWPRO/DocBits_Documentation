---
description: DocBits 对 ZATCA FATOORAH 电子文档的支持
---

# 🇸🇦 ZATCA FATOORAH

<!-- edocs-country-scope -->

{% hint style="info" %}
ZATCA 是沙特阿拉伯的税务机关（Zakat, Tax and Customs Authority，天课、税务和海关管理局）。DocBits 读取、预览并映射 ZATCA UBL 2.1 XML 文件。DocBits 不对发票签名，也不会向 ZATCA 清算或申报发票；这些步骤由开票方的系统负责。关于四个 ZATCA 名称及配置检查，请参阅国家指南：[沙特阿拉伯](saudi-arabia.md)。
{% endhint %}

| 属性                 | 值                                                     |
| -------------------- | --------------------------------------------------------- |
| **国家 / 地区** | 沙特阿拉伯                                              |
| **文档类型**   | 发票（Fatoorah）                                        |
| **格式**         | UBL 2.1 XML                                               |
| **标准**         | ZATCA FATOORAH（天课、税务和海关管理局） |

“Fatoorah”是 ZATCA 在沙特阿拉伯的电子发票平台和计划的名称，而不是单独的发票类型。第 1 阶段（生成电子发票）于 2022 年 12 月起成为强制要求；第 2 阶段（集成）要求向 ZATCA 平台实时报告。

## 何时使用此条目

对于 DocBits 以此名称识别的沙特供应商 UBL 2.1 发票，请使用 `ZATCA FATOORAH`。文件属于哪种发票取决于其变体：标准（B2B）发票请使用 [ZATCA TAX INVOICE](zatca-tax-invoice.md)，简化（B2C）发票请使用 [ZATCA SIMPLIFIED](zatca-simplified.md)，已报告发票变体请使用 [ZATCA REPORTING](zatca-reporting.md)。如果您不确定文件适用哪个名称，请测试一份有代表性的文件，并在 Settings → Document Types → E-Doc 下检查结果。

## 支持状态

| 组件        | 状态      |
| ---------------- | ----------- |
| 预览          | ✅ 支持 |
| 字段提取 | ✅ 支持 |
| 转换   | ✅ 支持 |

## 相关内容

* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [沙特阿拉伯指南](saudi-arabia.md)
* [支持的电子文档](./)
