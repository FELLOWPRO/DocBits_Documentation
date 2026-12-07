# 身份服务提供商配置

**Identity Service Provider Settings** 用于告知 DocBits 由哪个身份提供商（IdP）为您的用户登录。请在 IdP 中注册 DocBits 之后再进行配置，因为此处所需的 IdP 元数据文件只有在注册之后才能获得。该部分适用于每个 SAML 提供商，例如 Microsoft Entra ID 或 Infor OS Portal。

**位置：** 设置 → 系统与管理 → 集成和单点登录 → Identity Service Provider Settings。您需要管理员权限。

<figure><img src="../../../../.gitbook/assets/image (199).png" alt="Identity Service Provider Settings：Tenant ID 字段、带有 Import 按钮的 Upload file 行和 Configure 按钮。"><figcaption><p>Identity Service Provider Settings：Tenant ID、元数据文件和 Configure。</p></figcaption></figure>

## 字段

| 字段 | 输入内容 |
| --- | --- |
| **Tenant ID** | 您的身份提供商的租户标识符，例如 Microsoft 租户 ID 或 Infor 租户 ID。 |
| **Upload file** | 从您的身份提供商导出的 SAML 元数据 XML。使用 **Import** 选择文件。 |
| **Configure** | 将文件连同 Tenant ID 一起上传并保存配置。 |

## 步骤

1. 使用 **SSO Service Provider Settings** 中的值（Entity ID、SSO Url、SLO Url，或下载的服务提供商元数据）在您的身份提供商处注册 DocBits。
2. 导出身份提供商的 SAML 元数据 XML。
3. 在 DocBits 中输入 **Tenant ID**，使用 **Import** 选择 XML 文件，然后选择 **Configure**。仅有 Tenant ID 是不够的；请在选择 **Configure** 之前先选择文件。
4. 使用一位已分配的用户测试登录。

请勿在此处上传 DocBits 服务提供商元数据。它描述的是 DocBits，而不是您的身份提供商。

{% hint style="warning" %}
错误的 Tenant ID 或元数据文件可能导致用户无法通过 SSO 登录。配置和测试期间请保持管理员会话处于打开状态，并在通知所有人之前先用一位用户进行测试。
{% endhint %}

完整步骤请参阅 [Microsoft Entra SSO](configuring-single-sign-on-sso/sso-configuration/azure-sso.md) 和 [Infor OS Portal V2](configuring-single-sign-on-sso/sso-configuration/v2.md)。一般说明见[配置单点登录 (SSO)](configuring-single-sign-on-sso/README.md)和[常见问题排查](troubleshooting-common-issues.md)。
