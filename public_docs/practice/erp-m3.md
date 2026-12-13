# Infor M3 · 配置与验收

使用 ION 时检查连接点和目标分部。通过 API 导出时，对照映射和 M3 响应检查首个被拒绝的明细行。

[M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md)

1. **范围** — 确定测试组织、角色和可衡量的验收标准。使用普通账号验证越权操作会被拒绝。 [配置与验收](implementation.md)
2. **主数据** — 对照主数据核对供应商及订单行。将编号、币种和税额映射至目标字段。 [M3](../infor-integration-and-configuration/importing-customer-master-data/m3/README.md)
3. **映射** — `inv-4711` → `PO-45001234` → 2,825.00 CNY · [M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md) · [5 分钟核对发票](invoice-check.md)
4. **测试** — 分别测试匹配和有差异的单据。记录预期值、实际值和外部 ID。若测试失败，请停止操作并恢复上次已验证的配置。 [使用 DocBits 测试发票自动化](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [M3 API 导出诊断指南](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

重新发送前，请核对目标、时间和外部 ID。 [文档流程](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
