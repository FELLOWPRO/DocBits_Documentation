# 基础设施

**Infrastructure** 页面向管理员提供一个只读视图，显示平台各部分运行在哪里（EU 或 US）、文档如何流经 DocBits，以及处理是否正常。此页面上不进行任何配置；仅有的操作是指向您可更改内容的页面的链接（**Activate**、**Edit**）以及 **Refresh** 或 **Retry** 按钮。

> **Access:** Infrastructure 是仅管理员可见的页面。打开 **Settings → Organization & Access → Infrastructure**。

页面有六个选项卡。**Document flow** 默认打开。每个选项卡都可以通过链接直接打开，因此其他设置页面可以把您带到正确的位置。

| Tab | Answers |
|-----|---------|
| **Document flow** | 文档如何流经 DocBits，哪些可选步骤已为您的组织启用？ |
| **Import channels** | 哪些 FTP 文件夹和电子邮件收件箱向您的组织导入文档？ |
| **Search index** | 搜索索引是否处于启用状态，您有多少文档已建立索引？ |
| **Architecture** | 每个组件运行在哪里，关键组件是否正常？（以前称为 **Topology**。） |
| **Processing** | 文档处理步骤是否在运行，工作是否在积压？ |
| **Scheduled Tasks** | 周期性后台任务是否按计划触发？ |

## Document flow

**Document flow** 选项卡显示文档所经路径的静态图。它没有动画。

<figure><img src="../../.gitbook/assets/infrastructure-document-flow-20261207-zh.png" alt="文档流选项卡：从电子邮件收件箱、FTP 文件夹和网络上传，经 API、OCR、提取、采购订单匹配、自动会计到导出的流程图，下方是数据存储条"><figcaption><p>文档流选项卡。</p></figcaption></figure>

* **入口：** **Email inbox**、**FTP folder** 和 **Web upload**。Email 和 FTP 显示诸如“2 of 3 active”或“not set up”的计数器以及区域标记；点击它们会打开 **Import channels**。Web upload 始终开启。
* **阶段：** API、OCR、Extraction、PO Matching、Auto Accounting 和 Export。
* **数据存储：** 下方的条显示 **Database** 和 **File storage**。

PO Matching 和 Auto Accounting 是可选的。每个都带有 **Active** 或 **Inactive** 标签。未启用的阶段显示为灰色，并提供 **Activate** 链接：PO Matching 的链接指向 **Document Types**，Auto Accounting 的链接指向 **Order & Finance** 模块设置。

## Import channels

**Import channels** 选项卡列出向您的组织导入文档的来源。使用顶部的开关显示 **FTP folder** 或 **Email inbox**。**Edit** 按钮会打开导入设置，您可以在那里进行更改。

<figure><img src="../../.gitbook/assets/infrastructure-import-channels-20261207-zh.png" alt="进口渠道选项卡，包含 FTP 文件夹开关、区域横幅和一个未激活的来源"><figcaption><p>进口渠道选项卡，显示 FTP 文件夹。</p></figcaption></figure>

* **FTP folder：** 区域横幅显示 FTP 目标是否运行在您组织的区域内，并给出目标主机名。其下每个来源显示其类型和服务器 URL、**Active** 或 **Inactive** 标签、导入目录、归档目录、是否包含子文件夹，以及（如已设置）区域覆盖。凭据从不显示。
* **Email inbox：** 每个邮箱显示其地址、协议、文件夹、是否为共享邮箱，以及 **Active** 或 **Inactive** 标签。

如果没有配置任何内容，选项卡会说明这一点。如果加载失败，请使用 **Retry**。

## Search index

**Search index** 选项卡显示您的文档在多大程度上已建立搜索索引。

* 如果全文搜索模块已关闭，横幅会说明它未启用，并提供 **Activate**，指向 **Dashboards & Analytics** 模块设置。
* 否则，选项卡会显示从数据库到搜索索引的路径（带区域标记）以及三个覆盖率条：**slim**、**text** 和 **vector**。每个条将已建立索引的文档与数据库中的文档进行比较，并显示百分比。如果您的组织未启用向量搜索，则 vector 条显示 **off**。
* 当数据库和搜索索引运行在不同区域时会出现提示。如果加载失败，请使用 **Retry**。

## Architecture

**Architecture** 选项卡把平台绘制成由组件卡片组成的泳道：Edge / Web、Core API、Import、Background Services、Modules、Data 和 Authentication。箭头表示卡片之间的连接。没有视图切换，也没有实时或播放控件；该图是您打开选项卡时的快照。

<figure><img src="../../.gitbook/assets/infrastructure-architecture-20261207-zh.png" alt="建筑学选项卡，包含各组件泳道、区域标记和状态点"><figcaption><p>建筑学选项卡。</p></figcaption></figure>

图表上方的横幅汇总区域检查结果：

* **Green**：所有组件都在您组织的区域内运行，横幅会指明该区域（例如 **EU**）。出现提示时不显示。
* **Red**：关键组件在您组织的区域之外运行（“A component is in the WRONG region”）。
* **Amber**：**Cross-region (non-blocking)** 列出位于其他区域的非关键组件。这属于区域差异，不是故障。

每张卡片显示组件名称和区域标记，主机名显示在提示框中。关键组件（Database、Cache/Queue 和 Search Store）还显示一个状态点：组件有响应时为绿色并显示以毫秒为单位的延迟，无响应时为红色。

| Badge | Meaning |
|-------|---------|
| **EU ✓** / **US ✓** | 组件在您组织的区域内运行。 |
| **SHARED** | 诸如 CDN 之类的全局组件，没有单一区域。这属于正常情况。 |
| **EU ⓘ** / **US ⓘ** | 组件在其他区域运行，并作为提示上报。 |
| **EU ⚠** / **US ⚠** | 组件在其他区域运行，并作为错误上报。请向支持团队反映。 |
| **N/A** | 该组件的区域未知。 |

### Optional modules

Full-Text Search、DocFlow、Auto-Accounting 和 DocNet 的卡片带有 **Active** 或 **Inactive** 标签。未启用的模块会提供 **Activate**，指向相应的模块设置：Full-Text Search 对应 **Dashboards & Analytics**，DocFlow 和 DocNet 对应 **Document Integration**，Auto-Accounting 对应 **Order & Finance**。PO Matching 只出现在 **Document flow** 选项卡上。

## Processing

**Processing** 选项卡显示每个文档处理步骤针对您的组织上次运行的时间。**Refresh** 会重新加载数字。

<figure><img src="../../.gitbook/assets/infrastructure-processing-20261207-zh.png" alt="加工选项卡，包含各处理步骤、上次运行时间和状态标记"><figcaption><p>加工选项卡。</p></figcaption></figure>

| Column | Description |
|--------|-------------|
| **Process** | 处理步骤：Document Processing、OCR、TR-OCR、Barcode Split、Barcode Extraction、Extraction 和 PO Match。步骤只有在有数据后才会列出。 |
| **Last run** | 该步骤上次运行距今多久。将鼠标悬停可查看确切时间戳。**Never run yet** 表示尚无文档到达该步骤。 |
| **Status** | 一个或多个标记（见下文）。 |

状态标记是彼此独立的信号，数字统计的是任务：

* 红色 **Errors (N)**：最近 24 小时内有 `N` 个任务在该步骤失败。
* 琥珀色 **In progress (N)**：有 `N` 个任务处于未完成状态（待处理或已开始），不论存在时间。长时间卡住的任务也包括在内，因此持续偏高的数字值得排查。
* 绿色 **OK**：最近 24 小时内没有错误，也没有未完成的任务。

由于错误和未完成的任务分开计数，一个步骤可以同时显示两个标记。

## Scheduled Tasks

**Scheduled Tasks** 选项卡列出维持 DocBits 运行的周期性后台任务，例如缓存刷新、状态告警、文档超时和出站同步。这些任务属于整个 DocBits 实例，而不属于您的组织，因此该实例上每个组织看到的列表都相同。**Refresh** 会重新加载数字。

<figure><img src="../../.gitbook/assets/infrastructure-scheduled-tasks-20261207-zh.png" alt="计划任务选项卡，列出后台任务及其上次运行和状态"><figcaption><p>计划任务选项卡。</p></figcaption></figure>

| Column | Description |
|--------|-------------|
| **Task** | 计划任务的名称，其中分隔符已替换为空格。 |
| **Last run** | 上次运行距今多久。将鼠标悬停可查看确切时间戳。**Never run yet** 表示尚未触发。 |
| **Status** | 计划状态（见下文）。 |

| Status | Meaning |
|--------|---------|
| **On schedule**（绿色） | 任务按预期间隔运行。 |
| **Delayed**（红色） | 下一次运行已逾期。请排查或向支持团队反映。 |
| **Unknown**（灰色） | 无法确定计划状态。 |

**相关指南** · [文档流程](../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) · [Infor 基础设施](../../overview-and-basics/infor-infrastructure.md)
