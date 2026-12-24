# DocBits MCP

岗位名称不代表系统权限。使用设置助手需要有权访问设置，且组织已启用助手。文档中的验证助手可以解释阻止处理的字段。MCP 使用所连接账户的权限。

[示例](examples.md) · [按任务查找 50 个实践案例](../../practice/50-cases.md) · [设置助手](../../administration-and-setup/settings/settings-assistant/README.md)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/docbits-mcp-admin/v1/zh.mp4" %}

DocBits 提供了一个 **Model Context Protocol (MCP)** 服务器，让 AI 助手可以直接在聊天或编码会话中处理您的文档、提取、搜索、分析和配置。任何兼容 MCP 的客户端都可以连接：**Claude Code**、**Claude Desktop**、**Google Gemini CLI**、**OpenAI Codex**，或任何自定义集成。

该服务器挂载在 DocBits API 的 `/v3/mcp` 路径下，并限定于您的组织范围 — 每次调用都使用连接用户（或 API 密钥）的权限运行。

{% hint style="info" %}
**端点 — 请使用您所在的区域（EU 或 US）：**

* 生产环境（EU）— `https://eu.api.docbits.com/v3/mcp`
* 生产环境（US）— `https://us.api.docbits.com/v3/mcp`

有关完整的主机列表以及如何使用 OAuth 登录，请参阅[设置与配置](setup-and-configuration.md)。
{% endhint %}

## 可以做什么？

借助 DocBits MCP，助手可以代表您：

* **查找和读取文档** — 列出、搜索（全文和字段搜索）、打开文档、读取其状态、日志、页面图像和导出预览
* **处理提取的数据** — 读取提取的字段和表格、更正字段值、使用 AI 提取表格、验证、审批并导出到您的 ERP
* **查询仪表板** — 使用自然语言运行仪表板查询并检查搜索功能
* **获取分析数据** — 执行摘要、成功率、处理量趋势、热门文档类型和待处理任务详情
* **处理电子发票（eDocs）** — 列出电子文档类型、测试和验证电子文档、管理自定义提取属性
* **读取和更改配置** — 组织首选项、文档类型、字段设置、用户和缓存
* **检查运行状况** — API 和 Celery 运行状况、当前用户和 API 信息

## 工具概览

DocBits MCP 将一百多个工具分为以下类别（具体数量会随着每次发布而增加；您的助手会列出当前工具集）。大多数工具对应现有的 DocBits REST 端点，请参阅 [API 参考](https://api.docbits.com/docs)了解请求和响应详情。助手会根据您的请求自动选择合适的工具；下表列出了可用工具。

**作用**表示工具仅读取数据（*读取*），还是可以进行更改（*写入*）。写入类工具会更改组织的文档、设置或规则，或者启动处理。**主要参数**列出最重要的参数；`*` 表示必填参数。

### 文档与处理

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `list_documents` | 列出组织的文档（可筛选） | 读取 | `limit`, `skip` |
| `get_document`<br>`get_document_by_name` | 按 ID 或文件名打开文档 | 读取<br>读取 | `doc_id`\*<br>`name`\* |
| `upload_document` | 上传新文档以进行处理 | 写入 | `file_content_base64`, `file_name`, `doc_type`, `source` |
| `get_document_status` | 查看文档当前的处理流水线状态 | 读取 | `doc_id`\* |
| `get_document_logs` | 查看文档的处理日志条目 | 读取 | `doc_id`\*, `hours`, `services`, `log_level`, `limit` |
| `query_org_logs` | 分页查看组织的服务日志 | 读取 | `page` |
| `restart_document` | 重新运行处理流水线 | 写入 | `doc_id`\* |
| `delete_document` | 删除文档 | 写入 | `doc_id`\* |
| `get_pending_documents_count` | 查看等待验证的文档数量 | 读取 | – |

### 提取与验证

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `get_extracted_fields`<br>`get_document_fields` | 读取提取的抬头字段 | 读取<br>读取 | `doc_id`\*<br>`doc_id`\* |
| `get_document_for_validation`<br>`get_next_document` | 按验证屏幕的方式打开文档；获取队列中的下一份文档 | 读取<br>读取 | `doc_id`\*<br>`current_doc_id`\*, `status`, `doc_type` |
| `get_page_image` | 获取页面图像以进行目视检查 | 读取 | `doc_id`\*, `page` |
| `update_document_fields` | 更正或设置字段值 | 写入 | `doc_id`\*, `fields`\*, `tables` |
| `validate_document` | 运行字段验证规则 | 写入 | `doc_id`\* |
| `approve_document` | 审批已验证的文档 | 写入 | `doc_id`\*, `notes` |
| `validate_and_export` | 验证文档，然后导出到 ERP | 写入 | `doc_id`\*, `ignore_field_validation_errors`, `status_after_export` |
| `get_export_preview` | 导出前抬头字段和已匹配行的摘要；并非发送到 ERP 的文件 | 读取 | `doc_id`\* |

### 表格提取

验证屏幕和表格列设置中针对行项目表格的所有功能。配置工具会更改组织的文档类型；提取和更正工具针对单份文档操作；规则工具则保存 DocBits 为已识别版式学习到的内容。

#### 配置

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `list_tables` | 组织的所有行项目表格，包括继承的默认表格 | 读取 | – |
| `get_table_config` | 文档类型的列，以及“是必须的”/“只读”/“隐”/“利用人工智能”标记 | 读取 | `doc_type`\* |
| `create_table` | 为文档类型添加第二个行项目表格 | 写入 | `doc_type_name`\*, `table_name`\* |
| `delete_table` | 从文档类型中移除行项目表格及其列；默认表格无法删除 | 写入 | `table_id`\* |
| `add_table_column` | 向表格添加列 | 写入 | `table_name`\*, `column_name`\*, `title`\*, `column_type`, `is_required`, `is_hidden` |
| `delete_table_column` | 从表格中移除列 | 写入 | `column_id`\* |
| `set_ai_table_config` | 为组织开启或关闭表格提取和 AI 表格提取，并设置视觉模式（`off`、`vision`、`hybrid`、`auto`） | 写入 | `enabled`, `use_vision`, `vision_mode` |

#### 提取

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `extract_table_ai` | 对文档运行 AI 表格提取（文本或视觉模式） | 写入 | `doc_id`\*, `table_name` |
| `extract_table_only` | 仅提取表格，不处理抬头字段（使用规则或 AI） | 写入 | `doc_id`\*, `mode`, `table_name` |
| `extract_table_nonai` | 根据您传入的坐标进行基于规则的提取，这是通过 API 训练表格的第一步 | 写入 | `doc_id`\*, `table_extraction_data`\*, `table_name` |
| `get_extracted_tables` | 读取提取的行项目表格 | 读取 | `doc_id`\*, `table_name` |

#### 更正

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `preview_ai_table_formatting` | 显示格式更改会对 AI 表格产生什么影响，不保存文档或规则 | 读取 | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_ai_table_formatting` | 重新格式化 AI 表格：添加 AI 指令、重新映射或隐藏列 | 写入 | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_table_feedback` | 将用户的更正应用于 AI 表格或基于规则的表格 | 写入 | `doc_id`\*, `table`\*, `mode`, `table_name`, `feedback`, `ai_tags` |
| `remap_table_columns` | 更改提取列与配置列之间的对应关系；仅适用于基于规则的表格 | 写入 | `doc_id`\*, `data`\*, `table_name`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |

#### 规则

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `list_table_rules` | 适用于某份文档的所有已保存表格规则 | 读取 | `doc_id`\* |
| `save_table_rules` | 为已识别的版式保存来自 `extract_table_nonai` 的坐标规则 | 写入 | `doc_id`\*, `tables`\*, `doc_type`\* |
| `save_table_training_rules` | 将最终更正后的表格保存为规则，使该版式的下一份文档以相同方式提取 | 写入 | `doc_id`\*, `table`\*, `doc_type` |
| `delete_table_training_rules` | 删除该文档版式的已保存规则；下一份采用此版式的文档将回退到 AI | 写入 | `doc_id`\* |

#### 报告

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `get_table_extraction_report` | 某份文档的表格或某个供应商的表格是如何提取的（规则、AI、模型），并提供预览 | 读取 | `doc_id`, `supplier_number`, `scope`, `mode`, `start_date` |
| `list_table_report_suppliers` | 可以生成报告的供应商 | 读取 | `limit`, `include_configuration` |
| `explain_table_extraction` | 说明文档的 AI 表格如何得出其中的值：配置、运行、列映射和建议 | 读取 | `doc_id`\*, `table_name`, `language` |
| `compare_table_extraction_models` | 使用 Full、Fast 和 Nexus 层级提取某个供应商的同一份文档并比较表格；不保存任何内容，AI 调用会计费 | 读取 | `supplier_number`\*, `doc_id`, `table_name`, `page` |

### 搜索与仪表板

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `search_documents`<br>`search_documents_by_name` | 全文和文件名搜索 | 读取<br>读取 | `keyword`, `limit`, `raw_query`, `is_fulltext`<br>`name`\*, `limit` |
| `query_document_dashboard` | 使用自然语言查询仪表板 | 读取 | `order_by_field`, `search`, `doc_type`, `limit` |
| `explain_document_dashboard_query` | 显示查询的解释方式 | 读取 | `order_by_field`, `search`, `doc_type` |
| `get_search_capabilities` | 查看组织已启用的搜索功能 | 读取 | – |
| `diagnose_document_search` | 并排检查某份文档为何会或不会出现在特定搜索结果中，以及经典搜索与全文搜索的差异 | 读取 | `doc_id`\*, `raw_query`\*, `expected_org_id`\* |
| `inspect_document_search_index` | 检查文档是否存在于文档、文本和向量索引中，以及各索引的写入时间 | 读取 | `doc_id`\*, `expected_org_id`\* |
| `get_dashboard_columns` | 读取文档仪表板上显示的列 | 读取 | `dashboard_type`, `doc_type` |

### 无人干预智能

了解文档为何需要人工介入，以及如何减少这种情况。此处的工具均为只读，只有 `touchless_apply_change` 除外；该工具只会写入一项已预览的设置更改。

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `touchless_get_summary` | 组织的无人干预评分卡：按期间和细分统计未经人工干预处理的文档数量 | 读取 | `period`, `doc_type` |
| `touchless_list_segments` | 可用于细分数据的值（供应商、文档类型等） | 读取 | `field`, `period`, `doc_type` |
| `touchless_rank_supplier_opportunities` | 按供应商导致的人工工作量进行排名 | 读取 | `period`, `limit`, `offset`, `order_by_field` |
| `touchless_diagnose_supplier` | 诊断某个供应商的文档为何会停止处理并等待人工介入 | 读取 | `supplier_key`\*, `period`, `window` |
| `touchless_get_issue_cluster` | 查看一个重复出现的问题及其影响的文档 | 读取 | `issue_signature`\*, `window`, `limit`, `offset` |
| `touchless_get_document_trace` | 查看一份文档的完整无人干预处理历史 | 读取 | `doc_id`\* |
| `touchless_explain_pipeline` | 查看文档或问题集群在处理流水线的哪个环节停止 | 读取 | `doc_id` 和 `issue_signature` 中恰好一个；另有 `window` |
| `touchless_explain_po_match`<br>`touchless_get_po_match_evidence` | 查看采购订单匹配成功或失败的原因，以及规则集和容差计算 | 读取<br>读取 | `doc_id` 和 `issue_signature` 中恰好一个；另有 `window`<br>`issue_signature`\*, `window` |
| `touchless_get_recommendations` | 查看建议的更改内容，而不只是已发现的问题 | 读取 | `supplier_key`, `window` |
| `touchless_list_change_proposals` | 查看能够提高无人干预率的设置更改及其预期提升幅度 | 读取 | `issue_signature`, `window`, `min_lift_pp` |
| `touchless_preview_change` | 对一项建议进行试运行：不会写入任何内容 | 读取 | `proposal_id`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_apply_change` | 将一项已预览的建议应用到组织 | 写入 | `proposal_id`\*, `preview_token`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_verify_change` | 查看已应用的更改实际带来的收益 | 读取 | `change_id`\*, `window` |

从发现问题到检查已应用更改的完整流程，请参阅 [Touchless MCP](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-mcp.md)。

### 分析与 BI

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `get_executive_summary` | 组织的高级 KPI | 读取 | `period` |
| `get_success_rates` | 无人干预处理率 / 直通率 | 读取 | `period` |
| `get_volume_trends` | 随时间变化的文档处理量 | 读取 | `period`, `step` |
| `get_top_document_types` | 最常见的文档类型 | 读取 | `period` |
| `get_pending_tasks_detail` | 未完成工作的详情 | 读取 | `max_age_hours` |

### 电子文档（电子发票）

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `list_electronic_document_types` | 支持的电子发票格式（ZUGFeRD、XRechnung、Factur-X、UBL 等） | 读取 | – |
| `test_electronic_document` | 对电子文档样本进行分类和提取 | 读取 | `file_content_base64`, `file_name`, `doc_type` |
| `verify_electronic_documents`<br>`validate_all_edocs` | 验证电子文档提取 | 写入<br>读取 | `limit`, `fixture_filter`, `pdf_only`<br>`fixture_filter`, `limit` |
| `list_edoc_custom_attributes`<br>`create_edoc_custom_attribute` | 管理自定义提取属性 | 读取<br>写入 | `electronic_document_type`\*, `doc_type_key`<br>`electronic_document_type`\*, `attribute_name`\*, `attribute_value`\*, `doc_type_key` |

### 主数据

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `get_supplier_invoice` | 按发票、供应商或文档读取已持久化的供应商发票（BOD）数据 | 读取 | `invoice_id`、`supplier_id`、`document_id` 中恰好一个 |

### 配置、管理与运行状况

| 工具 | 描述 | 作用 | 主要参数 |
| --- | --- | --- | --- |
| `get_preferences`<br>`get_preference`<br>`set_preference` | 读取和更改组织首选项 | 读取<br>读取<br>写入 | –<br>`key`\*<br>`key`\*, `value`\* |
| `list_document_types`<br>`get_field_settings` | 检查文档类型和字段设置 | 读取<br>读取 | –<br>`doc_type`\*, `profile` |
| `list_users` | 列出组织用户 | 读取 | – |
| `clear_org_cache` | 清除缓存的配置 | 写入 | – |
| `check_api_health`<br>`check_celery_health` | 服务运行状况 | 读取<br>读取 | –<br>– |
| `get_current_user`<br>`get_api_info` | 身份和 API 元数据 | 读取<br>读取 | –<br>– |

文档提取相关的键，请参阅[偏好键](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#preference-keys)。

## 后续步骤

* [**设置与配置**](setup-and-configuration.md) — 连接 Claude Code、Gemini CLI 或 Codex（使用登录或 API 密钥）
* [**示例**](examples.md) — 客户让助手执行的实际任务
* [**电子文档（eDocs）**](edocs-mcp/) — 深入了解 eDoc 工具：检查/测试电子发票处理，并管理自定义提取/预览规则（相同端点，相同登录）
* [**工作流与卡片（DocFlow）**](docflow-mcp/) — 管理高级工作流和合作伙伴卡片

{% hint style="info" %}
**一个 MCP，满足所有需求。** eDoc 工具和 **工作流与卡片（DocFlow）** 工具运行在**同一个** `api.docbits.com/v3/mcp` 端点上，并使用相同的 DocBits 登录凭据。DocFlow 工具在该端点中的前缀为 `docflow_`（例如 `docflow_list_workflows`）；DocFlow 页面则使用它们不带前缀的名称进行说明。仍然可以直接连接到 DocFlow 主机，但现在已无此必要。
{% endhint %}

[使用 Claude 或 Codex 配置 DocBits](configuration-with-claude-or-codex.md)：连接、提示词、预览、版本化更改、验证与回退。
