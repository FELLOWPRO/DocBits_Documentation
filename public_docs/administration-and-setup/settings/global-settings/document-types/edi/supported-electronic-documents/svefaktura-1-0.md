---
description: "DocBits 对 SVEFAKTURA 1.0 电子文档的支持"
---

# 🇸🇪 SVEFAKTURA 1.0

<!-- edocs-country-scope -->

当瑞典供应商仍发送 Svefaktura 1.0 文件时，请使用本页。DocBits 读取该 UBL XML，并将其用于预览和发票字段。

{% hint style="info" %}
Svefaktura 1.0 是旧版格式。请将其与 [Peppol BIS Billing 3.0](peppol-bis-3-0.md) 区分开，并确认接收方要求哪种业务规范。
{% endhint %}

| 属性                 | 值             |
| -------------------- | -------------- |
| **国家 / 地区**      | 瑞典           |
| **文档类型**         | 发票           |
| **格式**             | UBL XML        |
| **标准**             | Svefaktura 1.0 |

Svefaktura 1.0 是基于 UBL 的瑞典电子发票格式，由瑞典地方政府与地区协会（SFTI）维护。虽然瑞典较新的电子发票已转向 Peppol BIS，但 Svefaktura 1.0 仍在使用中，DocBits 继续支持处理旧版文档。

## DocBits 如何处理

DocBits 为该标准提供了专用格式条目（准确名称：`SVEFAKTURA 1.0`）。对于发票，分类、Transformation、Preview 和 Extraction Paths 均可用。[瑞典指南](sweden.md) 列出了准确的配置组件。您可以在 **Settings → Document Processing → Document Types → E-Doc** 下检查或覆盖映射；组织设置优先于默认设置。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/svefaktura-1-0-preview.png" alt="DocBits 中的 Svefaktura 1.0 发票预览"><figcaption><p>DocBits 默认显示的瑞典 Svefaktura 1.0 发票预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [瑞典指南](sweden.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
