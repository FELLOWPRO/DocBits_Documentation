---
description: "DocBits 中对乌拉圭 E-NOTA CREDITO 电子文档的支持"
---

# 🇺🇾 乌拉圭 E-NOTA CREDITO

<!-- edocs-country-scope -->

{% hint style="info" %}
此条目用于乌拉圭 CFE 系统中开具的贷项通知单。有关乌拉圭全部格式、版本和配置检查，请参阅国家指南：[乌拉圭](uruguay.md)。
{% endhint %}

| 属性                 | 值                              |
| -------------------- | ------------------------------- |
| **国家 / 地区**       | 乌拉圭                          |
| **文档类型**          | 贷项通知单（e-Nota de Crédito） |
| **格式**              | XML                             |
| **标准**              | e-Nota de Crédito（CFE 类型 112）|

乌拉圭 e-Nota de Crédito 是 CFE 系统中的电子贷项通知单，类型代码为 112。它用于调整或取消先前签发的 e-Factura，并且必须引用原始文档。

## DocBits 如何处理

DocBits 将该文档识别为贷项通知单（专用分类）。字段提取、Transformation 和 Preview 使用共享的发票路径；此名称没有单独的贷项通知单组件包。在依赖之前，请使用有代表性的文件检查组织中实际生效的发票或贷项通知单映射是否得出正确的值（金额、税额、对原始 e-Factura 的引用）。相关的 [URUGUAY CFE](uruguay-cfe.md) 条目涵盖发票本身。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/uruguay-e-nota-credito-preview.png" alt="DocBits 中的乌拉圭 e-Nota de Crédito（贷项通知单）预览"><figcaption><p>乌拉圭 e-Nota de Crédito 的 DocBits 默认预览</p></figcaption></figure>

## 相关内容

* [乌拉圭国家指南](uruguay.md)
* [URUGUAY CFE](uruguay-cfe.md)
* [支持的电子文档](./)
