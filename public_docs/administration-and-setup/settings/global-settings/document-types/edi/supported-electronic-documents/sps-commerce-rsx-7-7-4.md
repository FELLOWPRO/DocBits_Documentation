---
description: DocBits 对 SPS COMMERCE RSX 7.7.4 电子文档的支持
---

# SPS COMMERCE RSX 7.7.4

<!-- edocs-country-scope -->

当贸易伙伴以 SPS Commerce RSX（Retail Standard XML）文件发送零售交易时，请使用本页。DocBits 读取该 XML，并将其用于预览和文档字段。

{% hint style="info" %}
SPS Commerce RSX 是零售 XML 格式，不是 Peppol 格式。文件处理本身不提供与贸易伙伴的连接。
{% endhint %}

| 属性 | 值 |
|----------|-------|
| **国家 / 地区** | 国际（主要为北美） |
| **文档类型** | 发票 (810)、采购订单 (850)、ASN (856) |
| **格式** | XML |
| **标准** | SPS Commerce RSX 7.7.4（零售标准 XML） |

SPS Commerce RSX（零售标准 XML）7.7.4 是零售供应链中使用的 EDI 到 XML 转换标准。它为常见的 EDI 事务提供 XML 表示形式，包括发票 (810)、采购订单 (850) 和预先发货通知 (856)。

## DocBits 如何处理

DocBits 为该标准提供了专用格式条目（准确名称：`SPS COMMERCE RSX 7.7.4`）。发票、采购订单、预先发货通知、采购订单确认和采购订单变更各有独立的规则条目，均包含分类、Transformation、Preview 和 Extraction Paths。[国际指南](international.md) 列出了准确的配置组件。您可以在 **Settings → Document Processing → Document Types → E-Doc** 下检查或覆盖映射；组织设置优先于默认设置。

## 相关内容

- [支持的电子文档](./)
- [国际指南](international.md)
