# 分析

> **原来的分析页面已由活动与审计页面取代。** 打开 `/settings/analytics` 会进入**活动与审计**页面的**登录**选项卡。要排查登录失败的原因，请参阅[登录记录](../global-settings/groups-users-and-permissions/users/login-analytics.md)。

<figure><img src="../../../.gitbook/assets/users-signins-20261207-zh.png" alt="每日登录次数图表和列出每次登录尝试及其结果的表格"><figcaption><p>选择时间范围，再按登录结果筛选记录。</p></figcaption></figure>

**旧版界面**

以下内容可帮助您解读旧版报告。组织管理员以前可以在分析页面查看日志、登录尝试和 API 使用情况，并通过 **View Event Logs** 查看单个事件。

<figure><img src="../../../.gitbook/assets/dbdc-13-analytics-overview-zh-20261030-final.png" alt="旧版分析页面中的四个选项卡、日志筛选器和四张汇总卡片"><figcaption><p>此图显示旧版分析页面中的示例数据。</p></figcaption></figure>

## 选项卡

| 选项卡 | 说明 |
|--------|------|
| **Logs Analytics** | 日志级别分布、时间变化趋势和按服务细分的数据。 |
| **Auth Security** | 身份验证事件、登录尝试和安全指标。 |
| **API Metrics** | API 请求量、响应时间和错误率。 |
| **Executive Dashboard** | 面向组织管理员的概览；是否可用取决于您的角色。 |

各选项卡有各自的时间设置。切换选项卡后，请再次检查所选时段。

## 日志筛选器

| 筛选器 | 说明 |
|--------|------|
| **Time Range** | 选择 **Last Hour**、**Today**、**Last 7 Days**、**Last 30 Days** 或 **Custom**。自定义范围会显示开始和结束日期及时间字段。 |
| **Severity** | 点击 **Debug**（Debug）、**Info**、**Warning** 或 **Error**，以包含或排除相应级别。筛选项上的数字是当前计数。 |
| **Service** | 选择一个或多个服务，查看其事件。 |

## 汇总卡片

日志筛选器下方有四张汇总卡片：

| 卡片 | 说明 |
|------|------|
| **Peak Activity** | 日志量最高的时间及对应计数。 |
| **Errors** | 所选时段内的错误数。 |
| **Warnings** | 所选时段内的警告数。 |
| **Top Source** | 产生日志最多的服务及对应计数。 |

## 真实用户监控（RUM）

有浏览器遥测数据时，RUM 区域会显示前端性能指标。可用数据取决于环境和所选时段。空白图表、数据不可用提示或加载占位均不能视为测量结果。

## 日志图表和下载

在 **Logs Analytics** 中选择以下视图之一：

| 视图 | 说明 |
|------|------|
| **Severity** | 饼图，显示日志级别分布。 |
| **Timeline** | 折线图，显示日志量随时间的变化。 |
| **Service** | 条形图，按服务细分日志。 |

在 **Timeline** 图表右上角打开菜单，选择 **Download SVG**、**Download PNG** 或 **Download CSV**。这些选项针对当前显示的图表；其他图表不一定提供相同的工具栏。

如果没有可用数据，请扩大 **Time Range** 或减少 **Severity** 筛选条件。

## 带有堆栈跟踪的 JS 错误

当此卡片可用时，环境标签会说明错误的环境范围，例如 **dev only**。卡片列出最近的浏览器异常，时间上限为 24 小时。**Copy all JSON** 复制当前卡片已加载的记录，而非完整的事件日志。没有记录时，该按钮处于禁用状态。

有记录时，点击消息可展开堆栈跟踪。行操作可将该条记录复制为 JSON，或复制其堆栈跟踪。仅当记录包含跟踪 ID 时，才会显示跟踪链接。

**相关指南** · [活动日志](README.md)
