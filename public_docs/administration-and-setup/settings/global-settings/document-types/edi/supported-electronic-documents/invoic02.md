---
description: "DocBits 对 INVOIC02 电子文档的支持"
---

# INVOIC02

{% hint style="info" %}
**使用此格式前请注意。** 本页仅涵盖 INVOIC（发票）报文。订单、响应和发货报文使用不同的映射。DocBits 读取文件；它不提供 Peppol 接入点，也不提供与贸易伙伴的连接。国家概览：[国际](international.md)。
{% endhint %}

| 属性                 | 值                       |
| -------------------- | ------------------------ |
| **国家 / 地区**       | 国际                     |
| **文档类型**          | 发票                     |
| **格式**              | EDIFACT                  |
| **标准**              | UN/EDIFACT INVOIC D.02B |

INVOIC02 是基于 D.02B 目录版本的 UN/EDIFACT 发票报文。EDIFACT（行政、商业和运输电子数据交换）是物流、零售和制造业广泛使用的 EDI 标准。DocBits 会解析 EDIFACT 报文段结构，并提取抬头、行项目和汇总字段。

## 在哪里找到

打开 **设置 → 文档处理 → 文档类型**，选择文档类型并打开 **电子文档**。在那里可以看到 DocBits 为此格式执行的三个步骤（转换、提取路径、预览）。请参阅[电子文档和 EDI 配置](../README.md)。

## DocBits 提供的内容

| 组件        | 状态       |
| ------------ | ---------- |
| 预览         | ✅ 支持     |
| 字段提取     | ✅ 支持     |
| 转换         | ✅ 支持     |

以上是 DocBits 为此格式提供的步骤。它们不认证数字签名，也不代表已被税务机关或网络接受。上线前请使用您自己贸易伙伴的有代表性文件进行测试。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/invoic02-preview.png" alt="DocBits 中的 INVOIC02 发票预览"><figcaption><p>INVOIC02 发票的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
