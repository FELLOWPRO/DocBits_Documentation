---
description: "DocBits 对 ZUGFeRD 1.0（Basic、Comfort、Extended）电子文档的支持"
---

# 🇩🇪 ZUGFERD 1.0

<!-- edocs-country-scope -->

{% hint style="info" %}
有关版本限制、实际生效的配置和国家说明视频，请参阅国家指南：[德国](germany.md)。语法、发布版本和业务规范是不同的选择；仅凭目录条目并不能证明每个文件或业务规范都能被处理。
{% endhint %}

| 属性                 | 值                         |
| -------------------- | ------------------------- |
| **国家 / 地区**      | 德国                       |
| **文档类型**         | 发票、贷项通知单             |
| **格式**             | CII（嵌入式 PDF/A-3）        |
| **标准**             | ZUGFeRD 1.0               |
| **配置文件**         | Basic、Comfort、Extended  |
| **基于**             | ZUGFeRD 1.0 规范            |

ZUGFeRD 1.0 是德国最初的混合发票标准，于 2014 年发布。它会在 PDF/A-3 文档中嵌入一个 CII XML 文件（ZUGFeRD-invoice.xml）。此版本早于欧洲标准 EN 16931，并采用自身的配置文件系统。DocBits 对这三种配置文件使用同一个 ZUGFeRD 1.0 配置。

## 配置文件

| 配置文件 | 增加的内容 |
| -------- | ---------- |
| Basic    | 基本发票数据：发票号码、日期、卖方和买方、行项目以及税额合计。 |
| Comfort  | 在 Basic 基础上扩展，增加付款条件、交货信息和详细的税额明细等字段。 |
| Extended | 最全面的配置文件；在 Basic 和 Comfort 之上增加行业专用扩展。 |

配置文件越完整，DocBits 可自动填充的字段越多。配置文件中不包含的字段将保持为空，必须手动或通过规则补全。

## 配置

DocBits 在 **Settings → Document Processing → Document Types → Invoice → E-Doc** 下为 ZUGFeRD 1.0 提供 Preview、Field Extraction 和 Transformation 条目。如何查看或更改这些条目，请参阅 [ZUGFeRD 配置](../zugferd/configuration.md)。这些条目仅证明配置可用，并不证明每个文件或业务规范都能成功处理。在投入生产使用之前，请测试有代表性的发票和贷项通知单、必填字段以及 ERP 导出。

## 相关内容

* [ZUGFeRD 1.0 字段映射](../zugferd/README.md)
* [ZUGFeRD 配置](../zugferd/configuration.md)
* [支持的电子文档](./)
