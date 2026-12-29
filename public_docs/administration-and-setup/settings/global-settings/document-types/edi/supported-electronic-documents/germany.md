---
description: "XRechnung 从 1.0 到 3.0.2 共有十三个版本，每个版本均有 CII 和 UBL 条目（26 个版本和语法名称），最后三个版本另有 CII 贷项通知单条目。ZUGFeRD 包含早期业务规范，以及 2.5 的 CII 和 UBL 条目。"
---

# 德国

本指南说明 DocBits 为德国配置了哪些电子发票格式、这些条目涵盖哪些版本和语法，以及它们在设置中的位置。同时说明在测试收到的德国电子发票之前需要检查什么。

[所有国家和支持范围](README.md)

## 变体与版本限制

XRechnung 从 1.0 到 3.0.2 共有十三个版本名称，每个版本均有 CII 和 UBL 条目。ZUGFeRD 包含早期业务规范，以及 2.5 的 CII 和 UBL 条目。

**语法:** CII / UBL / PDF + XML

语法、发布版本和业务规范是不同的选择。不要根据共用的 1p0 标记推断 Factur-X 发布版本。

## 格式和组件

该表中的每种格式都配置了全部四个组件（识别、转换、预览和提取路径）。文档类型是查找配置时所用的类型。转换仍可通过发票映射将文档分类为贷项通知单，因此请测试一份贷项通知单并检查保存的文档类型。

### XRechnung

XRechnung 是德国面向公共机构及其供应商的电子发票标准。它以 EN 16931 为基础，提供 **CII** 和 **UBL** 两种语法。DocBits 为下列每个版本的两种语法都提供了格式名称（共 26 个）。对于 3.0、3.0.1 和 3.0.2 版本，CII 格式还有单独的贷项通知单条目，共 29 个。

| 版本 | 说明 | CII | UBL | CII 贷项通知单 | 实用说明 |
| --- | --- | --- | --- | --- | --- |
| 1.0 | 早期版本 | 是 | 是 | - | 为历史文档保留。 |
| 1.1 | 早期版本 | 是 | 是 | - | 为历史文档保留。 |
| 1.2 | 早期版本 | 是 | 是 | - | 为历史文档保留。 |
| 1.2.1 | 早期版本 | 是 | 是 | - | 为历史文档保留。 |
| 1.2.2 | 早期版本 | 是 | 是 | - | 为历史文档保留。 |
| 2.0 | 重大重构，更新了验证规则 | 是 | 是 | - | 上一代。 |
| 2.0.1 | 2.0 的错误修复版本 | 是 | 是 | - | 上一代。 |
| 2.1 | 增强的 Schematron 验证规则 | 是 | 是 | - | 上一代。 |
| 2.2 | 新增业务规则 | 是 | 是 | - | 上一代。 |
| 2.3 | 与 Peppol 对齐 | 是 | 是 | - | 上一代。 |
| 3.0 | 当前一代，与最新的 EN 16931 更新保持一致 | 是 | 是 | 是 | 新文档请使用此版本，除非您的供应商发送的是更早的版本。 |
| 3.0.1 | 3.0 的维护版本（修正、更新的业务规则和 Schematron 验证） | 是 | 是 | 是 | 与 3.0 属于同一系列。 |
| 3.0.2 | 3.0 的维护版本（修正、更新的业务规则和 Schematron 验证） | 是 | 是 | 是 | 与 3.0 属于同一系列。 |

供应商使用的版本在 XML 内部声明（自定义标识）。查找匹配的格式名称时，请使用文件中的版本，而不是您预期的版本。您在设置中搜索的格式名称形式为 `XRECHNUNG <版本> <CII 或 UBL>`，例如 `XRECHNUNG 3.0.2 UBL`。

字段映射和配置请参阅 [XRechnung 概览](../xrechnung/README.md)和 [XRechnung 字段映射](../xrechnung/mapping-xrechnung-in-docbits/README.md)。

#### 默认预览

<figure><img src="../../../../../../.gitbook/assets/xrechnung-cii-preview.png" alt="CII 语法 XRechnung 发票的 DocBits 默认预览"><figcaption><p>XRechnung CII 发票的 DocBits 默认预览（所有版本的预览布局相同）。</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/xrechnung-ubl-preview.png" alt="UBL 语法 XRechnung 发票的 DocBits 默认预览"><figcaption><p>XRechnung UBL 发票的 DocBits 默认预览（所有版本的预览布局相同）。</p></figcaption></figure>

### XRechnung 订单文档

| 格式 | 文档类型 |
| --- | --- |
| `XRECHNUNG ORDER` | 采购订单 |
| `XRECHNUNG ORDER RESPONSE` | 订单确认 |

### ZUGFeRD 及其他

| 格式 | 文档类型 |
| --- | --- |
| `EDNA UTILITY CII` | 发票 |
| `ZUGFERD 1.0 BASIC` | 发票 |
| `ZUGFERD 1.0 COMFORT` | 发票 |
| `ZUGFERD 1.0 EXTENDED` | 发票 |
| `ZUGFERD 2.2` | 发票 |
| `ZUGFERD 2.3.2` | 发票 |
| `ZUGFERD 2.4` | 发票 |
| `ZUGFERD 2.5 CII` | 发票 |
| `ZUGFERD 2.5 UBL` | 发票 |

<details>

<summary>其他配置名称</summary>

这些名称有配置条目，但没有独立的识别规则。通用格式系列或更细化的格式识别可能会选中兼容的处理路径。仅有这些条目，并不能证明系统能够自动检测相应发布版本或业务规范。

* `ZUGFERD 1.0`
* `ZUGFERD 2.1 BASIC`
* `ZUGFERD 2.1 BASIC WL`
* `ZUGFERD 2.1 EN16931`
* `ZUGFERD 2.1 EXTENDED`
* `ZUGFERD 2.1 MINIMUM`
* `ZUGFERD 2.2 BASIC`
* `ZUGFERD 2.2 BASIC WL`
* `ZUGFERD 2.2 EN16931`
* `ZUGFERD 2.2 EXTENDED`
* `ZUGFERD 2.2 MINIMUM`
* `ZUGFERD 2.3`
* `ZUGFERD 2.3 BASIC`
* `ZUGFERD 2.3 BASIC WL`
* `ZUGFERD 2.3 EN16931`
* `ZUGFERD 2.3 EXTENDED`
* `ZUGFERD 2.3 MINIMUM`
* `ZUGFERD 2.3.2 BASIC`
* `ZUGFERD 2.3.2 BASIC WL`
* `ZUGFERD 2.3.2 EN16931`
* `ZUGFERD 2.3.2 EXTENDED`
* `ZUGFERD 2.3.2 MINIMUM`
* `ZUGFERD 2.4 BASIC`
* `ZUGFERD 2.4 BASIC WL`
* `ZUGFERD 2.4 EN16931`
* `ZUGFERD 2.4 EXTENDED`
* `ZUGFERD 2.4 MINIMUM`
* `ZUGFERD 2.5 CII BASIC`
* `ZUGFERD 2.5 CII BASIC WL`
* `ZUGFERD 2.5 CII EN16931`
* `ZUGFERD 2.5 CII EXTENDED`
* `ZUGFERD 2.5 CII MINIMUM`
* `ZUGFERD 2.5 UBL BASIC`
* `ZUGFERD 2.5 UBL BASIC WL`
* `ZUGFERD 2.5 UBL EN16931`
* `ZUGFERD 2.5 UBL EXTENDED`
* `ZUGFERD 2.5 UBL MINIMUM`

</details>

有关 Factur-X 和 ZUGFeRD 版本号的规则，请参阅 [Factur-X / ZUGFeRD：不要臆测发布版本](README.md#factur-x--zugferd不要臆测发布版本)。

## 视频演示

本短视频介绍德国的格式选择和配置。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_germany/v2/zh.mp4" %}

## 检查组织中的格式

请保留原始 XML（或内嵌 XML 的 PDF），并从中读取声明的版本或业务规范。然后打开 **设置 → 文档处理 → 文档类型 → 发票 → 电子文档**，搜索上表中的准确格式名称。通用流程（包括测试和安全激活）请参阅[检查组织中的格式](README.md#检查组织中的格式)。各组件的含义请参阅[正确理解支持矩阵](README.md#正确理解支持矩阵)。

## 相关格式参考

<details>

<summary>各格式详细页面</summary>

* [🇩🇪 XRECHNUNG，所有版本 1.0 至 3.0.2（CII 和 UBL）](germany.md#xrechnung)
* [ZUGFeRD 概览与配置](../zugferd/README.md)
* [🇩🇪 ZUGFERD 1.0](zugferd-1-0.md)
* [🇩🇪 ZUGFERD 2.2](zugferd-2-2.md)
* [🇩🇪 ZUGFERD 2.3](zugferd-2-3.md)
* [🇩🇪 ZUGFERD 2.3.2](zugferd-2-3-2.md)
* [🇩🇪 ZUGFERD 2.5](zugferd-2-5.md)

</details>
