---
description: "Uruguay CFE 有通用、24 和 25 条目。目录还列出了 E-Factura 和 E-Nota Credito。"
---

# 乌拉圭

本页列出 DocBits 已配置的乌拉圭电子文档格式、可在 Settings 中搜索的准确格式名称，以及每种格式存在哪些配置组件。如何检查和测试格式，请参阅[概述](README.md#检查组织中的格式)。

[所有国家和支持范围](README.md)

## 国家说明视频

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/zh.mp4" %}

[字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/zh.vtt)

## 变体与版本限制

Uruguay CFE 有通用、24 和 25 条目。目录还列出了 E-Factura 和 E-Nota Credito。

**语法:** XML

在所检查的状态中，贷项通知单条目缺少专用提取组件包。请确认 CFE 版本，以及实际生效的发票或贷项通知单映射。

这些表格反映了 2026 年 10 月的一次配置检查。它们列出可用的规则和配置组件，并不代表对所有文件、法律要求或生产部署的认证。请参阅[如何阅读组件矩阵](README.md#阅读国家页面上的组件矩阵)。

## 已检查的规则和组件矩阵

| 准确格式名称 | 文档类型 | 可用组件（C / T / P / E） |
| --- | --- | --- |
| `URUGUAY E-FACTURA` | `CREDIT_NOTE` | C / — / — / — |
| `URUGUAY E-NOTA CREDITO` | `CREDIT_NOTE` | C / — / — / — |
| `URUGUAY CFE` | `INVOICE` | C / T / P / E |
| `URUGUAY CFE 24` | `INVOICE` | C / T / P / E |
| `URUGUAY CFE 25` | `INVOICE` | C / T / P / E |
| `URUGUAY E-FACTURA` | `INVOICE` | C / T / P / E |

C = 分类，T = Transformation，P = Preview，E = Extraction Paths。短横线表示未报告该格式和文档类型的专用组件。详情：[阅读组件矩阵](README.md#阅读国家页面上的组件矩阵)。

## 在 DocBits 中查找映射

<figure><img src="../../../../../../.gitbook/assets/edocs-support-uruguay-zh.png" alt="Settings 中的 E-Doc 列表，显示 URUGUAY CFE 25 及其配置组件"><figcaption><p>E-Doc 列表中的代表性格式及其配置组件。其他版本列于矩阵中。</p></figcaption></figure>

## 上线前测试

在依赖某种格式之前，请先测试有代表性的原始文件，具体方法请参阅[检查组织中的格式](README.md#检查组织中的格式)和[验收检查](../credit-note-recognized-as-invoice.md)。

## 相关格式参考

- [🇺🇾 乌拉圭 CFE](uruguay-cfe.md)
- [🇺🇾 乌拉圭 E-NOTA CREDITO](uruguay-e-nota-credito.md)
