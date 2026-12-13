# 订阅计划

<figure><img src="../../../.gitbook/assets/site-complete-subscriptions-zh.png" alt="中文订阅计划页面和功能订阅表头；组织的计划与用量数据已隐藏，未购买或更改订阅。"><figcaption><p>中文订阅计划页面和功能订阅表头；组织的计划与用量数据已隐藏，未购买或更改订阅。</p></figcaption></figure>

**订阅计划**页面让管理员在一处查看 DocBits 订阅的完整概览：订阅计划本身、为组织启用的应用和功能订阅，以及令牌使用情况。前往 **设置 → 组织与访问权限 → 订阅计划**即可打开。

> **访问权限：** 该页面仅对管理员可用。

页面有四个可折叠的部分。**Feature Subscriptions** 和 **Usage analytics** 在您进入时是展开的；**Subscription Plan** 和 **Subscription Usage** 起初是折叠的。其中两个部分显示消耗情况：**Usage analytics** 将您的消耗与包含的额度进行比较，并在额度用尽之前发出警告；**Subscription Usage** 则详细列出每个期间的消耗。

## 订阅计划

该部分起初是折叠的。它为每个核心订阅显示一张卡片。卡片标题是该订阅的计划名称（例如 **DocBits**），并显示剩余天数以及开始和结束日期。没有订阅时，卡片显示 **No Subscription**。其下方是三张显示组织实时数据的卡片，每张都有一个 **Count** 行：

| 卡片                 | 说明                                           |
| -------------------- | ---------------------------------------------- |
| **用户**             | 您组织中的用户数量。                           |
| **子组织**           | 子组织数量。                                   |
| **供应商**           | 供应商数量（向您开放的供应商组织）。           |

## 功能订阅

<figure><img src="../../../.gitbook/assets/subscriptions_feature_subscriptions.png" alt="功能订阅"><figcaption></figcaption></figure>

该部分默认是展开的。它列出固定的 11 个 DocBits 应用和功能，并显示每个应用是否已为您的组织订阅：AI Workforce、Operator、DocFlow、DocFlow Advanced、AI Search、AI Warehouse、BOD Ingestion、Integration 3rd Party、Supplier Portal、SQL BI Connector 和 DocScan。

| 列                        | 说明                                                                 |
| ------------------------- | -------------------------------------------------------------------- |
| **应用**                  | DocBits 应用或功能。                                                 |
| **订阅**                  | 此应用订阅的计划，或 **Not subscribed**。                            |
| **状态**                  | 参见下方的状态表。                                                   |
| **开始日期 / 结束日期**   | 订阅期限（两列）。                                                   |
| **剩余天数**              | 距离结束日期的剩余天数。                                             |
| **操作**                  | 行菜单（三个点）。菜单项取决于应用的状态，见下文。                   |

| 状态           | 含义                                                                 |
| -------------- | -------------------------------------------------------------------- |
| **Active**     | 订阅正在运行并自动续订。                                             |
| **Cancelling** | 订阅仍然有效，但自动续订已关闭，因此将在结束日期终止。               |
| **Expired**    | 订阅已不再有效。                                                     |
| **None**       | 该应用从未被订阅。                                                   |

### 每个应用的操作

| 操作 | 显示条件 | 作用 |
|---|---|---|
| **Subscribe** | 状态为 **None** 或 **Expired** | 打开 **Choose your plan** 对话框。 |
| **Manage** | 状态为 **Active** | 打开同一对话框，用于更改此应用的计划。 |
| **Resume subscription** | 状态为 **Cancelling** | 立即重新激活订阅，使其继续而不是终止。 |
| **Change contract start** | 该应用有订阅，且仅对 DocBits 全局管理员显示 | 更改按合同年度计算剩余令牌的起始日期。 |

**Choose your plan** 对话框为每个可用的计划显示一张卡片，包含其名称和以天为单位的期限。徽章会标出当前 **Active** 的计划和 **Recommended** 的计划。使用 **Cancel** 可不做更改直接退出。

> **警告：** 在此对话框中点击 **Confirm** 会为您的组织创建或更改真实的订阅。请勿将其用于浏览页面。

<figure><img src="../../../.gitbook/assets/subscriptions-actions-menu-20261207-zh.png" alt="功能订阅中已打开某个应用的行动菜单"><figcaption><p>某个应用的行动菜单。请勿仅为了浏览而在计划对话框中使用确认。</p></figcaption></figure>

处于取消状态的订阅在其结束日期之前仍然有效。取消某个您的流程所依赖的应用之前，请先检查结束日期。

## Usage analytics

该部分默认是展开的。它显示您已订阅的应用在当前计费期间内已使用了多少包含的令牌额度。标题行会给出该期间，例如 `Current billing period: Jan 1, 2026 – Dec 31, 2026`。该期间是您的合同年度：从订阅开始日期的一个周年到下一个周年，因此只有合同在 1 月 1 日开始时，它才是一个日历年。只包含您组织自己的、尚未到期的订阅。

每个有令牌额度的应用占一行：

| 元素                   | 说明                                                                                                              |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **App** 和计划         | 应用以及该额度所属的订阅（例如 AI Workforce、DocNet）。                                                           |
| 进度条                 | 已使用的包含令牌所占的比例。                                                                                      |
| 用量文本               | 已使用的令牌数与包含的数量之比及百分比，例如 `5,040,000 of 12,000,000 tokens used (42%)`。                        |
| 状态                   | **Within limit**；达到包含数量的 80% 起为 **Approaching limit**；达到 100% 起为 **Over limit**。                  |

当某一行超出限额时，它会增加一行 **Over the included amount by N tokens**。如果尚未计算某个订阅的用量，该行显示 **Usage is not available yet for this subscription**；如果加载失败，卡片显示 **Usage data could not be loaded. Please try again later.** 卡片的脚注说明了阈值：达到包含数量的 80% 时警告，达到 100% 时超出限额。

该页面只报告状态。本文档不说明超出限额后处理会发生什么；如果合同规定了后果，请咨询您的 DocBits 联系人。

### 最近六个月的用量

行下方的图表显示单个应用的每月令牌消耗，包括当前月份及其之前的五个月。请在图表上方的 **App** 列表中选择应用。

如果没有任何订阅带有令牌额度，卡片显示 **No active subscription with a token allowance**，图表显示 **No usage recorded in the last six months**。

## Subscription Usage

**Subscription Usage** 部分（副标题：Monitor your token and workflow usage）起初是折叠的。展开后可查看您的组织在某个期间内的消耗。

<figure><img src="../../../.gitbook/assets/subscriptions-usage-20261207-zh.png" alt="已展开的订阅使用情况部分，表格按类型、期间和令牌显示用量"><figcaption><p>已展开的 Subscription Usage 部分。</p></figcaption></figure>

| 列 | 说明 |
| --- | --- |
| **Type** | 用量类别。**Document** 始终会列出。只有当组织启用了相应功能时，才会列出 **Workflow**、**Advanced Workflow** 和 **DocNet**。 |
| **From / To** | 报告用量所属的期间。 |
| **Tokens Used** | 该期间消耗的令牌数。 |
| **Remaining tokens** | 您当前有效订阅的剩余额度。该值与所选期间无关，如果使用的令牌多于包含的数量，则可能为负数。 |

默认情况下，表格涵盖当前日历月。使用 **Select** 打开日历并选择其他范围，然后用 **OK** 确认（或用 **Close** 退出）。选择单个日期时，只报告该日。要排序，请点击 **Type**、**From**、**To** 或 **Remaining tokens** 标签旁边的小上下箭头；点击标签本身不会排序。

<figure><img src="../../../.gitbook/assets/subscriptions-usage-calendar-20261207-zh.png" alt="打开了选择日历的订阅使用情况表格"><figcaption><p>用于选择其他期间的选择日历。</p></figcaption></figure>

**相关指南** · [全局设置](README.md)
