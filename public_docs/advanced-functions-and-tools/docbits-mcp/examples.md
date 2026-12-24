# 示例

连接 DocBits MCP 后（请参阅 [Setup & Configuration](setup-and-configuration.md)），你可以用自然语言与助手交流——它会为你选择合适的 DocBits 工具。以下是客户实际执行的典型场景，包含你会输入的提示，以及助手在后台使用的工具。

{% hint style="info" %}
这些示例在 Claude Code、Gemini CLI 和 Codex 中的工作方式相同——提示是自然语言，而不是命令。
{% endhint %}

## 在 DocBits 聊天中快速获取帮助

打开 DocBits **设置**，点击**灯泡**。在相关页面输入简短问题并按 **Enter**。无需知道工具名称。助手的回答中可能包含英文菜单名，请对照下方的中文卡片。截图来自测试组织，仅展示操作路径，不能用来证明某个 MCP 工具已执行。

请根据工作内容提问。使用聊天需要设置访问权限，且组织已启用助手。只有组织管理员能确认支持的更改。如果没有权限，请将问题转给管理员。文档中的验证助手可以解释阻止处理的字段，但不能修改设置。

### 客户 · 发票未导入

> 在哪里查看 FTP 导入失败和重试间隔？请勿显示连接信息，也不要更改设置。

打开导入页面，询问在哪里查看 FTP 错误。从卡片打开设置，核对连接和上一次导入结果。身份验证失败次数为零不代表导入成功。

<figure><img src="../../.gitbook/assets/mcp-assistant-a04-20261212-zh.png" alt="设置助手 · 在哪里查看 FTP 导入失败和重试间隔？" width="375"><figcaption><p>设置助手 · 在哪里查看 FTP 导入失败和重试间隔？</p></figcaption></figure>

### 初级顾问 · 设置贷项通知单

> 在哪里查看贷项通知单的字段设置（CREDIT_NOTE）？请显示链接，不要修改任何设置。

在文档类型页面询问贷项通知单的字段位置。打开字段卡片，先核对字段组，再决定是否需要新建字段。

<figure><img src="../../.gitbook/assets/mcp-assistant-a03-20261212-zh.png" alt="设置助手 · 在哪里查看贷项通知单的字段设置（CREDIT_NOTE）？" width="375"><figcaption><p>设置助手 · 在哪里查看贷项通知单的字段设置（CREDIT_NOTE）？</p></figcaption></figure>

### 高级顾问 · 追踪验证规则

> 在哪里可以查看自定义验证规则的执行日志（Rule Execution Log）？只显示链接，不要修改设置。

打开回答中提到的日志，按文档 ID 查找执行记录。先定位标记该字段的规则，再判断是否需要修改。

<figure><img src="../../.gitbook/assets/mcp-assistant-u04-20261212-zh.png" alt="设置助手 · 在哪里可以查看自定义验证规则的执行日志（Rule Execution Log）？" width="375"><figcaption><p>设置助手 · 在哪里可以查看自定义验证规则的执行日志（Rule Execution Log）？</p></figcaption></figure>

### 高级顾问 · 排查采购订单差异

> 在哪里查看采购订单匹配的数量和单价容差（PO Matching）？请不要修改设置。

打开相应文档类型的设置，将数量和单价容差与原件进行比较。调整阈值前请先核对计量单位。

<figure><img src="../../.gitbook/assets/mcp-assistant-s11-20261212-zh.png" alt="设置助手 · 在哪里查看采购订单匹配的数量和单价容差（PO Matching）？" width="375"><figcaption><p>设置助手 · 在哪里查看采购订单匹配的数量和单价容差（PO Matching）？</p></figcaption></figure>

### 组织管理员 · 更改二维码提取设置

> 请建议停用二维码提取（QR_CODE_EXTRACTION），并显示待确认的更改。

请助手展示停用二维码提取会有什么变化。可以省略截图中的技术名称。打开设置的链接会进入设置页面，点击应用建议的按钮则会打开预览。

<figure><img src="../../.gitbook/assets/mcp-assistant-a02-20261212-zh.png" alt="组织管理员 · 更改二维码提取设置" width="375"><figcaption><p>组织管理员 · 更改二维码提取设置</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/mcp-assistant-confirm-20261212-zh.png" alt="整个组织的二维码提取设置预览" width="375"><figcaption><p>整个组织的二维码提取设置预览</p></figcaption></figure>

请核对组织和变更方向。本版本的预览将启用和停用显示为“在”和“离开”。本例建议从**启用改为停用**。若无法确定原值或目标值，请取消并到设置页面核实。本例选择取消，因此原值不变。请在核实并批准修改后再点击确认。随后重新查看当前值，如果提供撤销选项，请注意剩余时间。

## 观看视频示例

请参阅 [DocBits MCP 实践](video-examples/README.md)：日常工作、管理、Workflow 规划，以及带图表和晨间简报的 Infor 洞察。

## 处理工作队列

> *“有多少份文档在等待验证，它们分别是什么类型？”*

使用 `get_pending_documents_count`、`get_pending_tasks_detail`、`get_top_document_types`。助手会汇总积压情况，并可进一步查看任意文档。

> *“显示今天出错的发票并说明原因。”*

使用 `search_documents` / `query_document_dashboard` + `get_document_logs` 查找出错的文档，并根据日志说明失败原因。

## 查找并检查文档

> *“打开发票 INV-2026-00231，显示已提取的字段和行项目。”*

使用 `get_document_by_name`、`get_extracted_fields`、`get_extracted_tables`。助手会返回抬头数据和表格；如果你想查看源文件，还可以使用 `get_page_image` 获取页面图像。

> *“搜索上个月来自供应商 'ACME GmbH' 且金额超过 €10,000 的所有文档。”*

使用带字段筛选条件的 `search_documents` / `query_document_dashboard`。

## 更正并审批

> *“在文档 84213 上，将 PO number 设为 4500098123，到期日期设为 2026-07-15，然后验证它。”*

先使用 `update_document_fields`，再使用 `validate_document`。助手会报告任何验证错误，以便你修正。

> *“验证文档 84213 并导出到 ERP，但先向我显示导出预览。”*

使用 `get_export_preview`，待你确认后再使用 `validate_and_export`。

## 修复表格提取

> *“这张交货单上的行项目表格缺少两行，请用 AI 重新提取，隐藏 *Charges* 列，并为之后采用此版式的交货单保留这一设置。”*

使用 `extract_table_ai` 在文档上重新运行 AI 表格提取，使用 `apply_ai_table_formatting` 隐藏该列，并使用 `save_table_training_rules` 为已识别的版式保存结果；下一张采用此版式的交货单也会以相同方式提取。`get_extracted_tables` 会显示最终表格。对于基于规则的提取漏掉行的文档很有用。

## 分析与报告

> *“给我一份本月的高管摘要：数量趋势、免人工处理率和前 5 种文档类型。”*

使用 `get_executive_summary`、`get_volume_trends`、`get_success_rates`、`get_top_document_types`。无需打开 Dashboard 即可快速完成管理层汇报。

## 电子发票（eDocs）

> *“我们启用了哪些电子发票格式，这个 ZUGFeRD 文件能否正确提取？”*

使用 `list_electronic_document_types` + `test_electronic_document`，然后使用 `verify_electronic_documents` 确认已提取的字段。

## 配置更改

> *“为我们的组织启用二维码提取，并确认该偏好设置已生效。”*

使用 `set_preference`（该操作会自动清除缓存）+ `get_preference` 进行确认。文档提取相关的键，请参阅[偏好键](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#preference-keys)。

> *“列出我们的文档类型，并显示 'Invoice' 的字段设置。”*

使用 `list_document_types` + `get_field_settings`。

## 使用 MCP 检查设置并排查问题

请先查看当前连接提供的工具。可用工具取决于版本、权限和已启用的模块。截图展示了在 DocBits 中核对结果的位置。每次更改和撤销都需要单独确认。

### 哪些文档类型会受到影响？

> 请显示贷项通知单的当前设置和更改预览，等待我确认。

![文档类型列表中的启用开关和提取开关](../../.gitbook/assets/doctypes-activation-20261207-zh.png)

核对文档类型和开关。如果当前值已变化，请重新生成预览。

| 任务|MCP 工具 |
| --- | --- |
| 查找设置|`find_setting` 查找匹配的设置。`run_config_checks` 检查当前配置。`search_docs` 搜索公开帮助文档。 |
| 修改单个值|`apply_setting` 仅生成预览。确认后，`confirm_setting_change` 保存新值。`undo_setting_change` 恢复原值。 |
| 修改关联设置|使用 `preview_settings_action` 查看影响范围。用 `confirm_settings_action` 确认。获得授权后可用 `undo_settings_action` 撤销更改。 |

### 为什么缺少导入记录？

> 请比较邮件和 FTP 的导入错误，不要显示连接信息，也不要修改配置。

![FTP 导入选项中的文件筛选和重试设置](../../.gitbook/assets/import-ftp-wizard-options-20261207-zh.png)

在这里核对文件名匹配规则和重试间隔。连接摘要不包含路径和文件名匹配规则。

| 任务|MCP 工具 |
| --- | --- |
| 检查来源|`read_import_email` 列出邮箱。`read_import_ftp` 显示 FTP 状态和失败次数。请与上次成功导入的记录对照。 |

### 为什么这个字段被标记？

> 请显示这张发票已保存的检查结果，并测试一条规则，不保存任何更改。

![可按文档和结果筛选的规则执行日志](../../.gitbook/assets/rule-execution-logs-page-20261207-zh.png)

在 NOVA 中使用文档 ID 查找执行记录。规则处于启用状态并不能证明它已执行。

| 任务|MCP 工具 |
| --- | --- |
| 核对记录|`list_validation_rules` 列出该文档类型的规则。`explain_document_rules` 解释已保存的结果。 |
| 测试一条规则|调用 `test_validation_rule` 时传入 `document_id`，并在 `rule_id` 和 `rule` 中任选其一。另用 `list_improvement_requests` 查看改进建议。 |

### 为什么采购订单未能匹配？

> 请检查是否已收到订单，并列出此供应商反复出现的差异。保持容差不变。

![采购订单设置中的数量容差和单价容差](../../.gitbook/assets/doc-type-settings-po-card-20261207-zh.png)

在考虑放宽容差之前，先核对计量单位。

| 任务|MCP 工具 |
| --- | --- |
| 检查导入|`get_po_sync_status` 按完整订单号查找。`read_po_matching` 显示当前的匹配设置。 |
| 发现规律|`touchless_get_po_match_patterns` 根据 `supplier_key` 分析过去 90 天内自动匹配失败后由用户手动完成匹配的情况。 |

## 健康状态与诊断

> *“DocBits API 和处理工作器现在是否正常？我当前以什么身份连接？”*

使用 `check_api_health`、`check_celery_health`、`get_current_user`。

---

## 提示

- **明确指定文档**——提供 ID 或准确的文件名最快；否则助手会先进行搜索。
- **导出前先请求预览**——`get_export_preview` 会在 `validate_and_export` 开始导出之前显示抬头字段和已匹配行的摘要。它并不是发送到 ERP 的文件。
- **权限仍然适用**——助手只能执行你的 DocBits 用户或 API 密钥获准执行的操作。审批和导出会遵循你的角色和 ACL。
- **谨慎对待生产环境**——MCP 会操作真实数据。在客户/生产环境中，优先使用读取/预览操作，并在审批、导出或删除前进行确认。
