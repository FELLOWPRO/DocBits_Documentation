---
description: "PINT A-NZ 有与新西兰共用的发票和贷项通知单规则条目。"
---

# 澳大利亚

使用本指南可了解 DocBits 为澳大利亚配置了哪些电子发票格式、这些条目涵盖哪些版本和语法，以及在设置中的哪里可以找到它们。它会告诉您，在测试收到的澳大利亚电子发票之前应检查什么。

[所有国家和支持范围](README.md)

## 变体与版本限制

PINT A-NZ 有与新西兰共用的发票和贷项通知单规则条目。

**语法：**UBL XML

活动的格式系列名称没有固定的 PINT 发布版本号。请检查自定义标识和业务规范标识；网络送达需要单独的集成。

## 格式和组件

表中的每种格式均已配置全部四个组件（识别、转换、预览和提取路径）。文档类型是查找配置时所用的类型。转换仍可通过发票映射对贷项通知单进行分类，因此请测试一份贷项通知单并检查已保存的文档类型。

| 格式 | 文档类型 |
| --- | --- |
| `PINT A-NZ` | 贷项通知单 |
| `PINT A-NZ` | 发票 |

## 视频演示

这段简短的视频介绍了澳大利亚的格式选择和配置。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_australia/v2/zh.mp4" %}

## 检查组织中的格式

保留原始 XML（或内嵌 XML 的 PDF），并从中读取声明的版本或业务规范。然后打开 **设置 → 文档处理 → 文档类型 → Invoice → 电子文档**，搜索上表中的准确格式名称。通用流程（包括测试和安全激活）请参阅[检查组织中的格式](README.md#检查组织中的格式)。各组件的含义请参阅[正确理解支持矩阵](README.md#正确理解支持矩阵)。

## 相关格式参考

- [🇦🇺 AUNZ PINT](aunz-pint.md)
- [🇦🇺 AUNZ PINT SELF-BILLING](aunz-pint-self-billing.md)
- [🇦🇺 PINT A-NZ](pint-a-nz.md)
