---
description: >-
  DocBits 支持 Ecuador SRI（Factura Electrónica，SRI 1.0.0 – 2.1.0）电子文档
---

# 🇪🇨 ECUADOR SRI

{% hint style="info" %}
**使用此格式前请注意。** 在所检查的状态中，贷项通知单分类条目没有专用提取组件包。请检查实际生效的映射和原始文档类型。国家概览：[厄瓜多尔](ecuador.md)。
{% endhint %}

| 属性                 | 值                                                                                             |
| -------------------- | ---------------------------------------------------------------------------------------------- |
| **国家 / 地区**      | Ecuador                                                                                        |
| **文档类型**         | Factura（发票）、Nota de Crédito、Nota de Débito、Guía de Remisión、Comprobante de Retención |
| **格式**             | XML                                                                                            |
| **标准**             | SRI（Servicio de Rentas Internas）                                                             |
| **区域设置**         | `es_EC`                                                                                        |

Ecuador SRI 电子发票标准由 Servicio de Rentas Internas（SRI，即 Ecuador 的税务机关）发布。文档采用专有 XML 格式，根元素为 `<factura id="comprobante" version="X.X.X">`。DocBits 会根据 `version` 属性自动检测版本，并根据 `codDoc` 检测文档类型：

| version 属性 | 文档类型                        |
| ------------- | ------------------------------- |
| `1.0.0`       | SRI 1.0.0                       |
| `1.1.0`       | SRI 1.1.0                       |
| `2.0.0`       | SRI 2.0.0                       |
| `2.1.0`       | SRI 2.1.0 / FACTURA ELECTRONICA |

发票编号由三个字段组成：`estab-ptoEmi-secuencial`（例如 `001-001-000000001`）。`claveAcceso` 是由 SRI 签发的 49 位访问密钥，用于文档认证。Ecuador 的官方货币为**美元（USD）**。

## 在哪里找到

打开 **设置 → 文档处理 → 文档类型**，选择文档类型并打开 **电子文档**。在那里可以看到 DocBits 为此格式执行的三个步骤（转换、提取路径、预览）。请参阅[电子文档和 EDI 配置](../README.md)。

## DocBits 提供的内容

| 组件             | 状态       |
| ---------------- | ---------- |
| 预览             | ✅ 支持     |
| 字段提取         | ✅ 支持     |
| 转换             | ✅ 支持     |

以上是 DocBits 为此格式提供的步骤。它们不认证数字签名，也不代表已被税务机关或网络接受。上线前请使用您自己贸易伙伴的有代表性文件进行测试。

## 默认预览

<figure><img src="../../../../../../.gitbook/assets/ecuador-sri-preview.png" alt="DocBits 中 Ecuador SRI Factura 预览"><figcaption><p>DocBits 中 Ecuador SRI Factura Electrónica（版本 2.1.0）的默认预览</p></figcaption></figure>

## 字段映射

表格显示 DocBits 从 XML 文件的哪个位置读取各个值（XPath 列）。大多数读者只需要查看第一列和最后一列：DocBits 字段及其说明。

### 抬头字段

| DocBits 字段       | 来源 XML 元素                                      | 备注                                          |
| ------------------ | --------------------------------------------------- | ---------------------------------------------- |
| `invoice_id`       | `estab` + `ptoEmi` + `secuencial`                   | 组合值：`001-001-000000001`                    |
| `invoice_date`     | `infoFactura/fechaEmision`                          | 日期格式 `DD/MM/YYYY`                          |
| `due_date`         | `infoFactura/pagos/pago/plazo` + `unidadTiempo`     | 付款期限（例如 `30 dias`）                     |
| `currency`         | 固定值：`USD`                                       | 始终为美元（Ecuador 的官方货币）               |
| `invoice_type`     | 固定值：`Factura`                                   | 文档类型标签                                   |
| `net_amount`       | `infoFactura/totalSinImpuestos`                     | 不含增值税的净额                               |
| `tax_amount`       | `infoFactura/totalConImpuestos/totalImpuesto/valor` | 增值税金额（IVA）                              |
| `total_amount`     | `infoFactura/importeTotal`                          | 含增值税的总金额                               |
| `supplier_name`    | `infoTributaria/razonSocial`                        | 开具方公司名称                                 |
| `supplier_id`      | `infoTributaria/ruc`                                | RUC — 13 位纳税人识别号                        |
| `supplier_tax_id`  | `infoTributaria/ruc`                                | RUC（与 supplier\_id 相同）                    |
| `supplier_address` | `infoTributaria/dirMatriz`                          | 开具方总部地址                                 |
| `payment_terms`    | `infoFactura/pagos/pago/formaPago`                  | SRI 付款方式代码                               |
| `buyer_name`       | `infoFactura/razonSocialComprador`                  | 买方公司名称                                   |
| `buyer_id`         | `infoFactura/identificacionComprador`               | 买方 RUC 或 CI                                 |

### 行项目表（`INVOICE_TABLE`）

行路径：`detalles/detalle`

| 列             | 来源 XML 元素              | 备注                     |
| -------------- | --------------------------- | ------------------------ |
| `POSITION`     | 顺序索引                    | 从 1 开始的行号           |
| `DESCRIPTION`  | `descripcion`               | 项目描述                 |
| `QUANTITY`     | `cantidad`                  | 数量                     |
| `UNIT_PRICE`   | `precioUnitario`            | 不含增值税的单价          |
| `VAT_RATE`     | `impuestos/impuesto/tarifa` | 增值税税率（%，例如 15%） |
| `VAT`          | `impuestos/impuesto/valor`  | 每行的增值税金额          |
| `NET_AMOUNT`   | `precioTotalSinImpuesto`    | 不含增值税的行总额        |

## 分类规则

DocBits 通过匹配根元素和版本属性来检测 Ecuador SRI 文档：

| 电子文档类型                      | 模式                                         |
| --------------------------------- | -------------------------------------------- |
| ECUADOR SRI / FACTURA ELECTRONICA | `<factura id="comprobante"`（任意版本）     |
| ECUADOR SRI 1.0.0                 | `<factura id="comprobante" version="1.0.0">` |
| ECUADOR SRI 1.1.0                 | `<factura id="comprobante" version="1.1.0">` |
| ECUADOR SRI 2.0.0                 | `<factura id="comprobante" version="2.0.0">` |
| ECUADOR SRI 2.1.0                 | `<factura id="comprobante" version="2.1.0">` |

根元素为 `<factura>`，其属性为 `id="comprobante"`。`version` 属性决定具体的 SRI 版本。分类采用**优先匹配首项**原则，并按模式长度排序（最长、最具体的模式优先）。

## 相关内容

* [eDocs 格式、版本和国家指南](README.md)
* [支持的电子文档](./)
