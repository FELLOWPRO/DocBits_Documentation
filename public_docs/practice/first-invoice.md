# 15 分钟核对第一张发票

请使用关闭自动审批、对外发送和生产导出的测试环境。如果没有上传权限，可以离线查看文件和保存的结果。

## 0–3 min · 工作流练习包

下载练习包并打开示例发票。核对发票号和币种。此发票为虚构示例，请勿付款。

**WF-TRAINING-001** · EUR · `training-invoice.pdf` · [工作流练习包](../administration-and-setup/workflow/workflow-learning-path/workflow-training-kit.md)

## 3–6 min · 手动导入

将 PDF 导入测试组织一次，记下文档 ID。如果处理较慢，请先查看历史记录并按发票号搜索，避免重复上传。

[手动导入](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) · [文档状态](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) · [文档流程](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

[客户 · 发票未导入](50-cases.md#chat-1)

## 6–10 min · 验证界面

将两行明细与原件对照。如有差异，依次核对 OCR 文本、字段映射和验证规则。

| 明细 | 净额 | 税额 | 总额 |
| --- | --- | --- | --- |
| 10 × 100 + 5 × 100 | 1 500 EUR | 285 EUR | 1 785 EUR |

[页眉字段检查：数据来源](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) · [验证屏幕上的自动检查](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) · [OCR 提取中缺少文本](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md)

[高级顾问 · 追踪验证规则](50-cases.md#chat-3)

## 10–15 min · 高级案例：发票路由

查看已保存的测试响应。练习中超过 1,000 欧元的发票会进入复核流程，示例发票也符合条件。模拟操作不能证明发票已获批准或已在 ERP 中入账。

[高级案例：发票路由](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md) · [配置和测试发票审批](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) · [审批历史](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

## 验收测试

先验证结构，再测试业务逻辑。每个 JSON 案例单独改变输入。使用随附脚本检查已保存的七个结果。

| JSON | EUR | 预期结果 |
| --- | --- | --- |
| `above` | 1 785 | `REVIEW` |
| `below` | < 1 000 | `STANDARD` |
| `boundary` | 1 000 | `STANDARD` |
| `just-above` | 1 000.01 | `REVIEW` |
| `missing` · `invalid-number` | — | `DATA_ERROR` |
| `other-invoice` | — | `failed_condition` |

[工作流练习包](../administration-and-setup/workflow/workflow-learning-path/workflow-training-kit.md) · `python3 verify_results.py` · `acceptance-record-template.json`

短视频 · [验证 Workflow](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/zh/index.html?v=short-workflow-validate) · [字幕](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/zh.vtt)

* `00:00` · 验证检查 Workflow 的结构
* `00:14` · 点击消息找到卡片
* `00:22` · 没有消息：Workflow 有效
* `00:28` · 先验证，再测试

## 审批后检查目标系统

**M3** · 核对公司、发票号、金额和交易响应。 [M3 API 导出诊断指南](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

**LN** · 核对税额和明细的映射以及外部编号。 [LN 配置](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md)

**IDM** · 按文档类型和键值搜索归档记录。找到文档并不能证明已入账。 [导出到 IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md)

[LN 和 CSD 集成检查清单](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) · [文档导出映射](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md)

下一步 · [按任务查找 50 个实践案例](50-cases.md) · [您想在 DocBits 中做什么？](README.md)
