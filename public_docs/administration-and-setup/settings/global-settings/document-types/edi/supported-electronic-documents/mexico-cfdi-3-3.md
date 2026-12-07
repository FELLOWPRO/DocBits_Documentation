---
description: "DocBits 对墨西哥 CFDI 3.3 电子文档的支持"
---

# 🇲🇽 墨西哥 CFDI 3.3

本页适用于 3.3 版的墨西哥 CFDI 文件。此版本已被 [CFDI 4.0](mexico-cfdi-4-0.md) 取代；您主要会在历史发票中遇到它。

{% hint style="info" %}
请检查文件的命名空间、版本和 `TipoDeComprobante` 属性，以确定文档类型和版本。不能仅凭负金额识别贷项通知单。读取文件不会向 SAT 提交任何内容，成功读取文件也不能证明 SAT 已接受该文件。
{% endhint %}

| 属性                 | 值                                               |
| -------------------- | -------------------------------------------------- |
| **国家 / 地区**      | 墨西哥                                             |
| **文档类型**         | 发票、贷项通知单、付款收据                          |
| **格式**             | XML                                                |
| **标准**             | CFDI 3.3（Comprobante Fiscal Digital por Internet） |

CFDI 3.3 是墨西哥数字税务收据标准的上一代版本，由 SAT（Servicio de Administración Tributaria）发布。虽然它已被 CFDI 4.0 取代，但许多历史发票仍使用此版本。它包含 UUID（folio fiscal）、RFC 标识符以及 IEPS/IVA 税额计算。

## DocBits 如何处理

DocBits 为此标准提供了专用的格式条目（准确名称：`MEXICO CFDI 3.3`）。对于发票，提供分类、转换、预览和提取路径。[墨西哥指南](mexico.md)列出了准确的配置组件。您可以在 **设置 → 文档处理 → 文档类型 → 电子文档** 下检查或覆盖映射；您组织的设置优先于默认设置。

## 限制

* 贷项通知单：规则列表中没有此格式单独的贷项通知单条目。转换可以通过发票映射对贷项通知单进行分类，因此请在依赖之前测试一份有代表性的贷项通知单。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-3-3-preview.png" alt="DocBits 中的墨西哥 CFDI 3.3 发票预览"><figcaption><p>DocBits 中墨西哥 CFDI 3.3 发票的默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [墨西哥指南](mexico.md)
