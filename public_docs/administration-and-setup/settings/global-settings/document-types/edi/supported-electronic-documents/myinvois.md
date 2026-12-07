---
description: "DocBits 对 MYINVOIS 电子文档的支持"
---

# 🇲🇾 MYINVOIS

当马来西亚供应商以 UBL 2.1 XML 发送 MyInvois 文档时，请使用本页。DocBits 读取 XML 并据此填充发票字段。

{% hint style="info" %}
DocBits 读取此格式的 XML 路径。国家平台也接受 JSON，但这并不意味着此 DocBits 映射提供 JSON 导入。读取文件不会向 LHDN 提交任何内容，成功读取文件也不能证明 LHDN 已接受该文件。
{% endhint %}

| 属性                 | 值                                                   |
| -------------------- | ---------------------------------------------------- |
| **国家 / 地区**      | 马来西亚                                             |
| **文档类型**         | 发票、贷项通知单、借项通知单、自开票发票             |
| **格式**             | UBL 2.1 XML                                   |
| **标准**             | MyInvois（LHDN - 马来西亚内陆税收局）                |

MyInvois 是由马来西亚内陆税收局（LHDN）运营的电子发票系统。它要求将发票提交至 MyInvois 门户进行验证，并在验证后获得唯一标识符。该系统使用 UBL 2.1；请查看 LHDN 公告，了解适用于您公司规模的当前实施日期。

## DocBits 如何处理

DocBits 为此标准提供了专用的格式条目（准确名称：`MYINVOIS`）。发票和贷项通知单各有独立的规则条目，包含分类、转换、预览和提取路径。[马来西亚指南](malaysia.md)列出了准确的配置组件。您可以在 **设置 → 文档处理 → 文档类型 → 电子文档** 下检查或覆盖映射；您组织的设置优先于默认设置。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/myinvois-preview.png" alt="DocBits 中的 MyInvois 发票预览"><figcaption><p>马来西亚 MyInvois 发票的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [支持的电子文档](./)
* [马来西亚指南](malaysia.md)
