---
description: "目录列出了 EHF Invoice 3.0，以及 EHF Order、Order Response 和 Despatch Advice。"
---

# 挪威

本指南说明 DocBits 为挪威配置了哪些电子发票格式、这些条目涵盖哪些版本和语法，以及它们在设置中的位置。同时说明在测试收到的挪威电子发票之前需要检查什么。

[所有国家和支持范围](README.md)

## 变体与版本限制

目录列出了 EHF Invoice 3.0，以及 EHF Order、Order Response 和 Despatch Advice。

**语法:** UBL XML

请根据实际业务文档选择映射。订单或发货通知不是发票。

## 格式和组件

该表中的每种格式都配置了全部四个组件（识别、转换、预览和提取路径）。文档类型是查找配置时所用的类型。转换仍可通过发票映射将文档分类为贷项通知单，因此请测试一份贷项通知单并检查保存的文档类型。

| 格式 | 文档类型 |
| --- | --- |
| `EHF DESPATCH ADVICE` | 送货单 |
| `EHF INVOICE 3.0` | 发票 |
| `EHF ORDER` | 采购订单 |
| `EHF ORDER RESPONSE` | 订单确认 |

## 视频演示

本短视频介绍挪威的格式选择和配置。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_norway/v2/zh.mp4" %}

## 检查组织中的格式

请保留原始 XML（或内嵌 XML 的 PDF），并从中读取声明的版本或业务规范。然后打开 **设置 → 文档处理 → 文档类型 → 发票 → 电子文档**，搜索上表中的准确格式名称。通用流程（包括测试和安全激活）请参阅[检查组织中的格式](README.md#检查组织中的格式)。各组件的含义请参阅[正确理解支持矩阵](README.md#正确理解支持矩阵)。

## 相关格式参考

* [🇳🇴 EHF INVOICE 3.0](ehf-invoice-3-0.md)
