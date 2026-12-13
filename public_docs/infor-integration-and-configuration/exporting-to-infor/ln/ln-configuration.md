# LN 配置

先选择针对 LN 环境约定的接口。API 与 BOD 使用不同的映射。

| 路径 | DocBits 选项 | 文件 |
| --- | --- | --- |
| LN 发票 API | **Infor IDM + LN** | ION 凭据、IDM 映射及 `ExternalInvoiceRegistration` 的 LN 映射。 |
| ION/BOD | **Infor ION** 或 **Infor IDM + ION BOD** | ION 凭据及 BOD 映射；包含 IDM 时提供 IDM 映射。 |

LN API 路径不需要下述 BOD 转换链。

## 准备

确认环境、财务及物流公司、组织及子组织、现有供应商及必填字段。获取 [ION 端点](../creating-an-ion-api-endpoint.md)、[凭据](../creating-an-ion-api-file.md)和已批准映射。不要将 `.ionapi` 文件放入 Git、共享示例或截图。

## ION/BOD 流程

1. 在 **ION Desk → Connect → Mappings** 导入并批准约定的转换包。
2. 创建或选择 DocBits 的 **IMS via API Gateway** connection point。使用对应环境的 Logical ID；需要 **ION API Client Id** 时，使用授权文件中的 `ci` 值。
3. 在 **Documents** 配置出站文档。`Sync.CaptureDocument` 流程要求源端包含该文档。
4. 创建 **Document Flow**，连接 DocBits、转换节点和正确公司的 LN connection point。
5. 核对输入、输出及 subscription。一个已有设计采用 `Sync.CaptureDocument → Load.SupplierInvoice → Process.SupplierInvoice`；实际名称和步骤须以批准的转换包为准。
6. 若返回 `Acknowledge.SupplierInvoice`，配置并测试 DocBits 接收端及关联方式。不要假定已存在返回通道。
7. 与 Infor 管理员核对目标后，激活测试流程。

## DocBits 与 API 映射

在**设置 → 文档处理 → 导出**中创建或编辑配置，选择文档及子组织，然后选择 **Infor** 和约定类型。上传表中所需文件，保存前核对环境及公司。

[LN 映射示例](example-export-ln/README.md)说明头部、税、收货及成本字段。以下只是片段，不是可直接上传的完整配置：

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency
```

请检查实际发送的税字段；参阅 [LN 税码](export-tax-codes-to-ln.md)。上线前完成[检查清单](../integration-checklist.md)。此发票配置不会通过门户创建供应商。

**如何检查 LN 配置？** · [Infor 和导出](../../../practice/50-cases.md#set-7)
