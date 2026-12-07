---
description: DocBits 中对乌拉圭 CFE 电子文档的支持（通用、CFE 24、CFE 25 和 e-Factura）
---

# 🇺🇾 乌拉圭 CFE

<!-- edocs-country-scope -->

当乌拉圭供应商以 XML 形式发送电子税务凭证（CFE）时，请使用本页。DocBits 读取该 XML，并将其用于预览和发票字段。本页涵盖通用 CFE 条目、架构版本 24 和 25 以及 e-Factura。

{% hint style="info" %}
请确认文件的 CFE 架构版本并使用匹配的条目。读取文件不会向 DGI 提交任何内容，成功读取的文件也不能证明 DGI 已接受它。
{% endhint %}

| 属性                 | 值                                           |
| -------------------- | -------------------------------------------- |
| **国家/地区**        | 乌拉圭                                       |
| **文档类型**         | 电子发票、电子票据、贷项通知单、借项通知单   |
| **格式**             | XML                                          |
| **标准**             | CFE（Comprobante Fiscal Electrónico）         |

贷项通知单文档类型有单独的页面：[乌拉圭 e-Nota Crédito](uruguay-e-nota-credito.md)。

## 条目与版本

| 准确格式名称        | 含义 | 文档类型 |
| ------------------- | ---- | -------- |
| `URUGUAY CFE`       | 通用条目。CFE 是乌拉圭的电子税务文档标准，由 DGI（Dirección General Impositiva）监管。它涵盖 e-Factura（类型 111）、e-Ticket（类型 101）及其贷项和借项通知单变体。 | 电子发票、电子票据、贷项通知单、借项通知单 |
| `URUGUAY CFE 24`    | 架构版本 24。许多现有文档使用该版本；包含 DGI 要求的字段，例如 CAE（Código de Autorización Electrónico）。 | 电子发票、贷项通知单 |
| `URUGUAY CFE 25`    | 架构版本 25，针对提交给 DGI 的文档更新了验证规则和字段要求。 | 电子发票、贷项通知单 |
| `URUGUAY E-FACTURA` | CFE 内的电子发票文档类型（类型 111），用于已登记 RUT 的实体之间的正式 B2B 交易。 | 电子发票 |

## DocBits 如何处理

对于发票，每个条目都有分类、Transformation、Preview 和 Extraction Paths。[乌拉圭指南](uruguay.md) 列出了准确的配置组件。您可以在 **Settings → Document Processing → Document Types → E-Doc** 下检查或覆盖映射；组织设置优先于默认设置。

## 限制

* 贷项通知单：对于 `URUGUAY E-FACTURA` 和 `URUGUAY E-NOTA CREDITO`，规则列表中仅有贷项通知单的分类条目。未报告针对贷项通知单的专用 Transformation、Preview 或 Extraction Paths 组件。可能适用共享或回退映射，因此在依赖之前请测试一份有代表性的贷项通知单。


## 默认预览

<figure><img src="../../../../../../.gitbook/assets/uruguay-cfe-preview.png" alt="DocBits 中的乌拉圭 CFE 发票预览"><figcaption><p>乌拉圭 CFE 发票的默认 DocBits 预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [乌拉圭指南](uruguay.md)
* [乌拉圭 e-Nota Crédito](uruguay-e-nota-credito.md)
