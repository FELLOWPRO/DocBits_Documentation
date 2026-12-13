---
description: 使用 Claude 和 DocBits MCP 设计发票 Workflow，选择其中的卡片，并在激活前测试各项决策。
---

# 使用 Claude 设计 Workflow

描述你想自动化的流程，并与 Claude 一起逐步梳理。你可以选择由什么启动 Workflow、决定哪些发票需要审核，并规划数据缺失时应该发生什么。然后在 DocBits 中构建该流程并检查结果。

## 设计你的 Workflow · Berlin

从你业务中已经在使用的一条规则开始。在这里，金额超过 1,000 的发票进入审核，而总额为 1,000 或以下的发票走标准路径。Claude 帮助说明这些决策并测试自定义条件。之后你可以在 DocBits Workflow Builder 中检查已连接的流程。

*视频语言 · 英语*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-workflow-design-office-preview-admin/v5/en.mp4" %}

[观看带英文字幕的视频](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-workflow-design-office-preview-admin/v5/en.html)

> 帮我设计一个发票 Workflow。将总额超过 1,000 的发票转至审核，正常处理总额不超过 1,000 的发票，并把无效值送入更正路径。说明应使用哪些卡片，以及如何测试这些条件。然后帮我在激活之前在 DocBits 中检查路由。

视频中的八个测试覆盖了该自定义条件。DocBits 中展示的 Workflow 是使用标准卡片构建的草稿。请单独审核并安装自定义卡片，并在激活前在你的环境中测试完整流程。

## Workflow 规划：讲解

*视频语言 · 英语*

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-workflows-feature/v1/en.mp4" %}

[打开视频播放器](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/mcp-workflows-feature/v1/en.html)

## 试试这个问题

> 帮我规划一个发票 Workflow。检查总额，并将超过 1,000 的发票转至审核。在我们构建之前，说明我需要哪些卡片。

接着问：

> 解释这个测试结果。哪个条件匹配了？该操作做了什么，我接下来应该测试什么？

当某条路由的表现与你预期不同时，请 Claude 解释测试结果。录制的演示以一次卡片查找和一条测试结果为例。

## 在文档中继续

- [使用 DocFlow MCP 的 Workflows 和 Cards](../docflow-mcp/README.md)
- [Workflow 工具](../docflow-mcp/workflow-tools.md)
- [面向开发者的 Card SDK 工具](../docflow-mcp/card-sdk-tools.md)
- [查看所有视频示例](README.md)
