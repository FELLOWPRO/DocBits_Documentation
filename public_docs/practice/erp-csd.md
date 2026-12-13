# Infor CSD · 配置与验收

通过 ION 追踪消息，直至在 CSD 中找到供应商发票。单独测试供应商数据回写。

[Infor CSD 集成](../infor-integration-and-configuration/exporting-to-infor/csd/README.md)

1. **范围** — 确定测试组织、角色和可衡量的验收标准。使用普通账号验证越权操作会被拒绝。 [配置与验收](implementation.md)
2. **主数据** — 对照主数据核对供应商及订单行。将编号、币种和税额映射至目标字段。 [规划 DocBits API 集成](../advanced-functions-and-tools/api-integration/README.md)
3. **映射** — `inv-4711` → `PO-45001234` → 2,825.00 CNY · [Infor CSD 集成](../infor-integration-and-configuration/exporting-to-infor/csd/README.md) · [5 分钟核对发票](invoice-check.md)
4. **测试** — 分别测试匹配和有差异的单据。记录预期值、实际值和外部 ID。若测试失败，请停止操作并恢复上次已验证的配置。 [使用 DocBits API 导入和导出数据](../advanced-functions-and-tools/api-integration/import-and-export.md) · [LN 和 CSD 集成检查清单](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

重新发送前，请核对目标、时间和外部 ID。 [文档流程](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
