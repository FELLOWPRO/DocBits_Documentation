# 模块

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-zh.png" alt="订单与财务模块，画面保留已有配置状态。"><figcaption><p>订单与财务模块，画面保留已有配置状态。</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-zh.png" alt="中文文档集成模块：脚本、扫描、条码及自定义主数据等选项；Select 仍为英文。未改动任何开关。"><figcaption><p>中文文档集成模块：脚本、扫描、条码及自定义主数据等选项；Select 仍为英文。未改动任何开关。</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/module-dashboards-card-en-20261109.png" alt="设置 → 文档处理 → 模块 → 仪表板与分析中的仪表板卡片：Advance Shipment Dashboard、带有 Invoice Date Limit 的 Invoice Dashboard、Fact Sheet PDF、Invoice Document、Full text search、Analytics dashboard、Change log 和 Touchless Intelligence 开关，最后一个开关下方是四个 Touchless 报告字段。"><figcaption><p>带有各开关和 Touchless 报告字段的仪表板卡片。</p></figcaption></figure>

模块是您可为组织开启或关闭的可选功能。开启模块后，用户即可使用其功能；部分模块还需要进一步设置或额外订阅，详见下文说明。

在**设置 → 文档处理 → 模块**（侧边栏分组**文档处理**）下打开它们。这些模块分布在三个页面上：**Order & Finance**、**Dashboards & Analytics** 和 **Document Integration**。如果某个模块有自己的指南，表格中会提供链接。

## 采购订单

采购订单匹配与验证设置。

| 设置 | 说明 |
|---------|-------------|
| **Auto Export if PO matched 100%** | 采购订单匹配度达到 100% 时自动导出文档。请参阅 [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md)。 |
| **PO Dashboard** | 启用采购订单仪表板。包含 **PO Date Limit** 字段，可按日期限制采购订单数据。 |
| **PO Shipment Order** | 启用与采购订单关联的装运订单处理。请参阅 [PO Shipment Order](po-shipment-order-setting.md)。 |
| **Shipment Order Dashboard**（发货订单仪表板） | 启用专用的装运订单仪表板。 |

## 自动记账

| 设置 | 说明 |
|---------|-------------|
| **Auto Accounting** | 启用文档自动记账。选择 ERP 类型（例如 Infor ERP / SAP 或 M3）。 |

## 仪表板

| 设置 | 说明 |
|---------|-------------|
| **Advance Shipment Dashboard**（预先发货通知仪表板） | 用于监控预先装运活动的仪表板。 |
| **Invoice Dashboard** | 用于发票监控和分析的仪表板。开启该开关后，**Invoice Date Limit** 会将仪表板加载的发票限制为该日期及之后的发票。 |
| **Full Text Search** | 启用跨文档全文搜索。请参阅 [Fulltext Search](fulltext-search.md)。 |
| **Analytics Dashboard** | 启用分析概览仪表板及其 Touchless Intelligence 报告。 |
| **Change log** | 启用变更日志。 |
| **Touchless Intelligence** | 启用 Touchless Intelligence 报告。报告的目标值和成本值在该开关下方的字段中设置。 |

### Touchless 报告设置

Touchless 报告显示有多少文档在没有处理干预的情况下通过，以及一次干预的成本。它需要两组值：衡量所依据的目标和成本视图。两者都是组织设置。

当 **Analytics dashboard** 开启时，会显示 **Touchless Intelligence** 开关下方的四个字段。字段留空则使用其占位符中显示的默认值——70 %、6 分钟、每小时 40、EUR。DocBits 会在您离开某个字段时立即保存，并且不会保存无法使用的值。

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="仪表板卡片的 Touchless Intelligence 开关，带有提示“Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)”，以及带百分号的 Touchless target (pure rate)、带 min 后缀的 Minutes per AP intervention、Cost per AP hour 和 Currency (ISO code) 字段。"><figcaption><p>Touchless 报告字段显示在 Touchless Intelligence 开关下方。</p></figcaption></figure>

| 设置 | 默认值 | 控制内容 |
|---------|---------|------------------|
| **Touchless target (pure rate)** | 70 % | 应在没有处理干预的情况下通过的文档占比。报告将其用作比率图表中的目标标记。 |
| **Minutes per AP intervention** | 6 min | AP 员工更正并放行一份文档所需的时间。 |
| **Cost per AP hour** | 40 | 按下方货币计的一小时 AP 工作成本。 |
| **Currency (ISO code)** | EUR | 成本视图使用的货币，为三位字母的 ISO 4217 代码，例如 `EUR`、`CHF` 或 `USD`。DocBits 以大写形式存储该代码，并拒绝不是货币代码的值。 |

报告及其计算方式请参阅 [Touchless Intelligence 指南](../../../analytics-dashboard/touchless-intelligence/README.md)。

## 数据库访问

| 设置 | 说明 |
|---------|-------------|
| **DB Access** | 为组织启用直接数据库访问。请参阅[直接数据库访问](how-to-create-database-access-for-a-specific-organization-user/README.md)。 |

## AI 仪表板

这些开关归在**设置 → 文档处理 → 模块 → Dashboards & Analytics** 页面的 **AI Dashboard** 部分下。**AI Document Warehouse** 需要 Clickhouse 订阅；**Clickhouse Direct Access** 和 **Supplier Statistics** 仅在 **AI Document Warehouse** 开启后才会出现。

| 设置 | 说明 |
|---------|-------------|
| **AI Document Warehouse** | 由 AI 驱动的文档仓库分析功能。 |
| **Clickhouse Direct Access** | 启用 Clickhouse 数据库直接访问。 |
| **Supplier Statistics** | 启用供应商级别的统计和报告。请参阅[供应商统计](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md)用户指南。 |

## 运输与供应商

| 设置 | 说明 |
|---------|-------------|
| **Supplier Portal** | 启用供应商协作门户。 |

## 文档类型

| 设置 | 说明 |
|---------|-------------|
| **Workflow Builder** | 创建和自定义文档处理工作流。 |
| **Annotation Mode** | 允许用户在验证视图中为文档添加注释。请参阅 [Annotation Mode](annotation-mode.md)。 |
| **Show Report** | 启用文档报告生成。 |
| **Inbound Emails** | 启用按文档类型处理入站电子邮件。请参阅 [Inbound Emails](inbound-emails.md)。 |
| **Models & Labels** | 管理用于文档识别的 AI 模型和标签。 |
| **Document Script** | 启用文档处理自定义脚本。 |
| **Document Scan** | 启用文档扫描功能。请参阅 [Doc Scan](doc-scan.md)。 |
| **Bar-Code/QR Code Extraction**（条形码和二维码提取） | 从文档中提取条形码或二维码数据。选择支持的代码类型。请参阅 [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md)。 |
| **Custom Master Data**（自定义主数据） | 启用自定义主数据字段。 |
| **Tasks & Notifications** | 启用任务管理和通知功能。包含 **Dashboard Tasks Count** 开关。请参阅 [Tasks & Notifications](tasks-and-notifications.md)。 |
| **DocBits Operator** | 启用 DocBits Operator 浏览器自动化功能。 |
| **DocNet** | 启用 DocNet 文档网络功能。 |
| **IDM ACL Updater** | 更新 Infor Document Management 访问控制列表。上传 ION-Mapping 文件，并配置 Infor-Doctype 与 ACL 的映射。请参阅 [IDM ACL Updater](idm-acl-updater.md)。 |
| **Barcode Assignment** | 启用为文档分配条形码的功能。请参阅 [Barcode Assignment](barcode-assignment.md)。 |
| **Set Negative Sign For Credit Notes**（为贷项通知单设置负号） | 自动将贷项通知单金额设为负数。请参阅 [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md)。 |

## BOD 连接流

| 设置 | 说明 |
|---------|-------------|
| **BOD Connection Stream** | 启用 BOD（业务对象文档）集成。显示用于连接的 **Stream Name**。 |

## 分析

| 设置 | 说明 |
|---------|-------------|
| **Use PostgreSQL for Quality Analytics**（使用 PostgreSQL 进行质量分析） | 可在 Prometheus（实时数据，部署时会重置）与 PostgreSQL（数据持久保留 90 天，支持趋势分析和最差表现字段分析）之间切换。 |

## Vertex 税务集成

| 设置 | 说明 |
|---------|-------------|
| **Vertex Tax Integration**（Vertex 税务集成） | 启用 Vertex 税额计算。配置 **Base URL**、**Client ID** 和 **Client Secret**。使用 **Test Connection** 验证连接。 |

## 视频教程：设置概览与模块

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/zh.mp4" %}
DocBits 中的设置概览与模块
{% endembed %}

视频演示了设置概览的五个分组、搜索和快速链接，以及三个模块页面分别控制的内容。
