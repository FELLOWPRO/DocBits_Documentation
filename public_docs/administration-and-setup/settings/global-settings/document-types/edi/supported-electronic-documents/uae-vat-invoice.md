---
description: "DocBits 对 UAE VAT INVOICE 电子文档的支持"
---

# 🇦🇪 阿联酋 VAT 发票

<!-- edocs-country-scope -->

当阿拉伯联合酋长国的供应商发送结构化增值税发票时，请使用本页。DocBits 读取该 XML，并将其用于预览和发票字段。

{% hint style="info" %}
增值税发票映射并不意味着支持阿联酋所有 Peppol 或 PINT 发布版本。请与供应商确认数据载荷；送达集成是单独的事项。
{% endhint %}

| 属性                 | 值                                      |
| -------------------- | --------------------------------------- |
| **国家 / 地区**      | 阿拉伯联合酋长国                         |
| **文档类型**         | 税务发票、简化税务发票                   |
| **格式**             | XML                                     |
| **标准**             | FTA VAT 发票（联邦税务局）               |

UAE VAT 发票是符合联邦税务局（FTA）要求的发票格式。DocBits 处理遵循 FTA VAT 规则的结构化 VAT 发票文档，包括 TRN（税务登记号）识别以及 VAT 计算（例如标准税率 5 %）。

## DocBits 如何处理

DocBits 为该标准提供了专用格式条目（准确名称：`UAE VAT INVOICE`）。对于发票，分类、Transformation、Preview 和 Extraction Paths 均可用。[阿拉伯联合酋长国指南](united-arab-emirates.md) 列出了准确的配置组件。您可以在 **Settings → Document Processing → Document Types → E-Doc** 下检查或覆盖映射；组织设置优先于默认设置。

## 限制

* 贷项通知单：规则列表中没有针对此格式的单独贷项通知单条目。转换可以通过发票映射将文档分类为贷项通知单，因此在依赖之前请测试一份有代表性的贷项通知单。
* 此条目仅记录了 XML 路径，未将 JSON 数据载荷描述为受支持。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/uae-vat-invoice-preview.png" alt="DocBits 中的 UAE VAT 发票预览"><figcaption><p>UAE VAT 发票的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [阿拉伯联合酋长国指南](united-arab-emirates.md)
