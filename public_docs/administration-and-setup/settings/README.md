# 设置

[配置与验收](../../practice/implementation.md) · [使用 DocBits 测试发票自动化](../../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md)

[Infor LN](../../practice/erp-ln.md) · [Infor M3](../../practice/erp-m3.md) · [Infor CSD](../../practice/erp-csd.md) · [SAP](../../practice/erp-sap.md)

每天检查待处理的导入和导出。每周按来源和规则汇总错误。每月检查组权限和审批代理设置。每次更改都要记录组织、原值和预期效果。

[您想在 DocBits 中做什么？](../../practice/README.md) · [设置助手](settings-assistant/README.md) · [按任务查找 50 个实践案例](../../practice/50-cases.md)

需要某个设置的帮助？请询问 [Settings Assistant](settings-assistant/README.md)。

## 视频教程：设置总览与模块

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/zh.mp4" %}
DocBits 中的设置总览与模块
{% endembed %}

视频展示了设置总览的五个分组、搜索和快速链接，以及三个模块页面各自控制的内容。演示视频使用英语。

<figure><img src="../../.gitbook/assets/site-extra-settings-overview-zh.png" alt="设置总览，包含五个分组、搜索框和快速链接"><figcaption><p>设置总览及其五个分组和快速链接。</p></figcaption></figure>

**设置**是管理员为其组织配置 DocBits 的地方：谁可以在其中工作、文档如何导入、处理和导出、发送哪些消息，以及 DocBits 如何与其他系统连接。设置面向管理员。更改一经保存，就会立即影响正在处理的文档和其他用户，因此请先在测试组织中试用新的配置。

## 我应该从哪里开始？

| 我想要…… | 打开设置 → | 页面 |
|---|---|---|
| 更改公司名称、地址或法律标识 | 组织与访问 → Company Information | [Company Information](global-settings/company-information/README.md) |
| 添加用户或更改角色 | 组织与访问 → Users | [Users](global-settings/groups-users-and-permissions/users/README.md) |
| 限制谁可以看到哪些文档 | 组织与访问 → Groups and Permissions | [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md) |
| 让应用采用公司的配色 | 组织与访问 → Appearance | [Appearance](appearance.md) |
| 设置新的文档类型（字段、表格、脚本） | 文档处理 → Document Types | [Document Types](global-settings/document-types/README.md) |
| 通过电子邮件、FTP 或上传接收文档 | 文档处理 → Import | [Import](document-processing/import/README.md) |
| 将处理后的文档发送到 ERP | 文档处理 → Export | [Export](document-processing/export/README.md) |
| 获取 API 密钥或设置单点登录 | 系统与管理 → Integration & SSO | [Integration](global-settings/integration/README.md) |
| 连接 Infor ION 或 Vertex Tax | 系统与管理 → 第三方集成 | [第三方集成](third-party-integrations.md) |
| 更改谁接收电子邮件提醒 | 通信与通知 → Email Notification | [Email Notification](global-settings/email-notification/README.md) |

使用设置总览顶部的搜索框可按名称查找任何页面；快速链接可直接跳转到最常用的页面。

## 五个分组

左侧菜单和总览按用途对页面分组。部分页面带有子页面，例如 Document Types 包含 Classification and Extraction 和 OCR Settings。

## 1. 组织与访问

管理公司资料，并控制谁能访问什么。

* **Company Information**：公司名称、地址、税号和其他法律标识。请参阅 [Company Information](global-settings/company-information/README.md)。
* **Users**：添加、编辑或停用用户账户，并分配角色（Admin、System Admin）。请参阅 [Users](global-settings/groups-users-and-permissions/users/README.md)。
* **Sub-Organizations**：为多主体配置创建和管理子组织。请参阅 [Sub-Organizations](global-settings/groups-users-and-permissions/sub-organizations/README.md)。
* **Groups and Permissions**：定义用户组，并为每个组配置细粒度权限。请参阅 [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md)。
* **Subscription Plan**：您的订阅方案、其包含的应用以及您的使用情况。请参阅 [Subscription Plan](global-settings/subscription-plan.md)。
* **Infrastructure**：DocBits 的各个组件以及您的组织所运行的区域。请参阅 [Infrastructure](infrastructure.md)。
* **Appearance**：组织的颜色、圆角、密度和字体；整个应用在浅色和深色模式下都遵循该主题。请参阅 [Appearance](appearance.md)。

## 2. 文档处理

配置文档的导入、处理和导出方式。

* **Documents Expiry**：设置文档自动删除规则（例如 48 小时后删除、1 周后删除）。请参阅 [Documents Expiry](document-processing/documents-expiry.md)。
* **Document Types**：定义并配置 DocBits 处理的文档类型（Invoices、Orders、Delivery Notes 等），包括字段、表格列和脚本。请参阅 [Document Types](global-settings/document-types/README.md)。
  * **Classification and Extraction**：文档拆分、金额格式、表格提取方法、分类规则和 AI 模型。请参阅 [Classification and Extraction](document-processing/classification-and-extraction/README.md)。
  * **OCR Settings**：OCR 质量阈值、E-Text 使用、AI OCR 版本和表格提取行为。请参阅 [OCR Settings](document-processing/ocr-settings.md)。
* **Import**：文档进入 DocBits 的方式——通过电子邮件（IMAP/Office 365）、FTP 或文件上传，包括文件类型和页数限制。请参阅 [Import](document-processing/import/README.md)。
* **Lookup Master Data**：提取的数据如何与 ERP 系统的主数据（例如供应商账户和采购订单）进行校验。请参阅 [Master Data Lookup](document-processing/master-data-lookup.md)。
  * **List of Values**：用于下拉列表和数据校验的预定义值列表。请参阅 [List of Values](document-processing/list-of-values.md)。
  * **Rule Management**：发票与采购订单核对时的冲突解决规则，包括容差设置和审批工作流。请参阅 [Rule Manager](document-processing/rule-manager/README.md)。
* **E-Documents**：电子发票的验证规则、通知路由和税码映射。请参阅 [E-Documents](document-processing/e-documents/README.md)。
* **Export**：处理后的文档如何以及发送到哪里——通过 Webhook、SFTP、SMB 或 Infor 集成（IDM、ION、M3）。Infor ERP / SAP 目标在此配置。请参阅 [Export](document-processing/export/README.md)。
* **Due Date Calculation**：发票到期日和折扣到期日的计算方式。请参阅 [Due Date Calculation](document-processing/due-date-calculation.md)。
* **Module**：启用或停用可选功能，例如 PO Dashboard、Auto Accounting、Supplier Portal、Workflow Builder 和 QR-Code Extraction。请参阅 [Module](document-processing/module/README.md)。
* **Decision Trees**：使用可视化设计器构建基于规则的决策逻辑，支持多种策略（Unique、First、Priority、Collect 等）。请参阅 [Decision Trees](document-processing/decision-trees/README.md)。

## 3. 通信与通知

控制 DocBits 如何与用户通信。

* **Email Notification**：针对文档处理事件和状态变更的电子邮件提醒。请参阅 [Email Notification](global-settings/email-notification/README.md)。
* **Email Templates**：可重复使用的通知邮件模板，按文档类型组织。请参阅 [E-Mail templates](global-settings/e-mail-templates.md)。

## 4. 系统与管理

管理集成、监控系统活动并维护安全。

* **Integration & SSO**：用于外部集成的 API 密钥，以及与身份提供商的单点登录（SSO）。请参阅 [Integration](global-settings/integration/README.md)。
* **[第三方集成](third-party-integrations.md)** – 配置 Infor ION 和 Vertex Tax 连接，选择 DocBits 可以读取的 Infor 数据。
* **Watchdog**：从本地目录自动导入文档。请参阅 [Watchdog](../setup/watchdog/README.md)。
* **Dashboard**：仪表板行为，例如筛选器、导出设置、操作权限和状态显示。请参阅 [Dashboard](global-settings/dashboard/README.md)。
* **Activity & Audit**：整个组织的系统事件以及登录和更改的审计轨迹。请参阅 [Access Audit](log-settings/access-audit.md) 和 [Analytics](log-settings/analytics.md)。
* **System Licenses**：API 许可证信息及其使用情况。请参阅 [System Licenses](api-licenses.md)。
  * **Cache Management**：清除组织缓存的操作。请参阅 [Cache Management](cache-management.md)。
  * **Fulltext Search Settings**：对文档和数据的全文搜索（需要 Fulltext Search 模块）。请参阅 [Fulltext Search Settings](log-settings/fulltext-search-settings.md)。

## 5. 供应商设置

配置 Supplier Portal 及与供应商相关的工作流。请参阅 [Supplier Settings](supplier-setting/README.md)。

* **Supplier General Settings**：邀请字段、工作流状态（Not Invited、Open、Pending Registration、Approved、Rejected）和审批设置。
* **Email Templates**：用于供应商沟通的邮件模板。
* **Supplier Layout**：Supplier Portal 的布局和外观。
* **Export Configuration**：供应商数据如何导出到外部系统。
* **Supplier Group**：对供应商分类的分组。
* **User and Supplier Group Mapping**：将内部用户关联到供应商组，以控制可见性和访问权限。
