---
description: "DocBits 对巴拉圭 SIFEN 电子文档的支持（DTE、SIFEN 和 SIFEN 150）"
---

# 🇵🇾 巴拉圭 SIFEN

当巴拉圭供应商以 XML 发送电子发票时，请使用本页。DocBits 读取 XML，并将其用于预览和发票字段。本页涵盖条目 DTE、SIFEN 和 SIFEN 150。

{% hint style="info" %}
这三个条目不可互换，因此请检查哪一个与您的文件匹配。读取文件不会向 SIFEN 提交任何内容，成功读取文件也不能证明 SIFEN 已接受该文件。
{% endhint %}

| 属性                 | 值                                                         |
| -------------------- | ------------------------------------------------------------- |
| **国家 / 地区**       | 巴拉圭                                                      |
| **文档类型**          | 发票、贷项通知单、借项通知单、预扣税凭证                 |
| **格式**             | XML                                                           |
| **标准**             | SIFEN（Sistema Integrado de Facturación Electrónica Nacional）/ DTE（Documento Tributario Electrónico） |

## 条目和版本

| 准确格式名称 | 含义 | 文档类型 |
| --- | --- | --- |
| `PARAGUAY DTE` | 巴拉圭电子税务文档（DTE），由税务国务次长办公室（Subsecretaría de Estado de Tributación，SET）监管。涵盖带有 RUC 税务识别号和税种的电子发票及贷项通知单。 | 发票、贷项通知单 |
| `PARAGUAY SIFEN` | SIFEN 是由 SET 运营的国家综合电子开票系统。电子文档提交至 SIFEN 进行验证，并获得唯一的控制码（CDC）。 | 发票、贷项通知单、借项通知单、预扣税凭证 |
| `PARAGUAY SIFEN 150` | SIFEN 的架构版本 150，具有更新的验证规则和字段要求。 | 发票、贷项通知单 |

## DocBits 如何处理

对于发票，每个条目都提供分类、转换、预览和提取路径。[巴拉圭指南](paraguay.md)列出了准确的配置组件。您可以在 **设置 → 文档处理 → 文档类型 → 电子文档** 下检查或覆盖映射；您组织的设置优先于默认设置。

## 限制

* 贷项通知单：对于 `PARAGUAY DTE` 和 `PARAGUAY SIFEN`，规则列表中只有贷项通知单的分类条目，而 `PARAGUAY SIFEN 150` 没有。未报告贷项通知单的专用转换、预览或提取组件。可能适用共享或回退映射，因此请在依赖之前测试一份有代表性的贷项通知单。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/paraguay-sifen-preview.png" alt="DocBits 中的巴拉圭 SIFEN 发票预览"><figcaption><p>巴拉圭 SIFEN 发票的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [巴拉圭指南](paraguay.md)
