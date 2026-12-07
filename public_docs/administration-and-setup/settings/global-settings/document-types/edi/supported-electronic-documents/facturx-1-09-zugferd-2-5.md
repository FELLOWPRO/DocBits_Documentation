---
description: "DocBits 对 FACTURX 1.09 - ZUGFERD 2.5 电子文档的支持"
---

# 🇫🇷 FACTURX 1.09 - ZUGFERD 2.5

{% hint style="info" %}
**使用此格式前请注意。** XML 标记 1p0 和 Factur-X XMP Version 1.0 无法确定发布版本。版本未知时，请保留通用名称。国家概览：[法国](france.md)。
{% endhint %}

| 属性 | 值 |
| -------------------- | --------------------------------------------------- |
| **国家 / 地区** | 法国 / 德国 |
| **文档类型** | 发票、贷项通知单（请核实实际生效的映射） |
| **格式** | CII（嵌入 PDF/A-3） |
| **标准** | Factur-X 1.09 / ZUGFeRD 2.5 |
| **基于** | EN 16931 |

ZUGFeRD 2.5 与 Factur-X 1.09 是等效的发布版本。该混合格式将 CII D22B XML 嵌入 PDF/A-3；UBL 不是它的 XML 语法。请参阅 [FeRD 发布参考](https://www.ferd-net.de/publikationen-produkte/publikationen/detailseite/zugferd-25-english)。

该标准定义了 MINIMUM、BASIC WL、BASIC、EN16931 和 EXTENDED 业务规范。目录中出现某个业务规范名称，并不表示会自动检测或字段覆盖完整。MINIMUM 和 BASIC WL 可能不包含您的集成所需的行项目信息。

之后还有 [Factur-X 1.09.2 / ZUGFeRD 2.5.2 发布版本](https://fnfe-mpe.org/factur-x/factur-x_en/)，必须单独识别；仅凭 `1p0` 这样的格式系列标识不足以确定版本。

## 在哪里找到

打开 **设置 → 文档处理 → 文档类型**，选择文档类型并打开 **电子文档**。在那里可以看到 DocBits 为此格式执行的三个步骤（转换、提取路径、预览）。请参阅[电子文档和 EDI 配置](../README.md)。

## DocBits 提供的内容

DocBits 为发票提供了 `FACTURX 1.09 - ZUGFERD 2.5` 的配置：

| 组件 | 配置 |
| --- | --- |
| 预览 | `PREVIEW`（XSLT） |
| 字段提取 | `EXTRACTION_PATHS`（JSON） |
| 转换 | `TRANSFORMATION`（XSLT） |

这些条目只确认配置可用，并不表示每个文件或业务规范都能成功处理。请检查您组织中实际生效的默认或自定义来源和活动版本。标准的向后兼容性并不保证提取或转换结果保持不变。请分别测试有代表性的发票和贷项通知单、必填字段以及 ERP 导出；法律验证和送达网络要求需要单独验收。

## 相关内容

* [ZUGFeRD 2.5](zugferd-2-5.md)
* [ZUGFeRD 配置](../zugferd/configuration.md)
* [ZUGFeRD 字段映射](../zugferd/)
* [支持的电子文档](./)
