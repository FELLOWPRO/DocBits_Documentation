# 5 分钟核对发票

请在已关闭自动审批、发送及生产导出的测试组织中操作。没有权限时，可离线核对 PDF。

{% file src="../.gitbook/assets/transformation-training-invoice-zh-20261028.pdf" %}

[接收](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) → [处理中](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) → [检查](../end-user-and-partner-section/end-user-section/validation-screen/README.md) → [采购订单](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) → [审批](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → [导出](../administration-and-setup/settings/document-processing/export/README.md)

## 0–1 min · [手动导入](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md)

只上传一次并记下文档 ID。如有延迟，先检查处理记录。 [文档流程](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

## 1–3 min · [验证界面](../end-user-and-partner-section/end-user-section/validation-screen/README.md)

将两行明细与原件逐一核对。保存更正后重新打开发票。

**预期** · `001` 10 × 200 + `002` 5 × 100 = 2 500 CNY

| 发票号码 | 采购订单 | 未税金额 | 税额 | 总计 |
| --- | --- | --- | --- | --- |
| `inv-4711` | `PO-45001234` | 2 000 + 500 | 325.00 | **2,825.00 CNY** |

## 3–5 min · [采购订单匹配界面](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

检查单号、单位和收货记录。每次测试只改一个值。

| 采购订单 · 001 | 示例 · 10 × 200 CNY | 结果 |
| --- | --- | --- |
| 数量 | 11 × 200 | +200 |
| 价格 | 10 × 205 | +50 |
| 分批交货 | 6 × 200 | 1 200 · 4 × 200 = 800 未完成 |
| 折扣 | 2 000 − 5 % | 1 900 (−100) |
| 容差 ±20 | 2 025 − 2 000 | +25 > 20 → 检查 |

## [批准或拒绝发票](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → ERP

确认当前审批人。若已配置测试导出，请在目标系统核对外部单据 ID。处理等待时间另计。

[审批历史](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) · [按症状排查问题](diagnosis.md) · [15 分钟核对第一张发票](first-invoice.md)
