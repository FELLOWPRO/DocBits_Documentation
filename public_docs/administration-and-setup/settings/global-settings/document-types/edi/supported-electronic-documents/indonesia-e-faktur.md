---
description: “INDONESIA E-FAKTUR” 在 DocBits 中的电子文档支持
---

# 🇮🇩 印度尼西亚 E-FAKTUR

{% hint style="info" %}
**使用此格式前请注意。** 条目未注明发布版本号。请确认实际 XML 数据载荷；纸质发票或二维码图片不能证明 XML 支持情况。国家概览：[印度尼西亚](indonesia.md)。
{% endhint %}

| 属性                 | 值                                         |
| -------------------- | ------------------------------------------ |
| **国家 / 地区**      | 印度尼西亚                                  |
| **文档类型**         | 税务发票（Faktur Pajak）                   |
| **格式**             | XML/CSV                                    |
| **标准**             | e-Faktur（DJP - Direktorat Jenderal Pajak） |

e-Faktur 是由税务总局（DJP）运营的印度尼西亚电子税务发票系统。所有 PKP（Pengusaha Kena Pajak）纳税人都必须使用该系统，其中包含 NSFP（Nomor Seri Faktur Pajak）序列号、NPWP 税务标识号和 PPN（增值税）计算。

## 在哪里找到

打开 **设置 → 文档处理 → 文档类型**，选择文档类型并打开 **电子文档**。在那里可以看到 DocBits 为此格式执行的三个步骤（转换、提取路径、预览）。请参阅[电子文档和 EDI 配置](../README.md)。

## DocBits 提供的内容

| 组件               | 状态        |
| ------------------ | ----------- |
| 预览               | ✅ 支持     |
| 字段提取           | ✅ 支持     |
| 转换               | ✅ 支持     |

以上是 DocBits 为此格式提供的步骤。它们不认证数字签名，也不代表已被税务机关或网络接受。上线前请使用您自己贸易伙伴的有代表性文件进行测试。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/indonesia-e-faktur-preview.png" alt="DocBits 中的印度尼西亚 E-Faktur 发票预览"><figcaption><p>印度尼西亚 E-Faktur 发票的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
