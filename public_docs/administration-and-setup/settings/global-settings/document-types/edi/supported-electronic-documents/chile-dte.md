---
description: "DocBits 对 CHILE DTE 电子文档的支持"
---

# 🇨🇱 CHILE DTE

{% hint style="info" %}
**使用此格式前请注意。** 检查字段之前，请选择业务文档类型。发票、贷项通知单和交付信息使用不同的映射。国家概览：[智利](chile.md)。
{% endhint %}

| 属性 | 值 |
| -------------------- | ---------------------------------------------------------- |
| **国家/地区** | 智利 |
| **文档类型** | 发票（Factura）、贷项通知单、借项通知单、发货指南 |
| **格式** | XML |
| **标准** | DTE（Documento Tributario Electrónico），SII |
| **区域设置** | `es_CL` |

DTE（Documento Tributario Electrónico）是智利的电子税务文档标准，由 Servicio de Impuestos Internos（SII）监管。所有 DTE 文档均使用 `http://www.sii.cl/SiiDte` 命名空间。DocBits 会自动检测 DTE 类型代码（`TipoDTE`），并应用相应的提取规则：

| 类型代码 | 文档类型 |
| --------- | ----------------------------------------------- |
| 33 | Factura Electrónica（电子发票） |
| 34 | Factura No Afecta o Exenta（免税发票） |
| 52 | Guía de Despacho（发货指南） |
| 56 | Nota de Débito（借项通知单） |
| 61 | Nota de Crédito（贷项通知单） |

## 在哪里找到

打开 **设置 → 文档处理 → 文档类型**，选择文档类型并打开 **电子文档**。在那里可以看到 DocBits 为此格式执行的三个步骤（转换、提取路径、预览）。请参阅[电子文档和 EDI 配置](../README.md)。

## DocBits 提供的内容

| 组件 | 状态 |
| ---------------- | ----------- |
| 预览 | ✅ 支持 |
| 字段提取 | ✅ 支持 |
| 转换 | ✅ 支持 |

以上是 DocBits 为此格式提供的步骤。它们不认证数字签名，也不代表已被税务机关或网络接受。上线前请使用您自己贸易伙伴的有代表性文件进行测试。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/chile-dte-preview.png" alt="DocBits 中的智利 DTE Factura 预览"><figcaption><p>CHILE DTE FACTURA（类型 33）的 DocBits 默认预览</p></figcaption></figure>

## 字段映射

表格显示 DocBits 从 XML 文件的哪个位置读取各个值（XPath 列）。大多数读者只需要查看第一列和最后一列：DocBits 字段及其说明。

### 页眉字段

| DocBits 字段 | 源 XML 元素 | 说明 |
| ------------------ | ------------------ | ------------------------------ |
| `invoice_id` | `Folio` | 文档流水号 |
| `invoice_date` | `FchEmis` | ISO 8601 签发日期 |
| `due_date` | `FchVenc` | 付款到期日 |
| `currency` | 固定值：`CLP` | 始终为智利比索 |
| `total_amount` | `MntTotal` | 含增值税的总金额 |
| `net_amount` | `MntNeto` | 净应税金额 |
| `tax_amount` | `IVA` | 增值税金额（标准税率为 19%） |
| `supplier_name` | `RznSoc`（Emisor） | 开票方公司名称 |
| `supplier_id` | `RUTEmisor` | 开票方 RUT（例如 `76123456-7`） |
| `supplier_address` | `DirOrigen` | 开票方街道地址 |
| `supplier_city` | `CiudadOrigen` | 开票方城市 |
| `supplier_country` | 固定值：`CL` | 始终为智利 |
| `buyer_name` | `RznSocRecep` | 收件方公司名称 |
| `buyer_id` | `RUTRecep` | 收件方 RUT |
| `buyer_address` | `DirRecep` | 收件方街道地址 |
| `buyer_city` | `CiudadRecep` | 收件方城市 |
| `buyer_country` | 固定值：`CL` | 始终为智利 |

### 行项目表（`INVOICE_TABLE`）

行路径：`Detalle`

| 列 | 源 XML 元素 | 说明 |
| ------------- | ----------------------- | ----------------------------- |
| `POSITION` | `NroLinDet` | 行序号 |
| `DESCRIPTION` | `NmbItem` | 项目名称 |
| `QUANTITY` | `QtyItem` | 数量 |
| `UNIT` | `UnmdItem` | 计量单位 |
| `UNIT_PRICE` | `PrcItem` | 不含增值税的单价 |
| `VAT_RATE` | `TasaIVA`（来自页眉） | IVA 税率（通常为 19%） |
| `VAT` | 计算得出 | 每行增值税 |
| `NET_AMOUNT` | `MontoItem` | 行合计 |

## 分类规则

DocBits 通过匹配 XML 命名空间和 `TipoDTE` 来检测智利 DTE 文档：

| 电子文档类型 | 匹配模式 |
| ----------------------------- | ---------------------------------------------------- |
| CHILE DTE FACTURA | `http://www.sii.cl/SiiDte` + `<TipoDTE>33</TipoDTE>` |
| CHILE DTE FACTURA ELECTRONICA | `http://www.sii.cl/SiiDte` + `<TipoDTE>34</TipoDTE>` |
| CHILE DTE GUIA DESPACHO | `http://www.sii.cl/SiiDte` + `<TipoDTE>52</TipoDTE>` |
| CHILE DTE NOTA CREDITO | `http://www.sii.cl/SiiDte` + `<TipoDTE>61</TipoDTE>` |

信封元素为 `<EnvioDTE>`，每个 DTE 都封装在 `<DTE><Documento>` 中。

## 相关内容

* [eDocs 格式、版本和国家指南](README.md)
* [支持的电子文档](./)
