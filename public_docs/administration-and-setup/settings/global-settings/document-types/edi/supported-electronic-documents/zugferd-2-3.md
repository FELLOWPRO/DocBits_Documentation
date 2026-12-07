---
description: DocBits 对 ZUGFERD 2.3 电子文档的支持
---

# 🇩🇪 ZUGFERD 2.3

<!-- edocs-country-scope -->

{% hint style="info" %}
有关版本限制、实际生效的配置和国家说明视频，请参阅国家指南：[德国](germany.md)。语法、发布版本和业务规范是不同的选择；仅凭目录条目并不能证明每个文件或业务规范都能被处理。
{% endhint %}

| 属性                 | 值                     |
| -------------------- | ---------------------- |
| **国家 / 地区**      | 德国                   |
| **文档类型**         | 发票、贷项通知单       |
| **格式**             | CII（嵌入 PDF/A-3）     |
| **标准**             | ZUGFeRD 2.3            |
| **基于**             | EN 16931               |

ZUGFeRD 2.3 于 2024 年 9 月发布，与 Factur-X 1.0.07 等效。它将 CII XML 更新为 D22B 规范，增加了改进后的验证规则，并引入对 XRechnung 参考配置文件的支持，以满足德国 B2G 要求。

## 配置

DocBits 在 **Settings → Document Processing → Document Types → Invoice → E-Doc** 下为 ZUGFeRD 2.3 提供 Preview、Field Extraction 和 Transformation 条目。如何查看或更改这些条目，请参阅 [ZUGFeRD 配置](../zugferd/configuration.md)。这些条目仅证明配置可用，并不证明每个文件或业务规范都能成功处理。在投入生产使用之前，请测试有代表性的发票和贷项通知单、必填字段以及 ERP 导出。

## 相关

* [ZUGFeRD 2.3 字段映射](../zugferd/README.md)
* [ZUGFeRD 配置](../zugferd/configuration.md)
* [支持的电子文档](./)
