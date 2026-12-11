# XRechnung 概览

[使用 KoSIT 规则验证电子发票](../../../../document-processing/e-documents/validation-rules/README.md)

XRechnung 是面向公共行政机构的德国电子发票标准。它基于欧洲标准 EN 16931，有两种技术语法：**UBL**（通用商业语言）和 **CII**（跨行业发票）。DocBits 读取 XRechnung 发票，将其结构化数据提取到 DocBits 字段中，并可将结果导出到 Infor 系统。各国的具体版本和限制列于下方的国家指南中。

## 本文档中的 XRechnung 版本

| 版本 | 语法 | 字段映射 | 导出示例 |
| :--- | :--- | :--- | :--- |
| 1.2 | CII | [CII 字段映射](xrechnung-3-0.md) | [UBL 示例](../e-invoice-examples/xrechnung-1.2.md) |
| 2.0 | UBL | 未单独记录 | [示例](../e-invoice-examples/xrechnung-2.0.md) |
| 2.1 | CII | [CII 字段映射](xrechnung-3-0.md) | [示例](../e-invoice-examples/README.md) |
| 2.2、2.3 | UBL | 未单独记录 | [示例](../e-invoice-examples/README.md) |
| 3.0、3.0.1、3.0.2 | CII | [CII 字段映射](xrechnung-3-0.md) | [示例](../e-invoice-examples/README.md) |

字段映射页面涵盖 1.2、2.1、3.0、3.0.1 和 3.0.2 版的 CII 语法。[电子发票示例](../e-invoice-examples/README.md)页面上的示例文件为 UBL（另有一个跨行业发票示例）。

## 数据流

1. **提取**：DocBits 根据 XRechnung 版本和语法（CII 或 UBL）解析 XML。
2. **字段映射**：将提取的值映射到标准 DocBits 字段。
3. **ERP 对齐**：将 DocBits 字段映射到 Infor 供应商发票消息的字段（`SyncSupplierInvoice` BOD，由 Infor 定义的 XML 业务文档）。
4. **导出**：将映射后的数据导出到 Infor 系统。

## 映射所依据的标准

* **UN/CEFACT CII**：XRechnung CII XML 结构的基础。
* **OAGIS**：Infor BOD 所基于的标准。
* **EN 16931**：欧洲电子发票标准。

## 相关页面

* [配置 XRechnung](configuration.md)：管理员维护的文件。
* [标准预览](standard-preview.md)：XRechnung 的可读显示。
* [电子发票示例](../e-invoice-examples/README.md)。
* [eDocs 格式、版本和国家指南](../supported-electronic-documents/README.md)。
