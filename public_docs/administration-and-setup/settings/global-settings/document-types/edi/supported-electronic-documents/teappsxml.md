---
description: "DocBits 对 TEAPPSXML 电子文档的支持"
---

# 🇫🇮 TEAPPSXML

<!-- edocs-country-scope -->

当芬兰供应商以 TEAPPSXML 发送发票时，请使用本页。DocBits 读取该 XML，并将其用于预览和发票字段。

{% hint style="info" %}
TEAPPSXML 条目未指明发布版本。在依赖该映射之前，请检查原始文件的版本。
{% endhint %}

| 属性                 | 值                   |
| -------------------- | -------------------- |
| **国家 / 地区**      | 芬兰                 |
| **文档类型**         | 发票、贷项通知单     |
| **格式**             | XML                  |
| **标准**             | TEAPPSXML            |

TEAPPSXML 是一种芬兰 XML 发票格式。它与 Finvoice 1.3、2.0、2.01 和 3.0 版并列列出，后者各有独立条目；请参阅芬兰指南。

## DocBits 如何处理

DocBits 为该标准提供了专用格式条目（准确名称：`TEAPPSXML`）。对于发票，分类、Transformation、Preview 和 Extraction Paths 均可用。[芬兰指南](finland.md) 列出了准确的配置组件。您可以在 **Settings → Document Processing → Document Types → E-Doc** 下检查或覆盖映射；组织设置优先于默认设置。

## 限制

* 贷项通知单：规则列表中没有针对此格式的单独贷项通知单条目。转换可以通过发票映射将文档分类为贷项通知单，因此在依赖之前请测试一份有代表性的贷项通知单。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/finland-teappsxml-preview.png" alt="DocBits 中的 TEAPPSXML 发票预览"><figcaption><p>DocBits 中芬兰 TEAPPSXML 发票的默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [芬兰指南](finland.md)
