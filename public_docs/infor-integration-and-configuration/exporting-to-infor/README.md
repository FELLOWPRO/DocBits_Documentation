# 导出至 Infor

DocBits 可与 Infor M3、LN 和 CSD 交换数据。配置连接前，请先确认目标 ERP 和数据流向。

| ERP | 发票 | 供应商 |
| --- | --- | --- |
| M3 | M3 API 或已批准的 ION/BOD 流程。 | [M3 门户模板](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-m3.md)调用 M3 MI 程序。 |
| [Infor LN](ln/README.md) | LN 发票 API 或已批准的 ION/BOD 流程。 | 导入现有供应商；门户回写须单独约定。 |
| [Infor CSD](csd/README.md) | 使用约定的转换和接收端的 ION/BOD 流程。 | 导入现有 vendor；门户回写须单独约定。 |

**ERP → DocBits**：导入供应商、采购订单和所需收货数据，用于识别及匹配。**DocBits → ERP**：发送现有供应商的发票。**门户 → ERP**：通过独立接口创建或更新供应商主数据。

IDM 存储文档，ION 传输消息。仅凭这些结果，不能证明 ERP 已在业务层面接受发票。请使用 [LN 和 CSD 集成检查清单](integration-checklist.md)。
