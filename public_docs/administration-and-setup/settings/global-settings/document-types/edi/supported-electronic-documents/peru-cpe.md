---
description: "DocBits 对秘鲁 CPE 电子文档的支持（UBL 2.0、UBL 2.1 和 Factura Electrónica）"
---

# 🇵🇪 秘鲁 CPE

当秘鲁供应商以 UBL XML 发送电子支付凭证（CPE）时，请使用本页。DocBits 读取 XML，并将其用于预览和发票字段。本页涵盖条目 CPE、CPE UBL 2.0、CPE UBL 2.1 和 Factura Electrónica。

{% hint style="info" %}
请检查文件声明的 UBL 版本和文档结构，并与下面的条目进行比对。读取文件不会向 SUNAT 提交任何内容，成功读取文件也不能证明 SUNAT 已接受该文件。
{% endhint %}

| 属性                 | 值                                   |
| -------------------- | ------------------------------------- |
| **国家 / 地区**      | 秘鲁                                  |
| **文档类型**         | 发票、贷项通知单、借项通知单          |
| **格式**             | UBL XML（2.0 和 2.1）                 |
| **标准**             | CPE（Comprobante de Pago Electrónico） |

## 条目和版本

| 准确格式名称 | 含义 | 文档类型 |
| --- | --- | --- |
| `PERU CPE` | 通用条目。CPE 是由 SUNAT 监管的秘鲁电子支付凭证标准；DocBits 支持秘鲁电子发票使用的 UBL 2.0 和 2.1 版本。 | 发票、贷项通知单、借项通知单 |
| `PERU CPE UBL 2.0` | 较早的基于 UBL 的格式。SUNAT 已转向 UBL 2.1，但许多现有文档仍使用此版本。 | 发票、贷项通知单、借项通知单 |
| `PERU CPE UBL 2.1` | 当前格式。使用 OASIS UBL 2.1 及秘鲁扩展，用于 RUC 识别、IGV（增值税）计算以及 detracción/retención 预扣。 | 发票、贷项通知单、借项通知单 |
| `PERU FACTURA ELECTRONICA` | SUNAT CPE 系统中的电子发票文档类型（文档类型代码 01，Factura），带有系列号、顺序号和电子签名。 | 发票 |

## DocBits 如何处理

对于发票，每个条目都提供分类、转换、预览和提取路径。[秘鲁指南](peru.md)列出了准确的配置组件。要确定适用哪个条目，请读取文件中的命名空间、架构或自定义标识以及声明的版本。您可以在 **设置 → 文档处理 → 文档类型 → 电子文档** 下检查或覆盖映射；您组织的设置优先于默认设置。

## 限制

* 贷项通知单和借项通知单被列为 CPE 条目的文档类型。规则列表中仅包含发票条目，因此请在依赖之前测试有代表性的贷项通知单和借项通知单。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/peru-cpe-preview.png" alt="DocBits 中的秘鲁 CPE 发票预览"><figcaption><p>秘鲁 CPE 发票的默认 DocBits 预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [秘鲁指南](peru.md)
