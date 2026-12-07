---
description: "DocBits 中的 ZATCA REPORTING 电子文档支持"
---

# 🇸🇦 ZATCA REPORTING

<!-- edocs-country-scope -->

{% hint style="info" %}
ZATCA 是沙特阿拉伯的税务机关（Zakat, Tax and Customs Authority，天课、税务和海关管理局）。DocBits 读取、预览并映射 ZATCA UBL 2.1 XML 文件。DocBits 不对发票签名，也不会向 ZATCA 清算或申报发票；这些步骤由开票方的系统负责。关于四个 ZATCA 名称及配置检查，请参阅国家指南：[沙特阿拉伯](saudi-arabia.md)。
{% endhint %}

| 属性                 | 值                                    |
| -------------------- | ------------------------------------- |
| **国家 / 地区**      | 沙特阿拉伯                             |
| **文档类型**         | 已报告发票                             |
| **格式**             | UBL 2.1 XML                           |
| **标准**             | ZATCA Reporting（Phase 2 集成）        |

ZATCA Reporting 是 Phase 2（集成）流程中处理的发票所使用的名称，在该流程中发票会提交至 ZATCA 平台。“已报告发票”描述的是发票的处理状态，而不是单独的发票类型。

## 与其他变体的区别

* 简化发票（B2C，参见 [ZATCA SIMPLIFIED](zatca-simplified.md)）在开具后 24 小时内向 ZATCA 报告。
* 标准发票（B2B，参见 [ZATCA TAX INVOICE](zatca-tax-invoice.md)）需先通过 ZATCA 平台清算，然后才能分享给买方。

DocBits 读取已报告发票的 XML 并提取其字段。DocBits 不检查发票是否已实际清算或报告。

## 支持状态

| 组件               | 状态       |
| ------------------ | ---------- |
| 预览               | ✅ 支持     |
| 字段提取           | ✅ 支持     |
| 转换               | ✅ 支持     |

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/zatca-reporting-preview.png" alt="DocBits 中的 ZATCA Reporting 发票预览"><figcaption><p>沙特阿拉伯 ZATCA Reporting 发票的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [沙特阿拉伯指南](saudi-arabia.md)
* [支持的电子文档](./)
