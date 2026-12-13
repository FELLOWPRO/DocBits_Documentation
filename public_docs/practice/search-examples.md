# 20 个搜索示例

按 Ctrl/Cmd + K 查找页面，在仪表板中查找文档。用 AND 或 OR 组合条件。查询提取字段时需启用全文搜索。

[全局快速搜索](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [快速搜索](../end-user-and-partner-section/end-user-section/dashboard/quick-search.md)

| # | 任务 | 搜索 |
| --- | --- | --- |
| 1 | 文件名 | `filename=inv` |
| 2 | 文件名 · PDF | `filename:.pdf` |
| 3 | 待验证 | `status=ready_for_validation` |
| 4 | 错误 | `status=error` |
| 5 | 已完成 | `status=finished` |
| 6 | 状态 ≠ finished | `status!=finished` |
| 7 | 日期 · 今天 | `created_on=today()` |
| 8 | 日期 · ≥ −7 | `created_on>=today()-7` |
| 9 | 导出 | `status=exported` |
| 10 | 待验证 / 错误 | `status=ready_for_validation OR status=error` |
| 11 | 发票号码 | `invoice_number=inv-4711` |
| 12 | 供应商 | `supplier_name=Test` |
| 13 | 采购订单 | `purchase_order=PO-45001234` |
| 14 | 金额 > 5000 | `total_amount>5000` |
| 15 | 金额 · 100–200 | `total_amount between 100 and 200` |
| 16 | 到期日 < 今天 | `invoice_due_date<today()` |
| 17 | 贷项通知单 · is_edoc | `is_edoc=true AND sub_doc_type=CREDIT_NOTE` |
| 18 | 全部 | `po_match_status=full_matched` |
| 19 | 部分 | `po_match_status=partial_matched` |
| 20 | 金额 + 到期日 | `total_amount>5000 AND invoice_due_date<today()` |

[按症状排查问题](diagnosis.md) · [5 分钟核对发票](invoice-check.md)
