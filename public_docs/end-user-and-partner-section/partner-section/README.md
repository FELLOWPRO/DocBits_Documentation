# 合作伙伴专区

[配置与验收](../../practice/implementation.md) · [使用 DocBits 测试发票自动化](invoice-automation-testing-with-docbits.md)

[Infor LN](../../practice/erp-ln.md) · [Infor M3](../../practice/erp-m3.md) · [Infor CSD](../../practice/erp-csd.md) · [SAP](../../practice/erp-sap.md)

1. 确定测试组织、角色和可衡量的验收标准。使用普通账号验证越权操作会被拒绝。
2. 对照主数据核对供应商及订单行。将编号、币种和税额映射至目标字段。
3. 分别测试匹配和有差异的单据。记录预期值、实际值和外部 ID。若测试失败，请停止操作并恢复上次已验证的配置。
4. 业务验收通过后再启用。指定回退负责人，并对照目标系统核对第一份生产单据。

确认环境、组织和已启用的模块。使用虚构单据，记录预期结果、实际结果、版本和负责人。逐个组织核对用户组和引用对象。

[使用 DocBits 测试发票自动化](invoice-automation-testing-with-docbits.md) · [模板](../../administration-and-setup/setup/testing/testing-module/templates.md) · [输入](../../administration-and-setup/setup/testing/testing-module/inputs.md) · [日志和历史](../../administration-and-setup/setup/testing/testing-module/logs.md) · [15 分钟核对第一张发票](../../practice/first-invoice.md) · [按任务查找 50 个实践案例](../../practice/50-cases.md)
