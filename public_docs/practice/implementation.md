# 配置与验收

确定测试组织、角色和可衡量的验收标准。使用普通账号验证越权操作会被拒绝。

| # | 任务 | 检查 |
| --- | --- | --- |
| 1 | [用户组、用户和权限](../administration-and-setup/settings/global-settings/groups-users-and-permissions/README.md) | 测试环境 · 负责人 |
| 2 | [文档类型](../administration-and-setup/settings/global-settings/document-types/README.md) | 发票 / 贷项通知单 |
| 3 | [导入](../administration-and-setup/settings/document-processing/import/README.md) | [手动导入](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) |
| 4 | [使用了哪种提取路径？](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) | [验证界面](../end-user-and-partner-section/end-user-section/validation-screen/README.md) |
| 5 | [工作流](../administration-and-setup/workflow/README.md) | [审批历史](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| 6 | [导出](../administration-and-setup/settings/document-processing/export/README.md) | [Infor LN](erp-ln.md) · [Infor M3](erp-m3.md) · [Infor CSD](erp-csd.md) · [SAP](erp-sap.md) |
| 7 | [使用 DocBits 测试发票自动化](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) | [按症状排查问题](diagnosis.md) |

## 上线

分别测试匹配和有差异的单据。记录预期值、实际值和外部 ID。若测试失败，请停止操作并恢复上次已验证的配置。

业务验收通过后再启用。指定回退负责人，并对照目标系统核对第一份生产单据。

[合作伙伴专区](../end-user-and-partner-section/partner-section/README.md) · [5 分钟核对发票](invoice-check.md)
