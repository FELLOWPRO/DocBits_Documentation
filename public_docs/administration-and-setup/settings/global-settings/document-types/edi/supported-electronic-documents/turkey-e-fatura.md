---
description: "DocBits 对土耳其 E-FATURA 电子文档的支持"
---

# 🇹🇷 土耳其 E-FATURA

<!-- edocs-country-scope -->

当您从已注册的土耳其纳税人处收到 e-Fatura 发票时，请使用本页。DocBits 读取 UBL-TR XML，并将其用于预览和发票字段。

{% hint style="info" %}
该条目未指明具体的 UBL-TR 发布版本，请检查文件的业务规范和文档结构。读取文件不会向 GİB 提交任何内容，成功读取的文件也不能证明 GİB 已接受它。
{% endhint %}

| 属性 | 值 |
| -------------------- | --------------------------------------- |
| **国家 / 地区** | 土耳其 |
| **文档类型** | 发票、贷项通知单 |
| **格式** | UBL-TR XML |
| **标准** | e-Fatura（GİB - 税务管理局） |
| **接收方** | 已注册的 e-Fatura 纳税人 |

土耳其 e-Fatura 是 GİB（税务管理局）针对已注册纳税人之间 B2B 交易规定的主要电子发票标准。发票通过注册的集成商和 GİB 平台交换。该格式采用 UBL-TR，这是土耳其本地化版本的 UBL，并包含用于 TCKN/VKN 纳税人识别的土耳其专用字段。

## DocBits 如何处理

DocBits 为该标准提供了专用格式条目（准确名称：`TURKEY E-FATURA`）。对于发票，分类、Transformation、Preview 和 Extraction Paths 均可用。[土耳其指南](turkey.md) 列出了准确的配置组件。您可以在 **Settings → Document Processing → Document Types → E-Doc** 下检查或覆盖映射；组织设置优先于默认设置。

## 限制

* 贷项通知单：规则列表中没有针对此格式的单独贷项通知单条目。转换可以通过发票映射将文档分类为贷项通知单，因此在依赖之前请测试一份有代表性的贷项通知单。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/turkey-e-fatura-preview.png" alt="DocBits 中的土耳其 E-Fatura 发票预览"><figcaption><p>DocBits 中土耳其 E-Fatura 发票的默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [土耳其指南](turkey.md)
* [土耳其 E-ARSIV](turkey-e-arsiv.md)
