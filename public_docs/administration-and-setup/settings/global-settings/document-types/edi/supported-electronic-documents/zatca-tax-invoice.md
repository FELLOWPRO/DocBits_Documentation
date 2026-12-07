---
description: "DocBits 对 ZATCA TAX INVOICE 电子文档的支持"
---

# 🇸🇦 ZATCA TAX INVOICE

<!-- edocs-country-scope -->

{% hint style="info" %}
ZATCA 是沙特阿拉伯的税务机关（Zakat, Tax and Customs Authority，天课、税务和海关管理局）。DocBits 读取、预览并映射 ZATCA UBL 2.1 XML 文件。DocBits 不对发票签名，也不会向 ZATCA 清算或申报发票；这些步骤由开票方的系统负责。关于四个 ZATCA 名称及配置检查，请参阅国家指南：[沙特阿拉伯](saudi-arabia.md)。
{% endhint %}

| 属性                 | 值                         |
| -------------------- | -------------------------- |
| **国家 / 地区**      | 沙特阿拉伯                 |
| **文档类型**         | 标准税务发票               |
| **格式**             | UBL 2.1 XML                |
| **标准**             | ZATCA 标准税务发票         |

ZATCA 税务发票是沙特阿拉伯电子发票系统中的标准企业对企业（B2B）税务发票。它要求完整的买方和卖方身份信息（包括增值税登记号）以及包含增值税计算的详细行项目。开票方必须先通过 ZATCA 平台对其清算，然后才能分享给买方。

企业对消费者的简化发票请改用 [ZATCA SIMPLIFIED](zatca-simplified.md)。

## 支持状态

| 组件               | 状态        |
| ------------------ | ----------- |
| 预览               | ✅ 支持      |
| 字段提取           | ✅ 支持      |
| 转换               | ✅ 支持      |

## 相关内容

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [沙特阿拉伯指南](saudi-arabia.md)
* [支持的电子文档](./)
