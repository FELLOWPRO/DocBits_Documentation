---
description: "ebInterface 4.3、5.0、6.0 和 6.1 各有独立条目。"
---

# 奥地利

使用本指南可了解 DocBits 为奥地利配置了哪些电子发票格式、这些条目涵盖哪些版本和语法，以及在设置中的哪里可以找到它们。它会告诉您，在测试收到的奥地利电子发票之前应检查什么。

[所有国家和支持范围](README.md)

## 变体与版本限制

ebInterface 4.3、5.0、6.0 和 6.1 各有独立条目。

**语法：**XML

请将 XML 命名空间与已配置的版本匹配。不同的命名空间可能需要另一套映射。

## 格式和组件

表中的每种格式均已配置全部四个组件（识别、转换、预览和提取路径）。文档类型是查找配置时所用的类型。转换仍可通过发票映射对贷项通知单进行分类，因此请测试一份贷项通知单并检查已保存的文档类型。

| 格式 | 文档类型 |
| --- | --- |
| `EBINTERFACE 4.3` | 发票 |
| `EBINTERFACE 5.0` | 发票 |
| `EBINTERFACE 6.0` | 发票 |
| `EBINTERFACE 6.1` | 发票 |

## 视频演示

这段简短的视频介绍了奥地利的格式选择和配置。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_austria/v2/zh.mp4" %}

## 检查组织中的格式

保留原始 XML（或内嵌 XML 的 PDF），并从中读取声明的版本或业务规范。然后打开 **设置 → 文档处理 → 文档类型 → Invoice → 电子文档**，搜索上表中的准确格式名称。通用流程（包括测试和安全激活）请参阅[检查组织中的格式](README.md#检查组织中的格式)。各组件的含义请参阅[正确理解支持矩阵](README.md#正确理解支持矩阵)。

## 相关格式参考

- [🇦🇹 奥地利 EBINTERFACE](austria-ebinterface.md)
