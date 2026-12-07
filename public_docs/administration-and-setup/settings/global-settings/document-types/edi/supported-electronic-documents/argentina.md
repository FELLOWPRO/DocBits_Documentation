---
description: "Argentina AFIP 和 Factura Electronica 是已配置的名称。"
---

# 阿根廷

本页面列出 DocBits 已配置的阿根廷电子文档格式、在设置中应搜索的准确格式名称，以及每种格式存在哪些配置组件。如何检查和测试某种格式，请参阅[概述](README.md#检查组织中的格式)。

[所有国家和支持范围](README.md)

## 国家说明视频

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_argentina/v2/zh.mp4" %}

[字幕（WebVTT）](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_argentina/v2/zh.vtt)

## 变体与版本限制

Argentina AFIP 和 Factura Electronica 是已配置的名称。

**语法：**XML

贷项通知单分类条目已存在，但没有专用的提取组件包。请验证实际生效的映射，并使用真实的贷项通知单样例进行测试。

这些表格反映 2026 年 10 月的配置检查结果。它们列出可用的规则和配置组件，并不代表对所有文件、法律要求或生产部署的认证。请参阅[如何阅读组件矩阵](README.md#阅读国家页面上的组件矩阵)。

## 已检查的规则和组件矩阵

| 准确格式名称 | 文档类型 | 可用组件（C / T / P / E） |
| --- | --- | --- |
| `ARGENTINA AFIP` | `CREDIT_NOTE` | C / — / — / — |
| `ARGENTINA AFIP` | `INVOICE` | C / T / P / E |
| `ARGENTINA FACTURA ELECTRONICA` | `INVOICE` | C / T / P / E |

C = 分类，T = 转换，P = 预览，E = 提取路径。短横线表示未报告此格式和文档类型的专用组件。详情：[阅读组件矩阵](README.md#阅读国家页面上的组件矩阵)。

## 在 DocBits 中查找映射

<figure><img src="../../../../../../.gitbook/assets/edocs-support-argentina-zh.png" alt="设置中的电子文档列表，显示 ARGENTINA AFIP 及其配置组件"><figcaption><p>电子文档列表中具有代表性的格式及其配置组件。其他版本列于矩阵中。</p></figcaption></figure>

## 上线前测试

在依赖某种格式之前，请按照[检查组织中的格式](README.md#检查组织中的格式)和[验收检查](../credit-note-recognized-as-invoice.md)中的说明，测试有代表性的源文件。

## 相关格式参考

- [🇦🇷 阿根廷 AFIP](argentina-afip.md)
- [🇦🇷 阿根廷电子发票（ARGENTINA FACTURA ELECTRONICA）](argentina-factura-electronica.md)
