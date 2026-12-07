---
description: DocBits 对 OIOUBL 2.1 电子文档的支持
---

# 🇩🇰 OIOUBL 2.1

当丹麦供应商发送 OIOUBL 2.1 文件时，请使用本页。DocBits 读取 UBL XML，并将其用于预览和发票字段。

{% hint style="info" %}
OIOUBL 与 [Peppol BIS](peppol-bis-3-0.md) 是不同的业务规范。仅凭 UBL 语法无法判断文件是否为 OIOUBL，因此请检查文件中的业务规范标识。
{% endhint %}

| 属性 | 值 |
| -------------------- | ----------------------------------------- |
| **国家 / 地区** | 丹麦 |
| **文档类型** | 发票、贷项通知单、催款通知、对账单 |
| **格式** | UBL 2.1 XML |
| **标准** | OIOUBL 2.1 |

OIOUBL 2.1 是丹麦电子发票标准的当前版本。该标准基于 OASIS UBL 2.1，并扩展了丹麦公共部门所需的特定业务规则和代码列表。

## DocBits 如何处理

DocBits 为此标准提供了专用的格式条目（准确名称：`OIOUBL 2.1`）。对于发票，提供分类、转换、预览和提取路径。[丹麦指南](denmark.md)列出了准确的配置组件。您可以在 **设置 → 文档处理 → 文档类型 → 电子文档** 下检查或覆盖映射；您组织的设置优先于默认设置。

## 限制

* 贷项通知单：规则列表中没有此格式单独的贷项通知单条目。转换可以通过发票映射对贷项通知单进行分类，因此请在依赖之前测试一份有代表性的贷项通知单。
* 催款通知和对账单是 OIOUBL 标准的文档类型。规则列表中只有发票条目，因此请在依赖这些文档类型之前先进行测试。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/denmark-oioubl-preview.png" alt="DocBits 中的 OIOUBL 2.1 发票预览"><figcaption><p>DocBits 中丹麦 OIOUBL 2.1 发票的默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [丹麦指南](denmark.md)
* [丹麦 OIOUBL](denmark-oioubl.md)
