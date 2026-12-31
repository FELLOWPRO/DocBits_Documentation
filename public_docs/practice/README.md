# 您想在 DocBits 中做什么？

[5 分钟核对发票](invoice-check.md) · [20 个搜索示例](search-examples.md) · [按症状排查问题](diagnosis.md) · [配置与验收](implementation.md)

[15 分钟核对第一张发票](first-invoice.md) · [按任务查找 50 个实践案例](50-cases.md) · [示例](../advanced-functions-and-tools/docbits-mcp/examples.md)

## 遇到了什么问题？

**找不到发票** · 再次上传前先检查筛选条件和上次成功导入的时间。 [导入](../administration-and-setup/settings/document-processing/import/README.md)

**字段标红** · 将 OCR 文本与原件对照，再查找标记该字段的规则。 [规则执行日志](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

**采购订单不匹配** · 核对编号、供应商和单位。总计 118 欧元，已匹配 50 欧元，还剩 68 欧元。 [采购订单匹配界面](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

**审批未完成** · 在审批历史中查看当前阶段。若支持代理审批，请另行核对代理设置。 [审批历史](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

**导出结果不明** · 再次导出前核对目标系统、时间和外部单据 ID。 [LN 和 CSD 集成检查清单](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

## 访问权限和更改

岗位名称不代表系统权限。使用设置助手需要有权访问设置，且组织已启用助手。文档中的验证助手可以解释阻止处理的字段。MCP 使用所连接账户的权限。

[访问控制](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [设置助手](../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../advanced-functions-and-tools/docbits-mcp/README.md)

## 客户 · 查找并核对发票 <a href="#role-1" id="role-1"></a>

先确认组织和发票状态。打开文档，将标记区域与原件进行比较。若无权访问设置，请将文档 ID 和时间告知管理员。

[15 分钟核对第一张发票](first-invoice.md) · [全局快速搜索](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [验证界面](../end-user-and-partner-section/end-user-section/validation-screen/README.md) · [采购订单匹配界面](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

[客户 · 发票未导入](50-cases.md#chat-1)

## 初级顾问 · 配置文档类型 <a href="#role-2" id="role-2"></a>

设置贷项通知单时，依次检查已启用的文档类型、字段组和主数据。分别测试有采购订单、无采购订单和发票号为空的情况。验收前不要启用草稿。

[激活或停用文档类型](../administration-and-setup/settings/global-settings/document-types/activation.md) · [添加和编辑字段](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) · [主数据设置](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) · [自定义验证规则](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) · [导入](../administration-and-setup/settings/document-processing/import/README.md)

[初级顾问 · 设置贷项通知单](50-cases.md#chat-2)

## 高级顾问 · 排查问题 <a href="#role-3" id="role-3"></a>

根据文档 ID、时间和规则版本找到第一个异常步骤。与同一供应商的正常单据进行对照，分别核对单位、数量和价格。

[规则执行日志](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) · [使用了哪种提取路径？](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) · [M3 API 导出诊断指南](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) · [LN 和 CSD 集成检查清单](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

[高级顾问 · 追踪验证规则](50-cases.md#chat-3)

## 组织管理员 · 检查权限和日常运行情况 <a href="#role-4" id="role-4"></a>

每天检查待处理的导入和导出。每周按来源和规则汇总错误。每月检查组权限和审批代理设置。每次更改都要记录组织、原值和预期效果。

[Settings Assistant：聊天可以做什么](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) · [访问控制](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [审批代理](../end-user-and-partner-section/end-user-section/approval-delegation.md) · [日志和历史](../administration-and-setup/setup/testing/testing-module/logs.md)

[组织管理员 · 更改二维码提取设置](50-cases.md#chat-5)

请助手展示停用二维码提取会有什么变化。可以省略截图中的技术名称。打开设置的链接会进入设置页面，点击应用建议的按钮则会打开预览。

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-zh.png" alt="整个组织的二维码提取设置预览" width="375"><figcaption><p>整个组织的二维码提取设置预览</p></figcaption></figure>

请核对组织和变更方向。本版本的预览将启用和停用显示为“在”和“离开”。本例建议从**启用改为停用**。若无法确定原值或目标值，请取消并到设置页面核实。本例选择取消，因此原值不变。请在核实并批准修改后再点击确认。随后重新查看当前值，如果提供撤销选项，请注意剩余时间。

## 合作伙伴 · 准备客户验收 <a href="#role-5" id="role-5"></a>

确认环境、组织和已启用的模块。使用虚构单据，记录预期结果、实际结果、版本和负责人。逐个组织核对用户组和引用对象。

[使用 DocBits 测试发票自动化](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [模板](../administration-and-setup/setup/testing/testing-module/templates.md) · [输入](../administration-and-setup/setup/testing/testing-module/inputs.md) · [日志和历史](../administration-and-setup/setup/testing/testing-module/logs.md)

## 三个审批测试场景

测试金额正好等于阈值及刚好超过阈值的情况。 [高级案例：发票路由](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md)

若支持代理审批，请在代理期开始前、期间和结束后各测试一次。 [审批代理](../end-user-and-partner-section/end-user-section/approval-delegation.md)

对于两级审批，按成本中心检查接收人及顺序。若缺少分配关系，请记录上报过程并停止导出。 [配置和测试发票审批](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)

[使用决策表的两步审批](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/zh/index.html?v=short-workflow-two-step)

没有找到答案？请在支持工单中注明搜索词、页面、语言和预期结果。请从截图中移除客户数据和登录凭据。 [创建工单](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)
