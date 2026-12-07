---
description: "DocBits 中的土耳其 E-ARSIV 电子文档支持"
---

# 🇹🇷 土耳其 E-ARSIV

<!-- edocs-country-scope -->

当您从土耳其收到 e-Arşiv 发票时，请使用本页。DocBits 读取 UBL-TR XML，并将其用于预览和发票字段。

{% hint style="info" %}
该条目未指明具体的 UBL-TR 发布版本，请检查文件的业务规范和文档结构。读取文件不会向 GİB 提交任何内容，成功读取的文件也不能证明 GİB 已接受它。
{% endhint %}

| 属性                 | 值                                            |
| -------------------- | --------------------------------------------- |
| **国家 / 地区**      | 土耳其                                        |
| **文档类型**         | 存档发票                                      |
| **格式**             | UBL-TR XML                                    |
| **标准**             | e-Arşiv Fatura（GİB - 税务管理局）             |
| **接收方**           | 未在 e-Fatura 系统注册                         |

土耳其 e-Arşiv（电子存档）用于向未在土耳其 e-Fatura 系统注册的接收方开具发票。e-Arşiv 发票存储在 GİB（Gelir İdaresi Başkanlığı）平台上，并可通过 PDF 或纸质形式交付给接收方。DocBits 处理 UBL-TR XML 格式。

## DocBits 如何处理

DocBits 为该标准提供了专用格式条目（准确名称：`TURKEY E-ARSIV`）。对于发票，分类、Transformation、Preview 和 Extraction Paths 均可用。[土耳其指南](turkey.md) 列出了准确的配置组件。您可以在 **Settings → Document Processing → Document Types → E-Doc** 下检查或覆盖映射；组织设置优先于默认设置。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/turkey-e-arsiv-preview.png" alt="DocBits 中的土耳其 E-Arsiv 发票预览"><figcaption><p>土耳其 E-Arsiv 发票的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [土耳其指南](turkey.md)
* [土耳其 E-FATURA](turkey-e-fatura.md)
