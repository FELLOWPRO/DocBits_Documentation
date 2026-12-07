---
description: "Facturae 有通用、3.2、3.2.1 和 3.2.2 条目。"
---

# 西班牙

使用本指南可了解 DocBits 为西班牙配置了哪些电子发票格式、这些条目涵盖哪些版本和语法，以及在设置中的哪个位置可以找到它们。它说明了在测试收到的西班牙电子发票之前应检查什么。

[所有国家和支持范围](README.md)

## 变体与版本限制

Facturae 有通用、3.2、3.2.1 和 3.2.2 条目。

**语法:** XML

请检查命名空间和架构版本。从已签名的 XML 文件中提取数据，本身不会验证其签名，也不能证明已被 FACe 接受。

## 格式与组件

表中的每种格式都配置了全部四个组件（识别、Transformation、Preview 和 Extraction Paths）。文档类型是查找配置时所用的类型。Transformation 仍可通过发票映射将文档分类为贷项通知单，因此请测试一份贷项通知单并检查保存的文档类型。

| 格式 | 文档类型 |
| --- | --- |
| `FACTURAE` | 发票 |
| `FACTURAE 3.2` | 发票 |
| `FACTURAE 3.2.1` | 发票 |
| `FACTURAE 3.2.2` | 发票 |

## 视频演示

这段简短的视频演示了西班牙的格式选择和配置。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_spain/v2/zh.mp4" %}

## 检查组织中的格式

请保留原始 XML（或内嵌 XML 的 PDF），并从中读取声明的版本或业务规范。然后打开 **Settings → Document Processing → Document Types → Invoice → E-Doc**，搜索上表中的准确格式名称。通用流程（包括测试和安全激活）请参阅[检查组织中的格式](README.md#检查组织中的格式)。组件的含义请参阅[正确理解支持矩阵](README.md#正确理解支持矩阵)。

## 相关格式参考

- [🇪🇸 FACTURAE](facturae.md)
