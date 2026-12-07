---
description: "Turkey E-Fatura 和 E-Arsiv 是独立配置的格式系列。"
---

# 土耳其

本页列出 DocBits 已配置的土耳其电子文档格式、可在 Settings 中搜索的准确格式名称，以及每种格式存在哪些配置组件。如何检查和测试格式，请参阅[概述](README.md#检查组织中的格式)。

[所有国家和支持范围](README.md)

## 国家说明视频

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_turkey/v2/zh.mp4" %}

[字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_turkey/v2/zh.vtt)

## 变体与版本限制

Turkey E-Fatura 和 E-Arsiv 是独立配置的格式系列。

**语法:** UBL XML

请检查原始业务规范和文档结构。格式系列名称不能确定所有 UBL-TR 发布版本，也不能证明已通过税务平台送达。

这些表格反映了 2026 年 10 月的一次配置检查。它们列出可用的规则和配置组件，并不代表对所有文件、法律要求或生产部署的认证。请参阅[如何阅读组件矩阵](README.md#阅读国家页面上的组件矩阵)。

## 已检查的规则和组件矩阵

| 准确格式名称 | 文档类型 | 可用组件（C / T / P / E） |
| --- | --- | --- |
| `TURKEY E-ARSIV` | `INVOICE` | C / T / P / E |
| `TURKEY E-FATURA` | `INVOICE` | C / T / P / E |

C = 分类，T = Transformation，P = Preview，E = Extraction Paths。短横线表示未报告该格式和文档类型的专用组件。详情：[阅读组件矩阵](README.md#阅读国家页面上的组件矩阵)。

## 在 DocBits 中查找映射

<figure><img src="../../../../../../.gitbook/assets/edocs-support-turkey-zh.png" alt="Settings 中的 E-Doc 列表，显示 TURKEY E-FATURA 及其配置组件"><figcaption><p>E-Doc 列表中的代表性格式及其配置组件。其他版本列于矩阵中。</p></figcaption></figure>

## 上线前测试

在依赖某种格式之前，请先测试有代表性的原始文件，具体方法请参阅[检查组织中的格式](README.md#检查组织中的格式)和[验收检查](../credit-note-recognized-as-invoice.md)。

## 相关格式参考

- [🇹🇷 土耳其 E-ARSIV](turkey-e-arsiv.md)
- [🇹🇷 土耳其 E-FATURA](turkey-e-fatura.md)
