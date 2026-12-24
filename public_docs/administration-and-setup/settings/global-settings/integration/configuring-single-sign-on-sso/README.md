# 配置单点登录（SSO）

使用单点登录，您的用户可以使用公司登录信息登录 DocBits，而无需单独的 DocBits 密码。DocBits 充当 SAML 服务提供商（SP）；您的身份提供商（IdP）为用户担保。您需要配置双方：向 IdP 提供 DocBits 的值，并向 DocBits 提供您的 IdP 的元数据。

您需要 DocBits 和身份提供商两端的管理员权限。只有 DocBits 管理员才能看到 SSO 部分。

{% hint style="warning" %}
在测试用户通过 SSO 成功登录之前，请保留现有的管理员登录方式。错误的配置可能导致用户无法登录。
{% endhint %}

{% hint style="success" %}
**推荐：** 让助手引导您完成。它会显示每个值，检查提供商的文件，等待一次测试登录，并帮助您加强登录安全：[使用 Settings Assistant 设置 SSO](set-up-sso-with-the-assistant.md)。
{% endhint %}

## 选择您的身份提供商

| 您的身份提供商 | 指南 |
|---|---|
| Microsoft Entra ID | [Microsoft Entra SSO](sso-configuration/azure-sso.md) |
| Infor Ming.le Portal V1（配合 Infor ERP / SAP 或较旧的 M3 界面） | [Infor Ming.le Portal V1](sso-configuration/v1.md) |
| Infor OS Portal V2（较新的 Infor 门户） | [Infor OS Portal V2](sso-configuration/v2.md) |
| 其他 SAML 2.0 身份提供商 | 请按下面的一般步骤操作，并参阅[身份服务提供商配置](../identity-service-provider-configuration.md) |

如果您不确定自己的 Infor 租户使用的是 Ming.le Portal V1 还是较新的 Infor OS Portal V2，请在开始之前询问您的 Infor 管理员。

## 打开 SSO 设置

以管理员身份登录 DocBits，打开 **设置 → 系统与管理 → 集成和单点登录**。该页面有两个 SSO 部分：**SSO Service Provider Settings**（提供给您的 IdP 的 DocBits 值）和 **Identity Service Provider Settings**（上传 IdP 元数据的位置）。

<figure><img src="../../../../../.gitbook/assets/site-extra-sso-settings-zh.png" alt="SSO 服务提供方设置；已隐藏组织信息，未保存任何配置。"><figcaption><p>SSO 服务提供方设置。请使用您自己组织的值。</p></figcaption></figure>

## 一般步骤

1. **查看 DocBits 服务提供商的值。** DocBits 以只读方式显示 **Entity ID**、**SSO Url** 和 **SLO Url**。配置 IdP 中的 DocBits 应用时，请复制这些值或使用 SP 元数据。不要在 DocBits 的这些字段中填写替代值。**Entity ID** 用于标识服务提供商；**SSO Url** 是接收 SAML 响应的端点（Reply 或 ACS URL）；**SLO Url** 是单点注销端点。请勿混淆 SSO 和 SLO URL。
2. **如果您的 IdP 需要，请下载证书和元数据。** **Download Certificate** 和 **Download Metadata** 描述的是作为服务提供商的 DocBits。它们与您在第 4 步上传到 DocBits 的 IdP 元数据不同。
3. **配置 IdP。** 在 IdP 中，使用第 1 步中的值或下载的 SP 元数据配置 DocBits。如果提供商要求，请使用 DocBits 的 Tenant ID。
4. **将您的 IdP 元数据上传到 DocBits。** 从 IdP 导出已配置应用的 SAML XML 元数据。在 **Identity Service Provider Settings** 中输入 **Tenant ID**，在 **Upload file** 下选择 XML 文件，然后点击 **Configure**。不要用下载的 DocBits SP 元数据代替它。
5. **测试。** 检查测试用户能否通过 IdP 登录 DocBits。只有在您的 IdP 和 DocBits 均支持单点注销，且两端均已配置时，才测试此功能。仅从 DocBits 登出并不保证用户也会从所有其他已连接应用中登出。

## 建议

* 在配置和测试 SSO 期间**保留一个可用的管理员登录方式**，并在切换所有人之前先用一位已分配的用户进行测试。
* SSO 正常工作后，如果用户不应再使用 DocBits 密码，**请将用户限制为仅使用 SSO**。参见[仅限单点登录](../../company-information/sso-only-sign-in.md)。
* **留意身份提供商处证书和元数据的有效期。** 证书更新后，请导出新的元数据并在 Identity Service Provider Settings 下重新导入。
* **将证书和元数据视为机密**，并存放在只有管理员才能访问的位置。
* **记录对 SSO 设置的更改**（谁、何时、哪个元数据文件），以便在必要时恢复到之前的配置。

## 相关页面

* [身份服务提供商配置](../identity-service-provider-configuration.md)
* [常见问题排查](../troubleshooting-common-issues.md)
