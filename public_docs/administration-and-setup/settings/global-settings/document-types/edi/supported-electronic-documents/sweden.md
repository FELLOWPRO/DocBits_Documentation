---
description: "Svefaktura 1.0 是明确列出的瑞典条目。"
---

# 瑞典

使用本指南可了解 DocBits 为瑞典配置了哪些电子发票格式、这些条目涵盖哪些版本和语法，以及在设置中的哪个位置可以找到它们。它说明了在测试收到的瑞典电子发票之前应检查什么。

[所有国家和支持范围](README.md)

## 变体与版本限制

Svefaktura 1.0 是明确列出的瑞典条目。

**语法:** XML

请区分这个早期格式系列与 Peppol BIS Billing 3.0，并确认接收方要求的业务规范。

## 格式与组件

表中的每种格式都配置了全部四个组件（识别、Transformation、Preview 和 Extraction Paths）。文档类型是查找配置时所用的类型。Transformation 仍可通过发票映射将文档分类为贷项通知单，因此请测试一份贷项通知单并检查保存的文档类型。

| 格式 | 文档类型 |
| --- | --- |
| `SVEFAKTURA 1.0` | 发票 |

## 视频演示

这段简短的视频演示了瑞典的格式选择和配置。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_sweden/v2/zh.mp4" %}

## 检查组织中的格式

请保留原始 XML（或内嵌 XML 的 PDF），并从中读取声明的版本或业务规范。然后打开 **Settings → Document Processing → Document Types → Invoice → E-Doc**，搜索上表中的准确格式名称。通用流程（包括测试和安全激活）请参阅[检查组织中的格式](README.md#检查组织中的格式)。组件的含义请参阅[正确理解支持矩阵](README.md#正确理解支持矩阵)。

## 相关格式参考

- [🇸🇪 SVEFAKTURA 1.0](svefaktura-1-0.md)
