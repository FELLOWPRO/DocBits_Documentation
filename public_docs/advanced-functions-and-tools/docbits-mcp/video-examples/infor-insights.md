---
description: 将 DocBits 连接到 Claude，就你已同步的 ERP 数据提问，比较订单与交货单及发票，并创建图表和报告。
---

# 在 Claude 中使用您的 ERP 数据

请 Claude 比较你订购了什么、收到了什么以及开了哪些发票。它使用已同步到 DocBits 的 ERP 记录，因此你可以跟进数量差异、索取源文档，并把结果做成图表。

## 将 DocBits 连接到 Claude

1. 在 Claude 中将 DocBits MCP 添加为自定义连接器。[Quick Connect](../quick-connect.md) 列出了适用于你所在区域和环境的端点。在公司 Claude 账户上，你的管理员可能需要先添加该连接器。
2. 使用你的 DocBits 登录信息进行连接并批准访问。
3. 在启用 DocBits 连接器的情况下开始新的聊天。询问 Claude 它可以读取哪些数据，然后针对一个你熟悉的订单试着提问。

Claude 使用你的 DocBits 账户的权限。你可以询问的 ERP 记录，就是 DocBits 中可用的那些记录。

## ERP 洞察 · London

从一张采购订单开始，请 Claude 将其与交货单和发票进行核对。你可以在同一对话中跟进任何差异，并询问它使用了哪些文档。

*视频语言 · 英语*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.mp4" %}

[观看带英文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-erp-insights-office-preview-admin/v5/en.html)

> 将采购订单 [number] 与其交货单和发票进行比较。用图表显示每一行的数量，并说明任何差异。不同的计量单位要分开处理，并列出你比较过的文档。

## 查找反复出现的供应商问题

你也可以询问跨多个订单的规律：

> 哪些供应商反复交付的数量少于我们订购的数量？将订单与交货记录和发票进行比较。按供应商显示差异，并列出我应该检查的记录。

如果你的记录中包含约定的交货日期和实际收货日期，可以试试：

> 哪些供应商在约定日期之后交货？用图表显示这些延迟交货。列出任何缺少日期的记录，以便我知道你无法核实哪些内容。

## Infor 洞察与晨间简报：讲解

*视频语言 · 英语*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.mp4" %}

[打开视频播放器](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-infor-insights-feature/v1/en.html)

## 试试这个问题

> 我应该先看哪些 Infor 导出问题？将存储在 DocBits 中的响应按原因分组，并用图表显示。告诉我接下来该做什么，并说明这些数据是何时记录的。

在根据结果采取行动之前，请先确认数据最后一次记录或同步的时间。

## 让简报成为日常

一旦你有了满意的报告，就可以用同样的问题来做每日简报：

> 在 [timezone] 的 08:00 准备一份工作日简报。包括数量差异、你可以核实的延迟交货，以及我应该优先审核的发票。添加图表，并列出每个问题背后的文档。

在受支持的 Cowork 或 Claude 账户中，使用 [Claude 的定时任务](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) 来进行设置。保存之前，请检查建议的时间表、时区和 DocBits 访问权限。08:00 是计划的开始时间；最终报告可能会更晚送达。

## 在文档中继续

- [分析与报告提示词](../examples.md#analytics-and-reporting)
- [连接 DocBits MCP](../setup-and-configuration.md)
- [查看所有视频示例](README.md)
