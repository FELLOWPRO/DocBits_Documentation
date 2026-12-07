---
description: "DocBits 中支持 PEPPOL BIS 3.0 电子文档"
---

# 🇪🇺 PEPPOL BIS 3.0

当供应商以 Peppol BIS Billing 3.0（常见的欧洲电子发票规范）发送发票时，请使用本页。DocBits 读取 UBL XML，并将其用于预览和发票字段。

{% hint style="info" %}
在 DocBits 中读取 Peppol 文件并不会将您连接到 Peppol 网络。通过接入点接收文件是单独的连接。对于德国，另请参阅 [XRechnung](../xrechnung/)。Peppol 发票、订单、订单响应和发货通知各有独立条目。
{% endhint %}

| 属性                 | 值                                             |
| -------------------- | ---------------------------------------------- |
| **国家 / 地区**      | 欧盟 / 国际                      |
| **文档类型**         | 发票、贷项通知单                                |
| **格式**             | UBL 2.1 XML                                    |
| **标准**             | Peppol BIS Billing 3.0                         |

Peppol BIS Billing 3.0 是在整个 Peppol 网络中使用的欧洲电子发票规范。它基于 OASIS UBL 2.1，并实施了电子发票欧洲标准 EN 16931。Peppol 通过经过认证的接入点支持跨境 B2B 和 B2G 发票交换。

存在以下 Peppol 条目：

| 准确格式名称 | 文档类型 |
| --- | --- |
| `PEPPOL BIS 3.0` | 发票 |
| `PEPPOL ORDER 3.0` | 采购订单 |
| `PEPPOL ORDER RESPONSE 3.0` | 订单响应 |
| `PEPPOL DESPATCH ADVICE 3.0` | 发货通知（送货单） |


## DocBits 如何处理

DocBits 为此标准提供了专用的格式条目（准确名称：`PEPPOL BIS 3.0`）。对于发票，提供分类、转换、预览和提取路径。[国际指南](international.md)列出了准确的配置组件。您可以在 **设置 → 文档处理 → 文档类型 → 电子文档** 下检查或覆盖映射；您组织的设置优先于默认设置。

## 限制

* 贷项通知单：规则列表中没有此格式单独的贷项通知单条目。转换可以通过发票映射对贷项通知单进行分类，因此请在依赖之前测试一份有代表性的贷项通知单。
* Peppol BIS 3.0 是几种基于 UBL 的业务规范之一。请将文件中的自定义标识和业务规范标识与 [OIOUBL 2.1](oioubl-2-1.md)、[SI-UBL 2.0](si-ubl-2-0.md) 以及通用的 [UBL 2.1](ubl-2-1.md) 条目进行比对。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/peppol-bis-3-0-preview.png" alt="DocBits 中的 Peppol BIS 3.0 发票预览"><figcaption><p>DocBits 中 Peppol BIS 3.0 发票的默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [国际指南](international.md)
* [Peppol BIS Billing 3.0](../peppol-bis-billing-3.0/)
