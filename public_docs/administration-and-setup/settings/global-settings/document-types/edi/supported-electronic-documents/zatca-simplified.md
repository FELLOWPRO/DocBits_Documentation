---
description: "DocBits 对 ZATCA SIMPLIFIED 电子文档的支持"
---

# 🇸🇦 ZATCA SIMPLIFIED

<!-- edocs-country-scope -->

{% hint style="info" %}
ZATCA 是沙特阿拉伯的税务机关（Zakat, Tax and Customs Authority，天课、税务和海关管理局）。DocBits 读取、预览并映射 ZATCA UBL 2.1 XML 文件。DocBits 不对发票签名，也不会向 ZATCA 清算或申报发票；这些步骤由开票方的系统负责。关于四个 ZATCA 名称及配置检查，请参阅国家指南：[沙特阿拉伯](saudi-arabia.md)。
{% endhint %}

| 属性                 | 值                           |
| -------------------- | ---------------------------- |
| **国家 / 地区**      | 沙特阿拉伯                   |
| **文档类型**         | 简化税务发票                 |
| **格式**             | UBL 2.1 XML                  |
| **标准**             | ZATCA 简化税务发票           |

ZATCA 简化税务发票用于沙特阿拉伯的 B2C 交易，交易总额（含增值税）不超过 1,000 沙特里亚尔 (SAR)。与标准税务发票不同，简化发票无需提供买方身份信息，但必须包含二维码，其中以 TLV 编码卖方信息、增值税金额和时间戳。简化发票在开具后 24 小时内向 ZATCA 报告；标准发票需在分享之前先清算（参见 [ZATCA TAX INVOICE](zatca-tax-invoice.md)）。

## 支持状态

| 组件               | 状态        |
| ------------------ | ----------- |
| 预览               | ✅ 支持     |
| 字段提取           | ✅ 支持     |
| 转换               | ✅ 支持     |

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/zatca-simplified-preview.png" alt="DocBits 中的 ZATCA 简化税务发票预览"><figcaption><p>DocBits 中沙特阿拉伯 ZATCA 简化税务发票的默认预览</p></figcaption></figure>

## 相关页面

* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [沙特阿拉伯指南](saudi-arabia.md)
* [支持的电子文档](./)
