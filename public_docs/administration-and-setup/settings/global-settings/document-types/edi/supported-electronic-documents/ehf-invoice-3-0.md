---
description: "DocBits 对 EHF INVOICE 3.0 电子文档的支持"
---

# 🇳🇴 EHF INVOICE 3.0

{% hint style="info" %}
**使用此格式前请注意。** 请根据实际业务文档选择映射。订单或发货通知不是发票。国家概览：[挪威](norway.md)。
{% endhint %}

| 属性                 | 值                                              |
| -------------------- | ------------------------------------------------- |
| **国家 / 地区**      | 挪威                                            |
| **文档类型**         | 发票、贷项通知单                              |
| **格式**             | UBL 2.1 XML                                       |
| **标准**             | EHF Invoice 3.0（基于 Peppol BIS Billing 3.0） |

EHF（Elektronisk Handelsformat）Invoice 3.0 是由挪威公共管理和电子政务局（Difi）维护的挪威电子发票标准。3.0 版本与 Peppol BIS Billing 3.0 保持一致，因此挪威电子发票可在欧洲 Peppol 网络中互操作。

## 在哪里找到

打开 **设置 → 文档处理 → 文档类型**，选择文档类型并打开 **电子文档**。在那里可以看到 DocBits 为此格式执行的三个步骤（转换、提取路径、预览）。请参阅[电子文档和 EDI 配置](../README.md)。

## DocBits 提供的内容

| 组件             | 状态        |
| ---------------- | ----------- |
| 预览             | ✅ 已支持 |
| 字段提取         | ✅ 已支持 |
| 转换             | ✅ 已支持 |

以上是 DocBits 为此格式提供的步骤。它们不认证数字签名，也不代表已被税务机关或网络接受。上线前请使用您自己贸易伙伴的有代表性文件进行测试。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/ehf-invoice-3-0-preview.png" alt="DocBits 中的 EHF Invoice 3.0 预览"><figcaption><p>挪威 EHF Invoice 3.0 的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
