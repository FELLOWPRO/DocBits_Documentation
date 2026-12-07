---
description: "DocBits 中的泰国电子税务发票电子文档支持"
---

# 🇹🇭 泰国电子税务发票

<!-- edocs-country-scope -->

当泰国供应商发送电子税务发票（e-Tax Invoice）时，请使用本页。DocBits 读取结构化 XML（也可内嵌于 PDF/A-3 文件中），并将其用于预览和发票字段。

{% hint style="info" %}
DocBits 读取 XML 数据。验证数字签名以及向税务局送达不属于读取文件的范围，需要单独检查。请保留原始 XML 或内嵌 XML 的 PDF。
{% endhint %}

| 属性                 | 值                                           |
| -------------------- | -------------------------------------------- |
| **国家 / 地区**      | 泰国                                         |
| **文档类型**         | 税务发票、收据                               |
| **格式**             | XML（嵌入 PDF/A-3）                          |
| **标准**             | 电子税务发票和电子收据（税务局）              |

泰国电子税务发票是由税务局监管的电子税务发票和收据标准。它采用类似 ZUGFeRD 的混合格式，将结构化 XML 数据嵌入 PDF/A-3 文档中。该系统要求使用泰国认证机构 (CA) 签发的证书进行数字签名。

## DocBits 如何处理

DocBits 为该标准提供了专用格式条目（准确名称：`THAILAND E-TAX INVOICE`）。对于发票，分类、Transformation、Preview 和 Extraction Paths 均可用。[泰国指南](thailand.md) 列出了准确的配置组件。您可以在 **Settings → Document Processing → Document Types → E-Doc** 下检查或覆盖映射；组织设置优先于默认设置。

## 限制

* 贷项通知单：规则列表中没有针对此格式的单独贷项通知单条目。转换可以通过发票映射将文档分类为贷项通知单，因此在依赖之前请测试一份有代表性的贷项通知单。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/thailand-e-tax-invoice-preview.png" alt="DocBits 中的泰国电子税务发票预览"><figcaption><p>泰国电子税务发票的 DocBits 默认预览</p></figcaption></figure>

## 相关

* [支持的电子文档](./)
* [泰国指南](thailand.md)
