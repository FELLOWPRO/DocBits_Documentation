# VESTA 12 月版本 V2612（计划发布）

> **自 2026 年 12 月 8 日起在沙盒环境提供，计划于 2026 年 12 月 16 日（星期三）部署到生产环境。**

本预告基于 12 月 11 日的沙盒版本。具体功能取决于最终发布的版本、已启用的模块及用户权限。

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/v6/zh.mp4" %}

## 新功能

V2612 为 DocBits 引入了两个 OCR 版本，分别是 **Nexus** 和 **Nexus Classic**。

### Company Brain

您可以就组织内的文档提问，并打开引用的原文核实答案。例如，将产品规格表与供应商证书进行对照，查看哪份证书最先到期，以及哪份证书未注明有效期。

管理员可以在**设置 → 模块 → 文档集成**中启用 Company Brain。团队可以将文档整理为知识库、共享资料，并使用智能体处理重复出现的问题。

如果启用了知识图谱，就可以查看供应商、采购物料及其证书之间的关系。团队可以把这些文档归入同一知识库，并指定智能体使用这些来源进行定期核查。管理员负责选择组织可以使用的模型和功能。Web App 11.55.6 包含 Company Brain 界面包 0.10.23。服务列表未单独列出 Company Brain 的服务器版本。

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md) · [设置知识库](../../advanced-functions-and-tools/knowledge-assistant/set-up-a-knowledge-base.md) · [带来源的聊天](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md)

### 订单接收

订单接收（Order Intake）可从客户邮件或粘贴的文本中生成待审核的销售订单。DocBits 会将每个订单行与物料主数据进行匹配。例如，客户订购了“两个过滤器”却没有提供物料编号，您可以比较候选物料，在审批前选出正确的过滤器。如果订单来自邮件，还可以向客户询问详情。

组织需订阅 **AI Workforce**。管理员需分配访问权限，并为 **Sales Order (Order Intake)** 配置有效的导出规则。目前暂不支持 PDF 订单。

沙盒中已确认成功向 **Infor M3** 导出一份订单。粘贴文本后，处理过程仍可能停滞。修复方案尚待在沙盒验证，其他 ERP 目标也有待确认。

[订单接收](../../end-user-and-partner-section/end-user-section/order-intake.md) · [如何激活](../../end-user-and-partner-section/end-user-section/order-intake.md#ru-he-ji-huo) · [检查新订单](../../end-user-and-partner-section/end-user-section/order-intake.md#jian-cha-xin-ding-dan) · [设置 ERP 导出（管理员）](../../end-user-and-partner-section/end-user-section/order-intake.md#she-zhi-erp-dao-chu-guan-li-yuan)

### 审批代理

**功能预告 · V2612 上线时间待确认**

休假期间，可指定代理人处理分配给您个人的审批。如遇临时缺勤，团队负责人可以立即设置代理。 [审批代理](../../end-user-and-partner-section/end-user-section/approval-delegation.md)

### 从 Touchless Intelligence 报告查到具体单据

选择人工干预原因，限定时间范围和文档类型，然后打开**文档**。侧栏会保留原因、受影响的环节、文档数量和筛选条件。按供应商搜索，即可查看同一问题是否影响多份单据。如果系统给出了修改建议，可以在详情中查看问题描述和修改预览。编辑所选建议后能否按预期应用，仍在测试中。

[使用仪表板](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-dashboard.md) · [变更提案和报告](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-change-proposals.md)

### 工作流、信息补充与导出

* **查找工作流。** 按文档 ID 搜索日志，在独立窗口中打开即可同时查看仪表板。在工作流卡片上添加备注，可让同事了解该步骤的背景。保存并重新打开卡片后备注能否保留，仍待验证。 [工作流日志](../../administration-and-setup/workflow/workflow-logs.md)
* **重新启动运行中的工作流。** 在仪表板上选择一份或多份文档，再指定需要重启的工作流。测试已确认可以通过对话框进行选择。实际执行、权限检查和日志记录仍待验证。
* **补充缺失信息。** 使用 *Pending Input* 时，接收人可以回答问题，文档本身保持只读。回复后，单据会返回团队。这一流程已在沙盒验证。邮件送达、提醒和到期处理仍待验证。 [Pending Input](../../end-user-and-partner-section/end-user-section/pending-input.md)
* **重试失败的导出目标。** 如果归档系统已接收单据，但 ERP 拒收，重试应只向 ERP 发送。候选版本已包含这项改动，尚待通过部分导出失败的场景进行端到端测试。

### 采购订单和电子发票

* **核对采购订单行。** PDF 与订单数据可分别滚动，小屏幕上 PDF 显示在数据上方。可按文档类型设置只列出可匹配的订单行，并通过“显示全部”展开。默认选择路径已验证，启用筛选后的完整流程仍待测试。 [采购订单仪表板](../../end-user-and-partner-section/end-user-section/purchase-order-dashboard.md)
* **追溯字段值。** 表头字段历史可以显示某个值何时来自数据提取、规则、脚本或主数据。部分来源组合仍在核查。脚本可读取电子发票的原始内容，包括发票预览中未显示的信息。在规则编辑器中选择该字段的功能仍待验证。

## 合作伙伴与咨询团队

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/partner/v3/zh.mp4" %}

**能为客户留出多少时间？** 用日常语言向 Company Brain 提问，即可在上传的客户指南中查找相关原文。通过 DocBits 聊天助手检查设置，再用 MCP 对比目标字段、整理交接事项。由客户核对 ERP 接收结果并审批变更。

> 以下为重复配置的估算，前提是已有 Infor 连接、已验证的字段配置和准备好的模板。尚未开展工时研究。

| 手动 | 使用聊天助手 | 使用 MCP |
| ---: | ---: | ---: |
| 240 分钟 | 175 分钟 | 159 分钟 |

在本示例中，核对字段的预计用时从 60 分钟降至 32 分钟。总计已包含这部分节省的时间。

每月使用 MCP 完成十次完整配置，预计可省 13.5 小时，还需扣除准备及返工时间。

[**测试模块**](../../administration-and-setup/setup/testing/testing-module/start-a-test.md) · 保存的测试可以在 DocBits 或通过已连接的 MCP 智能体重复运行和评估。此估算未计入复用测试步骤节省的时间。初级顾问可以直接提问，无需背诵菜单路径和字段名。

Infor 示例需要启用相应功能并具备所需权限。要通过 MCP 运行测试，组织管理员需在**设置 → Testing → 输入**中允许外部启动，并保持该标签页开启。

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md) · [设置助手](../../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../../advanced-functions-and-tools/docbits-mcp/README.md)

## 功能改进

布局编辑器支持撤销、重做和预览。仪表板导出的金额采用数值格式，日期采用 Excel 日期格式，可直接用于计算和排序。

* **布局与设置。** 可在布局列表中打开现有布局，系统不会自动新建布局。如果历史记录包含相关信息，设置助手会显示谁在何时停用了某项设置。
* **eDocs 与邮件账户。** 电子文档格式按国家分组，支持预览 XML、JSON 和 PDF。管理员可以在 OAuth 邮件账户的编辑页面更换客户端密钥。该页面已经验证，更换密钥后的实际导入仍待测试。
* **Live Testing。** 可在已登录的浏览器中导入 JSON 测试模板，也可通过 MCP 启动测试。删除、撤销或调整已录制步骤的顺序后，页面上的步骤编号与执行日志一致。 [模板](../../administration-and-setup/setup/testing/testing-module/templates.md)

## 性能优化

应用在每次会话中只获取一次订阅信息，按需加载余额。保存文档时，DocBits 只清除相关缓存条目，并避免重复处理提取结果。

在沙盒环境中，使用 10.02 MB 的模拟文档进行测试时，数据准备这一步的耗时**缩短了 54.8%**。处理整份文档能够节省多少时间取决于文档大小、规则和系统负载。

* **启动应用。** 两个新建的沙盒会话各发出一次订阅信息请求。八次请求的耗时为 50–118 毫秒，平均 77.9 毫秒。打开用量页面时才单独加载余额。
* **保存大文档。** 在上述测试中，数据准备耗时从 84.6–93.7 毫秒降至 36.9–41.0 毫秒。沙盒中观察到的 762 次保存均未出现数据清理错误。四个 API 实例均已验证保存后只清除相关缓存条目。
* **并行处理。** API 批量查询主数据别名和字段校验规则。自动扩缩容现在考虑普通优先级任务的积压。搜索索引修复会在首批任务完成后继续，并跳过已停用向量搜索的组织。生产环境的实际响应时间需在上线后测量。

## 错误修复

* 处理 CII 发票时，价格附加费现已计入对应行的费用和发票表头的费用总额。
* 重新加载页面后，按条形码或二维码拆分文档的设置仍会保留。在经办人筛选器中滚动时，列表不再跳回顶部。
* 重新导入大型采购订单时会保留订单行。工作流达到嵌套层数上限时，会显示停止执行的原因。

* **提取与匹配。** 读取提取结构时遇到暂时性数据库超时，系统会重试。以文本形式传入的数量容差不会再阻塞导出。在预发布环境中，同一份含 7,000 行的采购订单连续导入两次后保留了全部订单行。
* **仪表板与供应商。** 即使单据不在仪表板当前显示的结果中，也可通过直接链接打开工作流日志。即使先前配置的自定义字段已被移除，仍可打开新建供应商对话框。任务视图按本地习惯排列日期中的日和月。
* **报表与导出。** Touchless 报告使用服务器的完整计数计算诊断比率。在已测场景中，系统会解释为何拦截重复导出。仪表板批量导出任务会在超时前释放锁。在较早的沙盒版本中，八小时内观察到 472 次运行，均未超时。

## 版本数据

* **与本次发布相关的拉取请求共 1,804 个**，统计时段为 11 月 17 日至 12 月 11 日欧洲中部时间 18:05。其中 1,751 个来自 16 个服务的版本历史，53 个来自新增的 Company Brain 软件包。17 个代码库在此期间共合并了 4,679 个拉取请求，其中包括这些候选版本以外的改动。
* **新增 15,392 个、移除 2,528 个测试定义**，16 个服务代码库净增 12,864 个。另在 594 份不同的质量报告中，识别出 1,855 个首次记录的测试用例编号，以及 9,097 个有结果的测试步骤。
* **欧洲和美国沙盒中至少有 486,712 次自动化测试执行产生了结果**，其中 480,502 次通过、6,210 次失败，另有 7,701 次跳过。统计包含跨版本重复运行。其中有 49,561 次有结果的执行可以确认源代码修订或文件树与列出的候选版本一致。

最终验收还包括第二级审批权限、部分导出成功后的重试、OCR 处理，以及 Company Brain 的激活和不同组织之间的来源访问隔离。

## 12 月 11 日生产环境与沙盒版本对照

两个环境均报告已加载 15/15 项服务。另列的 Ideas 有版本号，没有健康状态标记。Auth Bridge 的两份源代码树仅版本和部署标记不同。Company Brain 的 53 个拉取请求另计，不在下表各行中。

| 组件 | 生产版本 | 沙盒候选版本 | 相关拉取请求数 |
|---|---|---|---:|
| API Service | 12.83.695.6 | 14.0.70 | 699 |
| Auth Bridge | 0.5.16.1 | 0.5.16 | 1 |
| Auth Service | 1.78.137 | 1.94.34 | 104 |
| Autoaccounting Service | 1.21.33 | 1.27.11 | 37 |
| Barcode Service | 1.18.42 | 1.23.16 | 29 |
| Docflow Service | 2.10.94 | 2.22.34 | 85 |
| Docnet Service | 1.56.43 | 1.62.19 | 32 |
| Email Service | 1.41.61 | 1.49.20 | 42 |
| Extraction Service | 1.55.133.3 | 1.71.32 | 63 |
| FTP Service | 1.32.65 | 1.41.9 | 34 |
| Fulltext Service | 1.42.88 | 1.52.33 | 90 |
| Ideas Service | 0.3.18 | 0.3.21 | 3 |
| OCR Service | 1.10.46 | 1.16.17 | 61 |
| Operator Service | 1.42.38 | 1.48.11 | 43 |
| Pomatch Service | 1.59.104 | 1.73.19 | 75 |
| Web App | 11.35.2.3 | 11.55.6 | 353 |

[发行说明](README.md) · [VESTA 11 月版本 V2611](vesta-hotfix-18-november-2026.md)
