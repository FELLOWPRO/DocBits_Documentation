# 集成与 SSO

**集成与 SSO**页面供管理员让其他系统和身份提供商连接到 DocBits：**API 密钥**让脚本、您的 ERP 或合作伙伴应用无需用户登录即可访问，**单点登录（SSO）**则让您的用户使用公司登录信息登录。请在 **设置 → System & Administration → Integration & SSO** 下打开。

<figure><img src="../../../../.gitbook/assets/prior-t010-zh.png" alt="集成与 SSO 页面，包含 API Key、ID、SSO Service Provider Settings 和 Identity Service Provider Settings 几个区域。"><figcaption><p>集成与 SSO 页面。</p></figcaption></figure>

| 页面上的区域 | 用途 | 详情 |
|---|---|---|
| **API Key** | 创建、命名、编辑、撤销和删除其他系统用来调用 DocBits API 的密钥 | [API 密钥管理](api-key-management.md)、[API 调用与示例](api-calls-and-examples.md) |
| **ID** | 显示您的 **Org ID** 以及您当前所在子组织的 **Sub Org ID**。联系支持团队或集成需要您的组织信息时会用到它们 | 见下文 |
| **SSO Service Provider Settings** | 您提供给身份提供商的 DocBits 值（Entity ID、SSO Url、SLO Url、证书、元数据）。仅对管理员可见 | [配置单点登录 (SSO)](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | 在此输入 Tenant ID 并上传身份提供商的元数据 XML。仅对管理员可见 | [身份服务提供商配置](identity-service-provider-configuration.md) |

## ID

| 字段 | 描述 |
|-------|-------------|
| **Org ID** | 您组织的唯一标识符。 |
| **Sub Org ID** | 当前所选子组织的 ID。切换子组织时它会随之改变。 |

## 规划集成

在配置集成之前，请确定哪些系统需要交换数据，以及您想要自动化哪些工作流。每个系统使用一个 API 密钥，这样您可以关闭其中一个而不影响其他系统。参见[常见问题排查](troubleshooting-common-issues.md)。
