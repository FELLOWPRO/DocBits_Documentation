---
description: "Factur-X 既有通用条目，也有具体发布版本的条目，包括 1.0.05、1.08 和 1.09。VRBL FR CIUS 1.0 为独立条目。"
---

# 法国

本指南说明 DocBits 为法国配置了哪些电子发票格式、这些条目涵盖哪些版本和语法，以及它们在设置中的位置。同时说明在测试收到的法国电子发票之前需要检查什么。

[所有国家和支持范围](README.md)

## 变体与版本限制

Factur-X 既有通用条目，也有具体发布版本的条目，包括 1.0.05、1.08 和 1.09。VRBL FR CIUS 1.0 为独立条目。

**语法:** CII / PDF + XML

XML 标记 1p0 和 Factur-X XMP Version 1.0 无法确定发布版本。版本未知时，请保留通用名称。

## 格式和组件

该表中的每种格式都配置了全部四个组件（识别、转换、预览和提取路径）。文档类型是查找配置时所用的类型。转换仍可通过发票映射将文档分类为贷项通知单，因此请测试一份贷项通知单并检查保存的文档类型。

| 格式 | 文档类型 |
| --- | --- |
| `FACTURX` | 发票 |
| `FACTURX 1.0.05 - ZUGFERD 2.1` | 发票 |
| `FACTURX 1.0.05 BASIC` | 发票 |
| `FACTURX 1.0.05 EN16931` | 发票 |
| `FACTURX 1.0.05 EXTENDED` | 发票 |
| `FACTURX 1.08 - ZUGFERD 2.4` | 发票 |
| `FACTURX 1.09 - ZUGFERD 2.5` | 发票 |
| `VRBL FR CIUS 1.0` | 发票 |

<details>

<summary>其他配置名称</summary>

这些名称有配置条目，但没有独立的识别规则。通用格式系列或更细化的格式识别可能会选中兼容的处理路径。仅有这些条目，并不能证明系统能够自动检测相应发布版本或业务规范。

* `FACTURX 1.0.05 BASIC WL`
* `FACTURX 1.0.05 MINIMUM`
* `FACTURX 1.0.06 BASIC`
* `FACTURX 1.0.06 BASIC WL`
* `FACTURX 1.0.06 EN16931`
* `FACTURX 1.0.06 EXTENDED`
* `FACTURX 1.0.06 MINIMUM`
* `FACTURX 1.0.07 BASIC`
* `FACTURX 1.0.07 BASIC WL`
* `FACTURX 1.0.07 EN16931`
* `FACTURX 1.0.07 EXTENDED`
* `FACTURX 1.0.07 MINIMUM`
* `FACTURX 1.0.07.2 - ZUGFERD 2.3.2`
* `FACTURX 1.0.07.2 BASIC`
* `FACTURX 1.0.07.2 BASIC WL`
* `FACTURX 1.0.07.2 EN16931`
* `FACTURX 1.0.07.2 EXTENDED`
* `FACTURX 1.0.07.2 MINIMUM`
* `FACTURX 1.08 BASIC`
* `FACTURX 1.08 BASIC WL`
* `FACTURX 1.08 EN16931`
* `FACTURX 1.08 EXTENDED`
* `FACTURX 1.08 MINIMUM`
* `FACTURX 1.09 BASIC`
* `FACTURX 1.09 BASIC WL`
* `FACTURX 1.09 EN16931`
* `FACTURX 1.09 EXTENDED`
* `FACTURX 1.09 MINIMUM`

</details>

有关 Factur-X 和 ZUGFeRD 版本号的规则，请参阅 [Factur-X / ZUGFeRD：不要臆测发布版本](README.md#factur-x--zugferd不要臆测发布版本)。

## 视频演示

本短视频介绍法国的格式选择和配置。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_france/v2/zh.mp4" %}

## 检查组织中的格式

请保留原始 XML（或内嵌 XML 的 PDF），并从中读取声明的版本或业务规范。然后打开 **设置 → 文档处理 → 文档类型 → 发票 → 电子文档**，搜索上表中的准确格式名称。通用流程（包括测试和安全激活）请参阅[检查组织中的格式](README.md#检查组织中的格式)。各组件的含义请参阅[正确理解支持矩阵](README.md#正确理解支持矩阵)。

## 相关格式参考

* [🇫🇷 FACTURX](facturx.md)
* [🇫🇷 FACTUR-X 1.09 - ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md)
