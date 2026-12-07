---
description: DocBits 中对 FACTURX 电子文档的支持
---

# 🇫🇷 FACTURX

{% hint style="info" %}
**使用此格式前请注意。** XML 标记 1p0 和 Factur-X XMP Version 1.0 无法确定发布版本。版本未知时，请保留通用名称。 国家概览：[法国](france.md)。
{% endhint %}

| 属性                 | 值                     |
| -------------------- | ---------------------- |
| **国家 / 地区**      | 法国 / 德国             |
| **文档类型**         | 发票、贷项通知单         |
| **格式**             | CII（嵌入 PDF/A-3）     |
| **标准**             | Factur-X               |
| **基于**             | EN 16931               |

Factur-X 是法国的混合电子发票格式，相当于德国的 ZUGFeRD：一个 PDF/A-3 文件，发票数据以 CII XML 形式嵌入其中。协调统一的 CII Guideline ID 可以标识格式系列和业务规范，但多个发布版本可能使用相同的 1p0 标记。Factur-X XMP Version 1.0 是架构标记，并非 1.08 或 1.09 这样的发布版本。ZUGFeRD XMP 可以声明其版本。如果缺少权威元数据，请保留通用格式系列的识别结果，并向发送方确认原始文件。

## 版本

| 版本 | 说明 |
| --- | --- |
| Factur-X（通用） | 无法从文件中识别发布版本时使用。 |
| Factur-X 1.0.05 / ZUGFeRD 2.1 | 等效的发布版本，发布于 2020 年。这是第一个联合发布的版本，实现了法国与德国电子发票生态系统之间的互操作性。业务规范：Minimum、Basic WL、Basic、EN 16931、Extended。 |
| Factur-X 1.0.07.2 / ZUGFeRD 2.3.2 | 等效的发布版本，发布于 2024 年 11 月。对业务规则进行了修正和更新，改进了 Schematron 验证，并与 CII D22B 规范保持一致。 |
| [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md) | 等效的发布版本。有专门的页面，列出业务规范和测试说明。 |

## 在哪里找到

打开 **设置 → 文档处理 → 文档类型**，选择文档类型并打开 **电子文档**。在那里可以看到 DocBits 为此格式执行的三个步骤（转换、提取路径、预览）。请参阅[电子文档和 EDI 配置](../README.md)。

## DocBits 提供的内容

| 组件             | 状态         |
| ---------------- | ----------- |
| 预览             | ✅ 支持       |
| 字段提取         | ✅ 支持       |
| 转换             | ✅ 支持       |

以上是 DocBits 为此格式提供的步骤。它们不认证数字签名，也不代表已被税务机关或网络接受。上线前请使用您自己贸易伙伴的有代表性文件进行测试。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/facturx-preview.png" alt="DocBits 中的 Factur-X 发票预览"><figcaption><p>法国 Factur-X 发票的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [法国](france.md)
* [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md)
* [ZUGFeRD 配置](../zugferd/)
* [支持的电子文档](./)
