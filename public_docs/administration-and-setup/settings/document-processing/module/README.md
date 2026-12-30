# 模块

模块是您可为组织开启或关闭的可选功能。开启模块后，用户即可使用其功能；部分模块还需要进一步设置或额外订阅，详见下文说明。

在**Settings → Module**（侧边栏分组**Document Processing**）下打开它们。这些模块分布在三个页面上：**Order & Finance**、**Dashboards & Analytics** 和 **Document Integration**。只有管理员可以打开这些页面。如果某个模块有自己的指南，表格中会提供链接。

{% hint style="info" %}
**Changes are saved at once.** 这些页面上的每个开关和列表在您更改的那一刻即被保存，并显示一条简短的确认信息。页面上没有整页的 **Save** 按钮，表格中注明的例外情况除外。设置适用于整个组织，而不是单个文档类型。使用 **Search Settings** 查找设置：没有匹配项的卡片会变暗。
{% endhint %}

启动付费功能的开关（**Workflow Builder**、**Document scan**、**DocBits Operator**、**AI Workforce**、**Supplier Portal** 和 **BOD Connection Stream**）会先显示确认或套餐对话框。在您确认之前，开关保持关闭。请在对话框中核对套餐和合同条款。

## Order & Finance

此页面控制与采购订单、记账和客户订单相关的全部内容，共有四张卡片。进入页面时 **Purchase Order** 处于展开状态，其余卡片在您点击之前保持折叠：

| 卡片 | 用途 |
|------|------|
| **Purchase Order**（*PO Matching & Validation*） | 采购订单匹配后的自动导出、采购订单和装运仪表板、采购订单匹配中的装运面板 |
| **Auto accounting** | 发票的自动科目分配 |
| **Vertex Tax Integration** | 仅为提示：Vertex 在**Settings → Third-party integrations** 下配置 |
| **Order Intake** | 通过电子邮件或粘贴文本接收的客户订单。仅当您的组织拥有 AI Workforce（DocNet）时才显示。请参阅 [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md) |

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-zh.png" alt="Settings → Module 页面中的 Order &amp; Finance 页面，Purchase Order 卡片已展开，下方是折叠的 Auto accounting、Vertex Tax Integration 和 Order Intake 卡片。"><figcaption><p>Order &amp; Finance 页面：Purchase Order 卡片展开，其余三张卡片折叠。</p></figcaption></figure>

### Purchase Order

通过此卡片决定采购订单匹配可以自行执行到什么程度，以及用户可以看到哪些采购订单仪表板。所有开关在您开启之前均为关闭状态。

| 设置 | 默认值 | 作用 | 适合由谁更改 |
|------|--------|------|--------------|
| **Auto Export if PO matched 100%** | 关闭 | 在采购订单匹配界面执行 **Auto Match** 之后，让 DocBits 自动导出发票。用户打开匹配界面时（通过验证界面中的 **PO** 按钮或仪表板），DocBits 会将发票与采购订单匹配；如果匹配完整且没有待处理事项，则无需再次点击即可导出。它不会改变导入期间或 DocFlow 工作流中的文档导出方式。发票在导出前无人查看匹配结果，因此仅在您的匹配规则可靠时才开启。请参阅 [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md)。 | 信任采购订单匹配规则的财务管理员 |
| **PO dashboard** | 关闭 | 在左侧菜单中添加 **Purchase Order** 仪表板。不会更改任何数据。 | 管理员 |
| **PO Date Limit** | 空 | 在 **PO dashboard** 开关开启期间显示在该开关旁边。在供应商门户中打开其采购订单的供应商，只会看到此日期之后创建的采购订单。点击日历，选择日期，然后点击 **Save**；点击 **Close** 则不保存并离开。留空表示显示所有采购订单。它不会过滤您自己的仪表板。 | 使用供应商门户的管理员 |
| **PO Shipment Order** | 关闭 | 在采购订单匹配界面显示 **PO Shipment Order** 面板（每个行项目的已发运、已开票和未结数量）。它需要来自 ERP 的收货数据，对导出没有影响。请参阅 [PO Shipment Order](po-shipment-order-setting.md)。 | ERP 提供收货数据的管理员 |
| **Shipment Order Dashboard** | 关闭 | 在左侧菜单中添加 **Shipment Order** 仪表板。它独立于 **PO Shipment Order** 工作。 | 管理员 |

除了 **Auto Export if PO matched 100%**，每个文档类型还有自己的权限 **Auto Match and Export permission**（文档类型 **More settings → Purchase Order**）。如果自动导出的行为与预期不符，请同时检查这两处。

<figure><img src="../../../../.gitbook/assets/modules-po-date-limit-20261207-zh.png" alt="Purchase Order 卡片，PO Date Limit 字段的日历弹窗已打开；弹窗中有 Save 和 Close 按钮。"><figcaption><p>点击<strong>PO Date Limit</strong>旁的日历会打开日期选择器；<strong>Save</strong>存储日期，<strong>Close</strong>则不保存并离开。</p></figcaption></figure>

### Auto accounting

Auto accounting 为发票提出科目和维度分配建议。仅当您 ERP 的主数据可用时才开启。开关旁边的信息图标提示：它仅适用于**invoices**。

| 设置 | 默认值 | 作用 |
|------|--------|------|
| **Auto accounting** | 关闭 | 使发票上可使用 **Auto Accounting** 操作。 |
| **Type** | LN | 您的记账模型，**LN** 或 **M3**。它决定下方显示哪些字段。如果从未保存过类型，则显示 **LN**，因此在开启 Auto accounting 之前请检查类型；类型错误会导致科目分配出错。 |
| **Accounts** | 空 | 保存您科目的主数据列表，例如 *chartofaccounts*。Auto accounting 开启时出现。 |
| **Dimension Range Dropdown** | 空 | 包含维度范围的主数据列表。两种类型都会显示；可通过 x 清除。 |
| **Dimension List Name**（仅 LN） | 空 | 包含维度的主数据列表。 |
| **General Dropdown**（仅 M3） | 空 | 包含常规维度的主数据列表。可清除。 |
| **PO Account List Name**（仅 M3） | 空 | 包含用于基于采购订单过账的科目的主数据列表。 |
| **Clear accounting lines when tax data is edited** | 关闭 | 开启：如果发票已有记账行，而用户更改了税行的 **Net Amount**、**Tax Code** 或 **Tax Country**，DocBits 会请求确认，然后删除这些记账行，以免导出过时的行。**Cancel** 保留原值。关闭：此类编辑不会改动记账行。更改 **Invoice Sub Type** 始终会清除记账行。用户确认后会丢失手工记账的工作成果。 |

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207-zh.png" alt="已展开的 Auto accounting 卡片，Auto accounting 开关已打开，Type M3，列表 Accounts、Dimension Range Dropdown、General Dropdown 和 PO Account List Name，以及开关 Clear accounting lines when tax data is edited。"><figcaption><p>类型为 <strong>M3</strong> 的 Auto accounting 卡片：主数据列表和清除会计行的开关。</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-tooltip-20261207-zh.png" alt="开关 Clear accounting lines when tax data is edited 的信息提示，说明开关打开和关闭时分别会发生什么。"><figcaption><p><strong>Clear accounting lines when tax data is edited</strong>旁的信息图标说明了两种状态。</p></figcaption></figure>

可选择的列表来自您在**Settings → Lookup Master Data** 下导入的主数据。请参阅 [LN](../../../../infor-integration-and-configuration/importing-customer-master-data/ln/auto-accounting.md) 和 [M3](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/auto-accounting.md) 的指南，以及[测试指南](../../../setup/testing/auto-accounting/README.md)。

### Vertex Tax Integration

此页面上的 **Vertex Tax Integration** 卡片不再包含任何字段。它显示提示 *Vertex Tax is now configured under Third-party integrations* 和按钮 **Open Vertex Tax**，后者会带您进入**Settings → Third-party integrations → Vertex Tax**（侧边栏分组**System & Administration**）。连接数据、容差和触发条件请参阅 [Vertex Tax Verification](../../global-settings/document-types/more-settings/vertex-tax-verification.md)。

<figure><img src="../../../../.gitbook/assets/modules-vertex-notice-20261207-zh.png" alt="已展开的 Vertex Tax Integration 卡片，提示 Vertex Tax 现在在 Third-party integrations 下配置，以及按钮 Open Vertex Tax。"><figcaption><p>Vertex Tax Integration 卡片只指向 Third-party integrations。</p></figcaption></figure>

### Order Intake

**Order Intake** 卡片控制将客户订单转为已检查销售订单的代理：激活、代理可以就哪些不一致向客户询问、它可以自行发送或导出什么、必填订单数据、匹配阈值、价格检查以及 ERP 导出。每一项都在 [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md#how-to-activate) 中说明。

<figure><img src="../../../../.gitbook/assets/modules-order-intake-card-20261207-zh.png" alt="已展开的 Order Intake 卡片，包含开关 Activate Order Intake dashboard、Automation 开关、Order requirements、带 Save 和 Cancel 的 Matching thresholds，以及 ERP 导出部分。"><figcaption><p>Order Intake 卡片，从激活开关一直到 ERP 导出。</p></figcaption></figure>

## Dashboards

**Dashboards & Analytics** 页面依次有四张卡片：**Dashboards**、**AI Dashboard**、**Analytics** 和 **Database Access**。进入页面时只有 **Dashboards** 处于展开状态；点击卡片标题可打开其他卡片（下次打开页面时卡片会再次折叠）。使用 **Search Settings** 查找设置；没有匹配项的卡片会变暗。此页面上的每个开关在您点击后立即保存，没有 Save 按钮。下面各节按卡片顺序排列。设置由管理员更改，并适用于整个组织。

**Dashboards** 卡片用于开启用户在应用程序中看到的仪表板和搜索功能。

<figure><img src="../../../../.gitbook/assets/modules-dashboards-card-20261207-zh.png" alt="已展开的 Dashboards 卡片，包含开关 Advance Shipment Dashboard、Invoice Dashboard 及其字段 Invoice Date Limit、Fact Sheet PDF、Invoice Document、Full text search、Analytics dashboard、Change log 和 Touchless Intelligence，下方是四个 Touchless 报告字段。"><figcaption><p>Dashboards 卡片。在 AI Document Warehouse 关闭期间，<strong>Analytics dashboard</strong> 和 <strong>Change log</strong> 为灰色，并带有橙色信息图标。</p></figcaption></figure>

| 设置 | 默认值 | 作用 | 须知 |
|------|--------|------|------|
| **Advance Shipment Dashboard** | 关闭 | 显示 Advance Shipment（ASN）仪表板及其菜单项。 | 当您接收预先发货通知并希望对其进行监控时开启。同一设置也出现在 Shipping & Supplier 设置中，因此在一处更改会同时在两处生效。 |
| **Invoice Dashboard** | 关闭 | 为供应商和用户提供发票仪表板。开启期间会再出现三项：**Invoice Date Limit**、**Fact Sheet PDF** 和 **Invoice Document**。 | 关闭会隐藏仪表板和这三项。仅当使用仪表板的人员应当看到发票数据时才开启。 |
| **Invoice Date Limit** | 空（显示为“-”） | 将仪表板限制为在您所选日期之后创建的发票。 | 点击日历图标，选择日期，然后在弹出窗口中点击 **Save**。**Close** 保持已存储的值不变。日期按您自己的日期格式显示。字段旁的 (i) 图标提示：“If date is set, suppliers will be shown invoices created after this date.”日期过晚会对供应商隐藏发票。 |
| **Fact Sheet PDF** | 关闭 | 将每张发票显示为生成的 Fact Sheet PDF，作为发票预览。 | **Fact Sheet PDF** 和 **Invoice Document** 只能开启其中一个。开启其中一个会关闭另一个，并重置已存储的发票预览。 |
| **Invoice Document** | 关闭 | 将原始发票文档显示为发票预览。 | 参见 **Fact Sheet PDF**。如果供应商应当看到文档的原始样子，请选择此项。 |
| **Full text search** | 关闭 | 开启对文档内容的搜索。 | 开启时会弹出订阅对话框；确认后才会创建搜索索引。关闭会立即保存，**deletes the search index**，同时关闭 Fulltext Search 设置中的向量搜索选项。再次开启不会重新开启向量选项，且索引需要重建。请与管理员一起规划关闭操作。请参阅 [Fulltext Search](fulltext-search.md)。 |
| **Analytics dashboard** | 关闭 | 开启分析区域和 Touchless Intelligence 报告。 | 需要 **AI Document Warehouse** 卡片中的 **AI Dashboard**。该项关闭时，此开关为灰色，橙色信息图标显示“Requires AI Document Warehouse subscription”。只有管理员或其角色已被授予 Analytics Dashboard 权限的用户才能打开分析。 |
| **Change log** | 关闭 | 开启 Change Log，即对象更改的历史记录。 | 同样需要 **AI Document Warehouse**，并以同样方式变灰。如果之后关闭了仓库，**Analytics dashboard** 和 **Change log** 会保留其最后的值，但在重新开启仓库之前无法更改。 |
| **Touchless Intelligence** | 关闭 | 在应用程序中显示 Touchless Intelligence 页面。 | 与 **Analytics dashboard** 配合使用：只有当 **Analytics dashboard** 开启且用户有权限时，报告才会打开。与上面两个开关不同，仓库关闭时此开关不会变灰。 |

### Touchless 报告设置

Touchless 报告显示有多少文档在没有处理干预的情况下通过，以及一次干预的成本。它需要两组值：衡量所依据的目标和成本视图。两者都是组织设置。

当 **Touchless Intelligence** 开启时，会显示 **Analytics dashboard** 开关下方的四个字段。开关下方的提示说明，字段留空则使用默认值（70 %、6 min、每小时 40、EUR）。DocBits 会在您离开某个字段时立即保存，并且不会保存无法使用的值：字段下方出现红色信息表示该值未保存。可以使用小数逗号或小数点。

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="The Touchless Intelligence switch of the Dashboards card with the hint “Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)” and the fields Touchless target (pure rate) with a percent sign, Minutes per AP intervention with a min suffix, Cost per AP hour and Currency (ISO code)."><figcaption><p><em>图示语言 · 英语</em> — Touchless 报告字段显示在 Touchless Intelligence 开关下方。</p></figcaption></figure>

| 设置 | 默认值 | 允许的值 | 控制内容 |
|------|--------|----------|----------|
| **Touchless target (pure rate)** | 70 % | 大于 0 且不超过 100 | 应在没有处理干预的情况下通过的文档占比。报告将其用作比率图表中的目标标记。请设置为您的组织就自动化商定的目标。 |
| **Minutes per AP intervention** | 6 min | 大于 0 且不超过 480 | AP 员工更正并放行一份文档所需的时间。用于成本视图；请使用您自己测得的平均值。 |
| **Cost per AP hour** | 40 | 0 至 10,000 | 一小时 AP 工作的成本，以下方货币计。允许值 0。 |
| **Currency (ISO code)** | EUR | 三位字母的 ISO 4217 代码，例如 `EUR`、`CHF` 或 `USD` | 成本视图使用的货币。DocBits 以大写形式存储该代码，并拒绝不是货币代码的值。 |

更改这些值会改变报告的目标标记和成本数字，而不会改变文档的处理。API 会再次检查已存储的值，对无法使用的值则采用默认值。报告及其计算方式请参阅 [Touchless Intelligence 指南](../../../analytics-dashboard/touchless-intelligence/README.md)。

## AI Dashboard

**AI Dashboard** 卡片包含分析仓库。进入页面时它处于折叠状态。

| 设置 | 默认值 | 作用 | 须知 |
|------|--------|------|------|
| **AI Document Warehouse** | 关闭 | 将您的文档数据复制到 Clickhouse 仓库中用于分析。 | 需要 Clickhouse 订阅：开关打开之前会弹出对话框请您确认；在确认之前保持关闭。它会解锁 Dashboards 卡片上的 **Analytics dashboard** 和 **Change log**，以及下面两项设置。关闭它同时会关闭 Reporting Engine 并清除其凭据。 |
| **Reporting Engine**（仅在仓库开启时显示；较早的截图中称为 **Clickhouse Direct Access**） | 关闭 | 创建读取凭据，使 BI 工具可以直接读取仓库。 | 显示 **Username**、**Password**、**Database**、**Host**、**Port** 以及列表 **Available tables for report**；点击值旁边的复制图标可复制该值。密码以明文显示：请勿分享此卡片的截图，并且只将这些数据提供给有权读取您组织分析数据的人员。关闭它会清除凭据。 |
| **Supplier Statistics**（仅在仓库开启时显示） | 关闭 | 开启供应商统计。 | DocBits 同时会开启统计所使用的采购订单分组。请参阅[供应商统计](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md)用户指南。 |

## Database Access

**Database Access** 卡片在进入页面时处于折叠状态。

<figure><img src="../../../../.gitbook/assets/modules-database-access-20261207-zh.png" alt="已展开的 Database Access 卡片，DB Access 开关已打开，以及只读凭据 Username、Password、Database、Host 和 Port（带复制图标），后面是列表 Available tables for report。显示的值是占位符。"><figcaption><p>Database Access 卡片，<strong>DB Access</strong> 开关已开启。此截图中的凭据值为占位符。</p></figcaption></figure>

| 设置 | 默认值 | 作用 | 须知 |
|------|--------|------|------|
| **DB Access** | 关闭 | 为您的组织提供一个供 SQL 和 BI 工具使用的只读数据库用户。 | 开启时会弹出订阅对话框。确认后，会出现 **Username**、**Password**、**Database**、**Host**、**Port** 以及列表 **Available tables for report**，每项都带有复制图标。关闭会移除凭据。请参阅[直接数据库访问](how-to-create-database-access-for-a-specific-organization-user/README.md)。 |

**Reporting Engine**（AI Dashboard 卡片）与 **DB Access** 是两种不同的访问：前者读取分析仓库，后者读取应用程序的数据库。无论哪一种，都请将其凭据视为敏感信息。

## Shipping & Supplier

此卡片位于 **Document Integration** 页面。默认折叠；展开后即可看到开关。

| 设置 | 说明 |
|------|------|
| **Supplier Portal** | 开启用于供应商协作的供应商门户。**Effect:**该开关只是让门户对您的组织可用，不会邀请或注册任何供应商。**Dependencies:**开启时会弹出订阅对话框，只有在您确认后才会保存该设置；关闭则直接保存。**Default:**关闭。门户的设置和邀请请参阅[供应商门户指南](../../../setup/supplier-portal/README.md)。 |

## Document Type

此卡片位于 **Document Integration** 页面，默认展开。设置按表格顺序显示。除非某一行另有说明，开关在管理员开启之前均为**off**，并且立即保存。

<figure><img src="../../../../.gitbook/assets/modules-document-type-top-20261207-zh.png" alt="Document Integration 页面中 Document Type 卡片的上半部分，包含开关 Workflow Builder、Annotation Mode、Show report、Inbound Emails、Models &amp; Labels、Document script、Document scan、Bar-Code/QR Code extraction 及其字段 Select，以及 Custom Master Data。"><figcaption><p>Document Type 卡片的前几行，从 <strong>Workflow Builder</strong> 到 <strong>Custom Master Data</strong>。</p></figcaption></figure>

| 设置 | 作用及何时更改 | 依赖、影响和风险 |
|------|----------------|------------------|
| **Workflow Builder** | DocFlow 的总开关。DocFlow 是用于路由、审批步骤、条件和后续操作的工作流引擎。当文档必须遵循既定步骤时开启。对话框会询问套餐（DocFlow Standard，可选 DocFlow Advanced）。 | 开启会启动订阅；只有在您确认后才会激活该设置。**Switching off cancels the subscription and stops all workflows of the organisation.** 请先与工作流负责人和合同方面达成一致。请参阅 [Workflow Builder](workflow-builder.md)。 |
| **Annotation Mode** | 用户可以在验证和审批中为文档添加批注。文档导出到 Infor IDM 时会包含这些批注。如果审阅人需要直接在文档上评论，请开启。 | 无依赖。风险低。请参阅 [Annotation Mode](annotation-mode.md)。 |
| **Show report** | 在主菜单中添加 **Report**，以便用户打开报告页面。关闭它可从菜单中移除该入口。 | 无依赖。风险低。请参阅 [Show Report](show-report.md)。 |
| **Inbound Emails** | 在**Inbound Emails** 下显示 **Settings → Document Processing → Import** 部分，其中包含导入地址、允许的发件人列表和失败回复。在您向导入地址转发文档之前开启。 | 该开关本身只显示该部分；导入地址和允许的发件人在那里配置。风险中等：它会开放一个邮箱，文档通过它进入您的组织，因此请保持允许发件人列表为最新。请参阅 [Inbound Emails](inbound-emails.md)。 |
| **Models & Labels** | 在**AI Models** 上显示 **Settings → Document Processing → Classify & Extract** 选项卡，用于管理自定义模型。仅当您的组织训练或维护自己的模型时才开启。 | 无依赖。关闭会隐藏该选项卡。请参阅 [Models & Labels](models-and-labels.md)。 |
| **Document script** | 允许自定义文档脚本。开启后，文档类型列表中每个文档类型都会提供 **Scripts** 链接，验证和审批界面会显示带有脚本错误数量的脚本日志按钮。仅当您的组织使用文档脚本时才开启。 | 仅适用于了解脚本影响的管理员。关闭会移除这些入口。 |
| **Document scan** | 在仪表板上添加 **Scan Document** 按钮，以便用户使用本地扫描仪创建文档。 | 开启时会弹出订阅对话框；确认后保存设置。扫描仪软件必须安装在用户的电脑上。请参阅 [Doc Scan](doc-scan.md)。 |
| **Bar-Code/QR Code extraction** | 在处理文档时读取条形码和二维码。开启后会出现字段 **Select**；选择 DocBits 应读取的代码类型（QR-CODE、EAN-2、EAN-5、EAN-8、EAN-13、UPC-A、UPC-E、ISBN-10、ISBN-13、COMPOSITE、I25、DATABAR、DATABAR-EXP、CODABAR、CODE-39、CODE-93、CODE-128、PDF-417 和 SQ-CODE）。 | 只选择您的文档中确实包含的代码类型。提取出的值是 [Barcode Assignment](barcode-assignment.md) 的基础。请参阅 [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md)。 |
| **Custom Master Data** | 让您将自己的 API 连接为主数据来源：它会解锁 Lookup Master Data 下的自定义主数据对话框（**ERP API Data**）。当您的主数据不是由标准连接提供时开启。 | 需要您自己系统的 API 端点。请参阅 [Custom Master Data](../../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)。 |
| **Tasks & Notifications** | 开启任务管理：用户可以相互分配文档并接收通知。开关开启期间，其下方还会出现四行：**Dashboard Tasks Count**、**Allow "All" filter for non-admins**、**Non-admin task deletion** 和 **Non-admin task completion**。 | 关闭它也会关闭 **Dashboard Tasks Count**。删除和完成选项决定非管理员用户可以对任务执行哪些操作；管理员永远不受限制。**Non-admin task completion** 还会影响审批流程：在设有限制时，处于审批中的文档被退回验证时，未完成的任务会被自动拒绝。所有选项及其默认值请参阅 [Tasks & Notifications](tasks-and-notifications.md)。 |
| **DocBits Operator** | 开启 DocBits Operator，即根据指令执行任务的浏览器自动化。之后它会出现在主导航中。 | 开启时会弹出订阅对话框；确认后保存设置。请参阅 [DocBits Operator](../../../../advanced-functions-and-tools/docbits-operator/README.md)。 |
| **AI Workforce** | 开启 AI Workforce 应用（早期名称为 DocNet）：一个处理您的规则未涵盖情形的 AI 团队。 | 开启时会弹出订阅对话框；确认后保存设置。关闭期间，无法打开 AI Workforce 页面。请参阅 [AI Workforce](../../../../advanced-functions-and-tools/ai_workforce.md)。 |
| **Company Brain** | 开启 Company Brain：与您自己的文档聊天，并使用知识库、代理和自动化。开启后，Company Brain 会出现在左侧菜单中，开关下方会出现 **Functions** 区块。 | 直接保存，无需对话框。只有管理员能看到 **Functions** 区块。Company Brain 使用 AI 处理您的文档，因此开启前请让您的数据保护负责人参与。请参阅 [Company Brain](../../../../advanced-functions-and-tools/knowledge-assistant/README.md) 以及下面的功能列表。 |
| **IDM ACL Updater** | 映射导出到 Infor IDM 的文档的 ACL 状态。开启后，您可以上传 **ION-Mapping File**，并维护包含 Infor-Doctype、Old-ACL、New-ACL 和“行动”列的表格。**Add** 会打开对话框 **Add IDM ACL Mapping**（IDM Document Type、Current IDM ACL status、New IDM ACL status）。 | 仅适用于 Infor IDM 导出。风险高：映射错误会使导出的文档获得错误的访问权限，因此请让 Infor 管理员检查。请参阅 [IDM ACL Updater](idm-acl-updater.md)。 |
| **Barcode Assignment** | 在验证工具栏中添加条码按钮，使验证人员可以将条码值分配给字段。 | 与 **Bar-Code/QR Code extraction** 配合使用效果最佳。风险低。请参阅 [Barcode Assignment](barcode-assignment.md)。 |
| **Set Negative Sign For Credit Notes** | 对于发票类型为**credit note**的发票，金额会变为负数；如果类型改回**invoice**，金额则再次为正数。仅当您的下游系统自行处理符号时才关闭。 | 取决于正确的发票类型。风险中等：它会改变过账的金额。如果该设置从未保存过，则处理时将其视为开启，尽管开关可能显示为关闭。请参阅 [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md)。 |
| **Skip Hybrid PDF XML Extraction** | 通过 OCR 处理 ZUGFeRD/Factur-X PDF，并忽略内嵌的 XML 发票。带有 XML 的原始 PDF 仍会保存。适用于没有电子发票强制要求的组织，例如美国的组织。 | 在欧盟和德国请保持**off**，因为在那里结构化电子发票才是具有法律效力的发票。请参阅 [Skip Hybrid PDF XML Extraction](skip-hybrid-pdf-xml-extraction.md)。 |

<figure><img src="../../../../.gitbook/assets/modules-document-type-tasks-ai-20261207-zh.png" alt="Document Type 卡片，Tasks &amp; Notifications 已打开，包含四个子行 Dashboard Tasks Count、Allow All filter for non-admins、Non-admin task deletion 和 Non-admin task completion，后面是 DocBits Operator、AI Workforce 和 Company Brain。"><figcaption><p><strong>Tasks &amp; Notifications</strong>及其四个子行，然后是 <strong>DocBits Operator</strong>、<strong>AI Workforce</strong> 和 <strong>Company Brain</strong>。</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-document-type-idm-barcode-20261207-zh.png" alt="Document Type 卡片的下半部分，包含 IDM ACL Updater（字段 ION-Mapping File 和表格 Infor-Doctype、Old-ACL、New-ACL、Actions）、Barcode Assignment、Set Negative Sign For Credit Notes 和 Skip Hybrid PDF XML Extraction。"><figcaption><p><strong>IDM ACL Updater</strong>、<strong>Barcode Assignment</strong>、<strong>Set Negative Sign For Credit Notes</strong>和<strong>Skip Hybrid PDF XML Extraction</strong>。</p></figcaption></figure>

### Company Brain 功能

在 **Company Brain** 下方，**Functions** 区块（Company Brain 开启时对管理员可见）让您选择组织使用 Company Brain 的哪些功能。更改在您重新打开 Company Brain 后生效；列表下方的信息会提醒您这一点。显示 **Not available in this version.** 的行无法开启。显示 **Switch on "..." first.** 的行需要先开启另一项功能（**Skills** 需要 **Code sandbox**）。如果无法加载列表，该区块会显示错误和 **Try again** 按钮。

| 功能 | 作用 |
|------|------|
| **Web search** | 当问题需要最新信息时，回答可以使用网络搜索。 |
| **Import from web addresses** | 通过网址将网页添加到知识库。 |
| **Data sources** | 连接外部来源并保持知识库同步。 |
| **Code sandbox** | 代理可以在隔离环境中运行代码。 |
| **Skills** | 代理可以使用可复用的技能。需要代码沙盒。 |
| **Local browser** | 代理可以在浏览器中打开并读取页面。 |
| **Memory** | 助手会记住之前聊天中的事实。开启前请检查您的数据保护规定。 |
| **Speech input** | 通过语音提问。 |
| **Own models** | 使用您的组织自行连接的语言模型。开启前请检查数据流向。 |
| **Channels** | 通过已连接的聊天渠道使用助手。 |
| **MCP services** | 为代理连接外部工具服务。开启前请检查您的安全规定。 |
| **Images and multimodal** | 理解文档和聊天中的图像。 |

## BOD Connection Stream

此卡片位于 **Document Integration** 页面，默认折叠。开关旁的信息图标显示 **Cloud only feature**：该流是 Infor 云客户的数据流目标。

| 设置 | 说明 |
|------|------|
| **BOD Connection Stream** | 启用 BOD（Business Object Document）集成。**Effect:**开启时会弹出确认对话框；确认后，连接会作为订阅创建，DocBits 会生成 **Stream Name**。关闭会取消该流订阅。**Default:**关闭。 |
| **Stream Name** | 开关开启期间出现。该字段为只读；使用复制图标复制名称，并在 Infor OS 的 **ION → Data Flows** 下输入。请参阅 [Stream for Cloud Customers](../../../../infor-integration-and-configuration/exporting-to-infor/stream-for-cloud-customers.md)。 |

<figure><img src="../../../../.gitbook/assets/modules-shipping-bod-20261207-zh.png" alt="Document Integration 页面，Shipping &amp; Supplier 卡片显示开关 Supplier Portal，BOD Connection Stream 卡片显示开关、只读字段 Stream Name 和复制图标。流名称是占位符。"><figcaption><p><strong>Shipping &amp; Supplier</strong>与 <strong>BOD Connection Stream</strong>卡片（流名称为占位符）。</p></figcaption></figure>

## Analytics

**Analytics** 卡片只有一个开关 **Use PostgreSQL for Quality Analytics**。它决定质量分析从何处读取数据。更改会立即保存，不会出现确认信息。此卡片上的文本在所有界面语言中均显示为英文。

<figure><img src="../../../../.gitbook/assets/modules-analytics-card-20261207-zh.png" alt="已展开的 Analytics 卡片，包含开关 Use PostgreSQL for Quality Analytics 以及 Prometheus 和 PostgreSQL 的 Feature Comparison 表格。"><figcaption><p>Analytics 卡片：开关和功能对比。</p></figcaption></figure>

| | Prometheus（开关关闭） | PostgreSQL（开关开启） |
|---|---|---|
| 数据持久性 | 每次部署时重置 | 保留 90 天 |
| 趋势分析 | 否 | 是 |
| 最差字段列表 | 否 | 是 |
| 数据新鲜度指示 | 否 | 是 |
| 实时更新 | 即时 | 每 15 分钟刷新 |

默认值为关闭。如果您需要趋势和表现最差字段的列表，请开启。如果您只需要实时视图，请保持关闭。

## 视频教程：设置概览与模块

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/zh.mp4" %}
DocBits 中的设置概览与模块
{% endembed %}

视频演示了设置概览的五个分组、搜索和快速链接，以及三个模块页面分别控制的内容。
