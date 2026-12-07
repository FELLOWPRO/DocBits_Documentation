---
description: DocBits 对 INVOICENOW 电子文档的支持情况
---

# 🇸🇬 INVOICENOW

{% hint style="info" %}
**使用此格式前请注意。** 请检查新加坡业务规范标识。国家业务规范与通用 Peppol BIS 可以共用 UBL 语法，但业务规则未必完全相同。国家概览：[新加坡](singapore.md)。
{% endhint %}

| 属性                 | 值                     |
| -------------------- | ---------------------- |
| **国家 / 地区**      | 新加坡                 |
| **文档类型**         | 发票、贷项通知单       |
| **格式**             | UBL 2.1 XML (Peppol)   |
| **标准**             | InvoiceNow (IMDA)      |

InvoiceNow 是新加坡基于 Peppol 网络构建的国家级电子发票计划，由 IMDA（资讯通信媒体发展局）主导。企业可通过 Peppol 接入点使用 UBL 2.1 格式交换结构化电子发票。

## InvoiceNow SG

DocBits 还提供 **InvoiceNow SG** 条目。它是 Peppol BIS Billing 标准的新加坡本地化版本：在基础 Peppol 模型之上扩展了新加坡特定的业务规则、GST 处理以及 UEN（唯一实体编号）识别要求。两个条目都使用 UBL 2.1 XML、相同的预览和相同的组件集，因此在本页一并说明。请检查文件中的新加坡业务规范标识，以确定适用哪一个。

## 在哪里找到

打开 **设置 → 文档处理 → 文档类型**，选择文档类型并打开 **电子文档**。在那里可以看到 DocBits 为此格式执行的三个步骤（转换、提取路径、预览）。请参阅[电子文档和 EDI 配置](../README.md)。

## DocBits 提供的内容

| 组件             | 状态         |
| ---------------- | ------------ |
| 预览             | ✅ 支持       |
| 字段提取         | ✅ 支持       |
| 转换             | ✅ 支持       |

以上是 DocBits 为此格式提供的步骤。它们不认证数字签名，也不代表已被税务机关或网络接受。上线前请使用您自己贸易伙伴的有代表性文件进行测试。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/invoicenow-preview.png" alt="DocBits 中的 InvoiceNow 发票预览"><figcaption><p>新加坡 InvoiceNow 发票的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [新加坡](singapore.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
* [支持的电子文档](./)
