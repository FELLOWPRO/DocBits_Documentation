---
description: "DocBits 中对台湾 eGUI 电子文档的支持"
---

# 🇹🇼 台湾 eGUI

<!-- edocs-country-scope -->

当您以 XML 形式收到台湾政府统一发票（eGUI）时，请使用本页。DocBits 读取该 XML，并将其用于预览和发票字段。

{% hint style="info" %}
该条目将 eGUI 作为不带版本号的单一格式系列。请检查文件的实际 XML 架构，并测试有代表性的电子发票。
{% endhint %}

| 属性                 | 值                                             |
| -------------------- | -------------------------------------------- |
| **国家 / 地区**      | 台湾                                         |
| **文档类型**         | 发票（统一发票）、贷项通知单                    |
| **格式**             | XML                                          |
| **标准**             | eGUI（电子政府统一发票）                       |

台湾 eGUI 是由财政部运营的电子政府统一发票系统。它是台湾所有商业交易的强制性电子发票标准，发票存储在政府平台上，并通过唯一的发票号码格式进行识别。

## DocBits 如何处理

DocBits 为该标准提供了专用格式条目（准确名称：`TAIWAN EGUI`）。对于发票，分类、Transformation、Preview 和 Extraction Paths 均可用。[台湾指南](taiwan.md) 列出了准确的配置组件。您可以在 **Settings → Document Processing → Document Types → E-Doc** 下检查或覆盖映射；组织设置优先于默认设置。

## 限制

* 贷项通知单：规则列表中没有针对此格式的单独贷项通知单条目。转换可以通过发票映射将文档分类为贷项通知单，因此在依赖之前请测试一份有代表性的贷项通知单。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/taiwan-egui-preview.png" alt="DocBits 中的台湾 eGUI 发票预览"><figcaption><p>台湾 eGUI 发票的默认 DocBits 预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)</final
* [台湾指南](taiwan.md)
