---
description: 通过 SAML 单点登录，使用 Microsoft Entra ID 登录 DocBits。
---

# Microsoft Entra SSO

如果您的组织希望用户通过 Microsoft Entra ID 登录 DocBits，请使用本指南。您需要 DocBits 和 Microsoft Entra 租户两端的管理员。在为所有人更改登录方式之前，请先用一位已分配的用户进行测试。

## 1. 获取 DocBits 服务提供商详细信息

在 DocBits 中，打开 **设置 → 系统与管理 → 集成和单点登录**。在 **SSO Service Provider Settings** 下，选择 **Download Metadata** 以获取服务提供商元数据 XML。其中包含 Entra 配置所需的 Entity ID、断言使用者服务（ACS）URL 和单点注销 URL。如果您的身份提供商要求提供 DocBits 证书，**Download Certificate** 会提供该证书。请使用来自您自己组织和环境的文件；图片中已隐藏组织特定的值。

**Entity ID**、**SSO Url** 和 **SLO Url** 旁边的复制按钮会复制所显示的值。使用之前，请将每个完整地址与下载的 XML 进行比较。如果某个值不同，请使用元数据中的对应值并报告该差异。请保留完整的协议、主机和路径，包括任何路径前缀。

<figure><img src="../../../../../../.gitbook/assets/site-extra-sso-settings-zh.png" alt="SSO 服务提供方设置；已隐藏组织信息，未保存任何配置。"><figcaption><p>DocBits SSO 设置：在上方查看服务提供商的值，或下载其元数据和证书；在下方选择身份提供商 XML 并进行配置。组织特定的值已隐藏。</p></figcaption></figure>

## 2. 创建 Microsoft Entra 应用程序

在 [Microsoft Entra 管理中心](https://entra.microsoft.com/)中，使用 **New application → Create your own application** 和非库选项创建一个 **Enterprise application**。打开 **Single sign-on → SAML**。在 **Basic SAML Configuration** 中，将 DocBits 元数据中的 Entity ID（`EntityDescriptor` → `entityID`）用作 Microsoft 的 **Identifier (Entity ID)**。将 ACS 地址（`AssertionConsumerService` → `Location`）用作 **Reply URL (ACS URL)**。如果您的配置需要，请按 `SingleLogoutService` → `Location` 设置注销 URL。请与您的身份管理员确认任何额外的登录 URL 和声明要求。

在 **Users and groups** 下分配一个测试用户或组。Microsoft 的[当前 SAML 设置和用户分配指南](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso)展示了 Entra 门户的步骤并解释了这些字段。Entra 门户的屏幕截图由 Microsoft 维护。

## 3. 将 Microsoft 元数据导入 DocBits

在 Entra 应用程序的 SAML 设置中，下载 **Federation Metadata XML**。Microsoft 在其[联合元数据指南](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso-rpsts#download-metadata-and-certificates-from-microsoft-entra)中记录了该文件。返回 DocBits 中的 **设置 → 系统与管理 → 集成和单点登录 → Identity Service Provider Settings**。输入 Microsoft **Tenant ID**。在 **Upload file** 行中，使用 **Import** 选择 Federation Metadata XML 文件，然后选择 **Configure** 上传并保存。请先选择 XML 文件，再选择 **Configure**；仅有 Tenant ID 是不够的。测试 SSO 期间，请保持一个可用的管理员登录方式。

## 4. 测试登录

请已分配的测试用户开始一个新的浏览器会话，并通过已配置的 Microsoft 账户登录。检查该用户是否进入了预期的 DocBits 组织并拥有预期的访问权限。如果登录失败，请在更改配置之前，先比较两个系统中的 Entity ID、ACS URL、租户、分配、声明和元数据。

**相关指南** · [配置单点登录（SSO）](../README.md) · [将 DocBits 与 Infor SSO 连接](../../../../../../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md)
