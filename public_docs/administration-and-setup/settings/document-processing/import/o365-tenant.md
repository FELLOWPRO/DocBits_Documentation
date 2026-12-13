# 使用您自己的 Entra 应用（租户）连接 Microsoft 365 邮箱

本指南说明如何通过您自行注册并控制的 Microsoft Entra 应用程序（**OAuth Office365 - Tenant**），连接组织自有的 Microsoft 365 邮箱。这与标准的 **OAuth Office365** 选项不同：在后者中，用户通过设备代码登录，不需要您自己的 Entra 应用程序；请参阅 [Import](README.md#add-new-oauth-office365-connection)。管理员需要有权访问目标 Entra 租户和对应的 DocBits 组织。在启用导入之前，请先就邮箱、文档目的地和凭证负责人达成一致。

## 1. 准备 Entra 应用程序 <a href="#register-app-on-azure-a-d" id="register-app-on-azure-a-d"></a>

在 [Microsoft Entra 管理中心](https://entra.microsoft.com/)，于目标租户中打开 **Identity → Applications → App registrations → New registration**。选择一个易于识别的名称，以及经您的身份管理员批准的账户类型。仅在您组织内部使用的应用程序通常使用单租户账户选项。记录其 **Directory (tenant) ID** 和 **Application (client) ID**。门户中的具体步骤请参阅 Microsoft 的[当前注册说明](https://learn.microsoft.com/en-us/graph/auth-register-app-v2)。

DocBits 租户表单需要一个客户端密码。在 **Certificates & secrets** 下，按照批准的有效期策略创建该密码，并在其可见期间记录其 **Value**。请安全保存，并在其到期前指定负责轮换的人员。将此 Value 输入 DocBits 的 **Client App Value** 中。请勿让密码出现在截图、工单和文档中。

对于这种基于密码的设置，请保持公共客户端流程处于禁用状态，除非您的身份管理员另有明确的要求。Microsoft 的[客户端类型指南](https://learn.microsoft.com/en-us/entra/identity-platform/msal-client-applications)说明了为什么公共客户端应用程序无法安全地保存应用程序密码。

## 2. 批准权限和邮箱范围

请 Microsoft 365 管理员为此应用程序批准邮件操作和邮箱范围。Microsoft Graph 的 **Mail.ReadWrite 应用程序权限**允许在没有登录用户的情况下访问和更改邮件，并且需要管理员同意。Mail.ReadWrite 不授予发送邮件的权限；发送功能需要单独的权限审查。

{% hint style="warning" %}
未限定范围的 Mail.ReadWrite 应用程序授权涵盖整个组织的所有邮箱。在启用该来源之前，请将其限制到目标邮箱。
{% endhint %}

请参阅 [Microsoft Graph 权限参考](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite)。

请与 Exchange 管理员一起，使用[应用程序的 RBAC](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac) 审查受限的邮箱访问。Entra 权限授权和 Exchange RBAC 授权会叠加：仅添加限定范围的 RBAC 授权，并不会缩小已有的租户范围 Entra 授权。在启用该来源之前，请让管理员确认对目标邮箱的实际访问权限。

## 3. 配置 DocBits 租户连接

在目标 DocBits 组织中，打开**设置** → **文档处理** → **导入** → **电子邮件导入**，然后选择**新的**。

<figure><img src="../../../../.gitbook/assets/import-email-list-20261207-zh.png" alt="电子邮件导入卡片，带有“新的”、导入日志按钮和连接列表"><figcaption><p><strong>电子邮件导入</strong>卡片：<strong>新的</strong>会打开电子邮件设置向导。此示例中的现有连接已替换为示例值。</p></figcaption></figure>

在 **Protocol** 下选择 **OAuth Office365 - Tenant**，并为预期的目的地选择 **Document Routing**。填写管理员提供的租户字段：

| DocBits 字段 | 输入内容 |
| --- | --- |
| Tenant ID | 目标 Entra 租户的 Directory (tenant) ID。 |
| Client App ID | 已注册应用程序的 Application (client) ID。 |
| Client App Value | 该注册中的客户端密码 Value。 |
| Tenant Type | 租户的云环境，例如 Commercial 或 GCC High。请选择与您的 Microsoft 365 云相符的值；DocBits 中的下拉列表列出了可用的类型。 |

<figure><img src="../../../../.gitbook/assets/dbdc-198-email-tenant-wizard-en-20261030.png" alt="当前英文版向导，包含 OAuth Office365 - Tenant、DocBits 路由、三个空白的凭证字段、Commercial 租户类型、Test connection 和 Save。"><figcaption><p><em>图示语言 · 英语</em> — Tenant 变体有自己的凭证表单。此示例使用 DocBits 路由和 Commercial 租户类型；三个凭证字段均为空白。截取此文档图片时没有使用 Test connection 和 Save。</p></figcaption></figure>

在 **Save** 之前，请使用获得授权的租户凭证执行 **Test connection**。测试会联系所配置的服务；Save 会提交租户配置。连接测试成功并不能证明消息或文档已被导入。如果您只是查看表单，请使用 **Cancel** 或关闭控件。

## 4. 验证已保存的来源

对于经授权的上线，请使用指定的测试邮箱和无害的示例附件。保存来源后，向该邮箱发送一封测试邮件，检查 Email Import 列表和导入日志，并确认文档到达所选的目的地。根据需要与管理员一起审查共享邮箱和邮件移动选项。请在内部运行手册中记录路由、邮箱和密码到期负责人，但不要记录密码本身。
