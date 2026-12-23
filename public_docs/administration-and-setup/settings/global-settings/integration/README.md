# 集成与 SSO

**Integration & SSO** 页面是管理员让其他系统和身份提供商连接到 DocBits 的地方：**API keys** 让脚本、您的 ERP 或合作伙伴应用程序无需用户登录即可访问，**single sign-on (SSO)** 则让您的用户使用公司登录方式登录。请在 **Settings → System & Administration → Integration & SSO** 下打开该页面。

<figure><img src="../../../../.gitbook/assets/prior-t010-en.png" alt="Integration and SSO page with the sections API Key, ID, SSO Service Provider Settings and Identity Service Provider Settings"><figcaption><p>Integration & SSO 页面。</p></figcaption></figure>

| 页面上的部分 | 用途 | 详情 |
|---|---|---|
| **API Key** | 创建、命名、编辑、撤销和删除其他系统用来调用 DocBits API 的密钥 | [管理 API keys](api-key-management.md)、[API 调用与示例](api-calls-and-examples.md) |
| **ID** | 显示您的 **Org ID** 和您当前所在子组织的 **Sub Org ID**。当您联系支持或集成询问您的组织信息时需要它们 | 见下文 |
| **SSO Service Provider Settings** | 您提供给身份提供商的 DocBits 值（Entity ID、SSO Url、SLO Url、证书、元数据）。对管理员可见 | [配置单点登录（SSO）](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | 在此输入 Tenant ID 并上传身份提供商的元数据 XML。对管理员可见 | [配置 Identity Service Provider](identity-service-provider-configuration.md) |

## ID

| 字段 | 描述 |
|-------|-------------|
| **Org ID** | 您组织的唯一标识符。 |
| **Sub Org ID** | 当前所选子组织的 ID。切换子组织时会发生变化。 |

## 规划集成

在配置集成之前，请确定哪些系统需要交换数据，以及您想要自动化哪些工作流。每个系统使用一个 API key，以便关闭其中一个时不影响其他系统。请参阅 [管理 API keys](api-key-management.md) 和 [常见问题排查](troubleshooting-common-issues.md)。
