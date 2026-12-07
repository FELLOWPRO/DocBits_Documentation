---
description: "DocBits 对 UBL 2.1 电子文档的支持"
---

# UBL 2.1

<!-- edocs-country-scope -->

当文件是不属于特定国家标准的通用 UBL 2.1 时，请使用本页。DocBits 读取该 UBL XML，并将其用于预览和文档字段。

{% hint style="info" %}
UBL 2.1 是一种语法，而不是国家业务规范。如果您的文件带有国家或 Peppol 业务规范标识，请使用对应的条目，例如 [Peppol BIS 3.0](peppol-bis-3-0.md)、[OIOUBL 2.1](oioubl-2-1.md) 或 [SI-UBL 2.0](si-ubl-2-0.md)。读取文件不会将您连接到 Peppol 网络；接入点是单独的连接。
{% endhint %}

| 属性                   | 值                                           |
| -------------------- | -------------------------------------------- |
| **国家 / 地区**        | 国际                                          |
| **文档类型**           | 发票、贷项通知单、订单、发货通知                     |
| **格式**               | UBL 2.1 XML                                  |
| **标准**               | OASIS UBL 2.1（通用商业语言）                    |

UBL 2.1（通用商业语言）是 OASIS 制定的商业文档开放标准。它是许多国家电子发票标准的基础，包括 Peppol BIS、XRechnung（UBL 变体）、OIOUBL 和 SI-UBL。DocBits 可处理不符合任何特定国家标准的通用 UBL 2.1 发票。

以下条目适用于 UBL 2.1：

| 准确格式名称              | 文档类型                 |
| ------------------------- | ------------------------ |
| `UBL 2.1`                 | 发票                     |
| `UBL 2.1 CREDITNOTE`      | 贷项通知单               |
| `UBL 2.1 ORDER`           | 采购订单                 |
| `UBL 2.1 ORDER RESPONSE`  | 订单响应                 |
| `UBL 2.1 DESPATCH ADVICE` | 发货通知（送货单）       |

## DocBits 如何处理

DocBits 为该标准提供了专用格式条目（准确名称：`UBL 2.1`）。每种 UBL 文档类型都有单独的条目（见上表）。[国际指南](international.md) 列出了准确的配置组件。您可以在 **Settings → Document Processing → Document Types → E-Doc** 下检查或覆盖映射；组织设置优先于默认设置。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/ubl-2-1-preview.png" alt="DocBits 中的 UBL 2.1 发票预览"><figcaption><p>UBL 2.1 发票的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [国际指南](international.md)
