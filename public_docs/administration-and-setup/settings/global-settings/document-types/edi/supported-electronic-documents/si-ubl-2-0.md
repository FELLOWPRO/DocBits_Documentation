---
description: DocBits 对 SI-UBL 2.0 电子文档的支持
---

# 🇳🇱 SI-UBL 2.0

当荷兰供应商发送 SI-UBL 2.0 发票时，请使用本页。DocBits 读取 UBL XML，并将其用于预览和发票字段。

{% hint style="info" %}
UBL 文件并不自动就是 SI-UBL 2.0。DocBits 通过自定义标识识别荷兰标准，因此请检查文件中的该标识以及对应的国家映射。
{% endhint %}

| 属性                 | 值                                   |
| -------------------- | ------------------------------------ |
| **国家 / 地区**      | 荷兰                                 |
| **文档类型**         | 发票、贷项通知单                     |
| **格式**             | UBL 2.1 XML                          |
| **标准**             | SI-UBL 2.0（Standaard Invoice - UBL） |

SI-UBL 2.0 是基于 OASIS UBL 2.1 的荷兰电子发票标准，由 NLCIUS（Netherlands Core Invoice Usage Specification）维护，并符合 EN 16931 标准。SI-UBL 广泛用于荷兰的 B2G 和 B2B 交易，尤其是通过 Peppol 网络进行的交易。

## DocBits 如何处理

DocBits 为此标准提供了专用的格式条目（准确名称：`SI-UBL 2.0`）。对于发票，提供分类、转换、预览和提取路径。[荷兰指南](netherlands.md)列出了准确的配置组件。您可以在 **设置 → 文档处理 → 文档类型 → 电子文档** 下检查或覆盖映射；您组织的设置优先于默认设置。

## 限制

* 贷项通知单：规则列表中没有此格式单独的贷项通知单条目。转换可以通过发票映射对贷项通知单进行分类，因此请在依赖之前测试一份有代表性的贷项通知单。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/si-ubl-2-0-preview.png" alt="DocBits 中的 SI-UBL 2.0 发票预览"><figcaption><p>DocBits 默认显示的荷兰 SI-UBL 2.0 发票预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [荷兰指南](netherlands.md)
