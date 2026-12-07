---
description: "DocBits 对 FATTURAPA 电子文档的支持"
---

# 🇮🇹 FATTURAPA

{% hint style="info" %}
**使用此格式前请注意。** 格式系列名称并不认证所有 FatturaPA 发布版本，也不证明能够通过 SDI 传输。请检查原始架构和接收方要求。国家概览：[意大利](italy.md)。
{% endhint %}

| 属性                 | 值                                      |
| -------------------- | ---------------------------------------- |
| **国家 / 地区**      | 意大利                                  |
| **文档类型**         | 发票、贷项通知单、简化发票              |
| **格式**             | XML (FatturaPA 1.2.x)                    |
| **标准**             | FatturaPA (SDI)                          |

FatturaPA 是由意大利税务局（Agenzia delle Entrate）规定的意大利电子发票标准。自 2019 年 1 月起，意大利企业之间的所有发票都必须通过 Sistema di Interscambio (SDI) 传输。DocBits 可处理 FatturaPA XML 文档，并提取所有抬头和行项目字段。

## 在哪里找到

打开 **设置 → 文档处理 → 文档类型**，选择文档类型并打开 **电子文档**。在那里可以看到 DocBits 为此格式执行的三个步骤（转换、提取路径、预览）。请参阅[电子文档和 EDI 配置](../README.md)。

## DocBits 提供的内容

| 组件         | 状态        |
| ---------------- | ----------- |
| 预览         | ✅ 支持      |
| 字段提取     | ✅ 支持      |
| 转换         | ✅ 支持      |

以上是 DocBits 为此格式提供的步骤。它们不认证数字签名，也不代表已被税务机关或网络接受。上线前请使用您自己贸易伙伴的有代表性文件进行测试。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/fatturapa-preview.png" alt="DocBits 中的 FatturaPA 发票预览"><figcaption><p>DocBits 中意大利 FatturaPA 发票的默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
