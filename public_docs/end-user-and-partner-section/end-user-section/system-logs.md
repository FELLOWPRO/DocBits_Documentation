# 系统日志

导入后找不到文档，或导出失败时，可以在**系统日志**中搜索文档编号。对比故障发生前后的消息，找出报错的服务和时间，并查看其他文档是否遇到了同样的问题。

## 访问页面并选择选项卡

如果你有[管理员权限](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/users/admin-privileges.md)，请在当前 DocBits 环境中打开 `/system-logs`，或通过[全局快速搜索](global-quick-search.md)查找**系统日志**。如果没有访问权限，请[提交支持工单](technical-support-in-docbits/create-a-ticket.md)。要收集当前浏览器会话的诊断信息，请使用[调试收集器](technical-support-in-docbits/debug-collector.md)。

选项卡名称仍以英文显示。排查故障时，请先打开 **Log Entries**。

| 选项卡 | 用途 |
| --- | --- |
| **System Overview** | 查看系统可用性和文档处理指标的示例 |
| **Performance Metrics** | 计划按组织和供应商展示性能图表，帮助定位处理瓶颈 |
| **Error Analysis** | 计划汇总重复出现的错误及其发生频率 |
| **Real-time Monitoring** | 计划实时显示新增的日志条目 |
| **Service Health** | 计划显示各项服务的运行状态 |
| **Log Entries** | 搜索、查看和导出日志条目 |

<figure><img src="../../.gitbook/assets/system-logs-overview-zh.png" alt="系统日志的 System Overview 选项卡中显示 HEALTHY 的仪表盘"><figcaption><p>HEALTHY 是固定的演示值。请在 Log Entries 中查看实际的错误记录。</p></figcaption></figure>

## 查找一次操作

1. 点击日历图标，设置**开始日期**和**结束日期**。默认查询最近七天的记录。
2. 在**日志级别**中选择需要的级别，例如 **ERROR**。在**服务**中选择相关组件。首次打开页面时，即使该字段为空，系统也会查询 `doc2-api`。
3. 在**搜索文本**中输入文档编号或批次 ID，点击**应用过滤器**。点击**清除**会重置筛选条件并恢复最近七天的时间范围，已记录的日志仍会保留。

<figure><img src="../../.gitbook/assets/system-logs-filters-zh.png" alt="日期、日志级别、服务和文本筛选条件，下方是五张统计卡片和表头"><figcaption><p>图中已隐藏统计数字。点击“错误”卡片即可只看该级别的条目。</p></figcaption></figure>

## 查看统计数字和消息详情

**总日志数**、**错误**、**警告**、**信息**和**调试**五张卡片会根据所选服务和搜索文本更新。即使更改列表的日期范围，卡片仍统计最近七天的数据。点击相应卡片可按级别筛选，点击总数可取消级别筛选。

在**表格视图**中点击一行，即可查看时间戳、日志级别、服务和完整消息。用箭头切换到上一条或下一条记录，点击 **×** 关闭详情。你可以在表格下方翻页或更改每页显示的条目数。

## 导出日志并提交给支持团队

切换到**原始视图**，即可用纯文本查看相同的日志条目。点击**导出日志**，请求下载包含筛选结果的文本文件。

<figure><img src="../../.gitbook/assets/system-logs-raw-zh.png" alt="导出日志按钮和表格视图、原始视图切换按钮"><figcaption><p>切换到原始视图后会出现导出日志按钮。</p></figcaption></figure>

将文件附到工单之前，请核对时间范围和消息内容，并移除机密信息。如果列表无法加载，请在工单中注明发生时间、相关服务和屏幕上的错误消息。
