---
description: DocBits 对 ZUGFERD 2.2 电子文档的支持
---

# 🇩🇪 ZUGFERD 2.2

<!-- edocs-country-scope -->

{% hint style="info" %}
有关版本限制、实际生效的配置和国家说明视频，请参阅国家指南：[德国](germany.md)。语法、发布版本和业务规范是不同的选择；仅凭目录条目并不能证明每个文件或业务规范都能被处理。
{% endhint %}

| 属性 | 值 |
| -------------------- | ---------------------- |
| **国家 / 地区** | 德国 |
| **文档类型** | 发票、贷项通知单 |
| **格式** | CII（嵌入式 PDF/A-3） |
| **标准** | ZUGFeRD 2.2 |
| **基于** | EN 16931 |

ZUGFeRD 2.2 于 2022 年发布，符合欧洲标准 EN 16931，等同于 Factur-X 1.0.06。它使用 CII D16B XML 语法，并支持五种符合性配置：Minimum、Basic WL、Basic、EN 16931（Comfort）和 Extended。

## 配置

DocBits 在 **Settings → Document Processing → Document Types → Invoice → E-Doc** 下为 ZUGFeRD 2.2 提供 Preview、Field Extraction 和 Transformation 条目。如何查看或更改这些条目，请参阅 [ZUGFeRD 配置](../zugferd/configuration.md)。这些条目仅证明配置可用，并不证明每个文件或业务规范都能成功处理。在投入生产使用之前，请测试有代表性的发票和贷项通知单、必填字段以及 ERP 导出。

## 相关内容

* [ZUGFeRD 2.2 字段映射](../zugferd/README.md)
* [ZUGFeRD 配置](../zugferd/configuration.md)
* [支持的电子文档](./)
