---
description: "MyInvois 有发票和贷项通知单规则条目。"
---

# 马来西亚

本页列出 DocBits 已配置的马来西亚电子文档格式、需要在设置中搜索的准确格式名称，以及每种格式具备哪些配置组件。检查和测试格式的方法请参阅[概览](README.md#检查组织中的格式)。

[所有国家和支持范围](README.md)

## 国家说明视频

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_malaysia/v2/zh.mp4" %}

[字幕 (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_malaysia/v2/zh.vtt)

## 变体与版本限制

MyInvois 有发票和贷项通知单规则条目。

**语法:** UBL XML

已检查的提取路径基于 XML。国家平台也接受 JSON，但这并不能证明此 DocBits 映射支持 JSON 导入。

这些表格反映 2026 年 10 月的配置检查结果。它们列出可用的规则和配置组件，并不代表对所有文件、法律要求或生产部署的认证。请参阅[如何阅读组件矩阵](README.md#阅读国家页面上的组件矩阵)。

## 已检查的规则和组件矩阵

| 准确格式名称 | 文档类型 | 可用组件 (C / T / P / E) |
| --- | --- | --- |
| `MYINVOIS` | `CREDIT_NOTE` | C / T / P / E |
| `MYINVOIS` | `INVOICE` | C / T / P / E |

C = 分类，T = 转换，P = 预览，E = 提取路径。短横线表示未报告此格式和文档类型的专用组件。详情：[阅读组件矩阵](README.md#阅读国家页面上的组件矩阵)。

## 在 DocBits 中查找映射

<figure><img src="../../../../../../.gitbook/assets/edocs-support-malaysia-zh.png" alt="设置中的电子文档列表，显示 MYINVOIS 及其配置组件"><figcaption><p>电子文档列表中具有代表性的格式及其配置组件。其他版本列于矩阵中。</p></figcaption></figure>

## 上线前测试

在依赖某种格式之前，请先测试有代表性的源文件，具体方法见[检查组织中的格式](README.md#检查组织中的格式)和[验收检查](../credit-note-recognized-as-invoice.md)。

## 相关格式参考

- [🇲🇾 MYINVOIS](myinvois.md)
