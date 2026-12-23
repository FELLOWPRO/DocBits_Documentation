---
description: >-
  让 Settings Assistant 引导您完成 SSO 设置：相关值、文件、
  一次真实的测试登录，以及之后按需启用更严格的登录方式。
---

# 使用 Settings Assistant 设置 SSO

Settings Assistant 会引导您一步一步完成单点登录（SSO）设置。它显示您在身份提供商处需要的 DocBits 值，检查您从提供商处取回的文件，等待一次真实的测试登录，然后提供加强登录安全的选项。您在提供商处执行的每一步都需要您确认。在您点击之前，DocBits 不会做任何更改。

想手动完成？请参阅[配置单点登录（SSO）](README.md)。

## 开始之前

* 您是所在组织在 DocBits 中的管理员。
* 您或您的同事拥有身份提供商的管理员权限：Infor OS Portal V2、Infor Ming.le Portal V1、Microsoft Entra ID 或其他 SAML 2.0 提供商。
* 您有一个测试用户，其在 DocBits 和提供商处的**电子邮件地址相同**。

## 开始设置

打开 Settings Assistant 并提问，例如：

* “设置 SSO”
* “如何连接 Infor SSO？”
* “用户应当只能通过 SSO 登录”

然后点击回答下方的 **分步设置 SSO**。

<figure><img src="../../../../../.gitbook/assets/sso-assistant-chat-20261223-zh.png" alt="Settings Assistant 对 SSO 问题的回答，带有分步设置 SSO 按钮"><figcaption><p>助手在回答下方提供引导式设置。</p></figcaption></figure>

您也可以打开 **设置 → 系统与管理 → 集成和单点登录**，然后点击 **使用助手设置 SSO**。最快的方法：在聊天中输入 `/sso`，设置会立即打开。

助手会请您确认在提供商处完成的操作，并用对勾标记每个已完成的步骤。点击已完成的步骤可以再次查看。您可以随时停止：助手会从您上次中断的步骤继续。

{% hint style="info" %}
如果您看到 _此组织尚未开放 SSO 设置_，请使用[手动指南](README.md)。
{% endhint %}

## 示例：连接 Infor OS Portal V2

在此示例中，Anna 是一家演示公司的管理员，Ben 是测试用户。

### 1. 选择提供商

选择 **Infor OS Portal V2** 并点击 **下一步**。后续所有步骤、字段名称和菜单路径都取决于此选择。

<figure><img src="../../../../../.gitbook/assets/sso-assistant-provider-20261223-zh.png" alt="提供商选择：Infor OS Portal V2、Infor Ming.le Portal V1、Microsoft Entra ID 和其他 SAML 提供商"><figcaption><p>请选择您组织的身份提供商。</p></figcaption></figure>

### 2. 从 DocBits 获取值

助手显示您组织的 **实体 ID**、**SSO URL** 和 **SLO URL**，并以文件形式提供证书和元数据。

<figure><img src="../../../../../.gitbook/assets/sso-assistant-values-20261223-zh.png" alt="DocBits 的值：实体 ID、SSO URL 和 SLO URL，以及下载证书和下载元数据链接"><figcaption><p>供您的提供商使用的 DocBits 值和文件。</p></figcaption></figure>

### 3. 在 Infor 中创建 DocBits

助手给出 Infor 中的菜单路径，并列出每个字段及其值。将每个值复制到同名字段中，并将下载的证书用作 **Signing Certificate**。在 Infor 中保存服务提供商后，点击 **是，已创建**。

<figure><img src="../../../../../.gitbook/assets/sso-assistant-register-20261223-zh.png" alt="表格列出 Infor 字段、每个字段的 DocBits 值和复制按钮，帮助文本已展开"><figcaption><p>每个 Infor 字段及其 DocBits 值。<strong>我需要帮助</strong> 会打开说明。</p></figcaption></figure>

{% hint style="info" %}
字段名称和菜单路径按提供商的用法以英文显示。每个字段下方说明了它的含义。
{% endhint %}

### 4. 在 Infor 中导出元数据

在 Infor 中打开已保存的服务提供商，选择 **View → Export SAML Metadata**。保存该文件，然后点击 **是，已导出**。

### 5. 将元数据上传到 DocBits

输入 **租户 ID**，并选择第 4 步中的文件。DocBits 会检查该文件，并显示颁发者、登录地址和证书到期日期。确认无误后，点击 **保存元数据**。

<figure><img src="../../../../../.gitbook/assets/sso-assistant-upload-20261223-zh.png" alt="文件检查结果：颁发者、登录地址和证书到期日期，以及保存元数据按钮"><figcaption><p>DocBits 会在您保存之前检查文件。</p></figcaption></figure>

如果您选错了文件，助手会提示您。最常见的混淆是选成了第 2 步中的 DocBits 文件：

<figure><img src="../../../../../.gitbook/assets/sso-assistant-wrong-file-20261223-zh.png" alt="提示信息：所选文件是第 2 步中的 DocBits 文件，需要的是提供商的元数据"><figcaption><p>选择了 DocBits 文件，而不是 Infor 文件。</p></figcaption></figure>

您可以在 15 分钟内点击 **撤销** 来撤销此次上传。

### 6. SSO 域名

SSO 域名是您用户电子邮件地址中 @ 之后的部分，例如 _company.com_。**域名由 DocBits 添加并确认**，因此此步骤不会耽误您。如果缺少域名，请联系 DocBits 支持团队。

### 7. 分配测试用户

在 Infor 中授予 Ben 访问 DocBits 的权限，然后点击 **是，已分配**。

### 8. 测试登录

复制登录链接，并在**无痕窗口**中打开，以便保持您自己的会话处于登录状态。Ben 使用公司登录信息登录。助手会自行检测到此次登录。

<figure><img src="../../../../../.gitbook/assets/sso-assistant-test-20261223-zh.png" alt="测试步骤：登录链接，以及助手正在等待测试登录的提示"><figcaption><p>助手等待一次真实的登录。</p></figcaption></figure>

如果五分钟内未收到登录，助手会列出常见原因。参见[如果测试不成功](#如果测试不成功)。

### 9. 添加门户磁贴（可选）

仅适用于 Infor OS Portal V2：将 DocBits 添加为磁贴。请使用常规的 DocBits 地址，而不是 SSO URL。如果您不需要磁贴，请点击 **继续（已添加或不需要）**。

### 10. 确认结果

助手显示登录人和登录时间。如果无误，点击 **是，正确**。至此 SSO 设置完成。

<figure><img src="../../../../../.gitbook/assets/sso-assistant-confirm-20261223-zh.png" alt="SSO 工作正常的确认信息，包含测试用户姓名和登录时间"><figcaption><p>已收到测试登录。</p></figcaption></figure>

## 加强登录安全

确认之后，助手提供四个项目。每一项都是可选的。

| 项目 | 作用 |
|---|---|
| **紧急管理员** | 显示哪些管理员仍可使用密码登录。必须至少保留一位，以便在提供商不可用时您仍能访问 DocBits。 |
| **仅限 SSO** | 所选用户不能再使用密码。 |
| **新用户** | 通过 SSO 登录的新用户从一开始就只能使用 SSO。 |
| **双因素认证要求** | 用户必须设置双因素认证登录。 |

**示例。** Anna 希望除紧急管理员外的所有人都仅使用 SSO：

1. 在 **仅限 SSO** 下，她点击 **切换**。紧急管理员已默认勾选：对勾表示该用户**保留**密码。
2. 她点击 **预览**。助手列出将被切换的每一位用户，并说明某位用户无法切换的原因，例如该用户还属于另一个组织。
3. 她点击 **是，执行**。

<figure><img src="../../../../../.gitbook/assets/sso-assistant-secure-20261223-zh.png" alt="安全登录的四个项目，预览显示将两位用户切换为仅限 SSO"><figcaption><p>在任何更改发生之前，预览会列出每一位用户。</p></figcaption></figure>

{% hint style="warning" %}
您切换为仅限 SSO 的用户会立即退出登录。之后他们通过您的身份提供商登录。
{% endhint %}

您可以在 15 分钟内点击 **撤销** 来撤回更改。之后，请按照[仅限单点登录](../../company-information/sso-only-sign-in.md)中的说明逐个更改用户。

最后，助手会显示一份摘要，说明哪些已启用、哪些待完成。

<figure><img src="../../../../../.gitbook/assets/sso-assistant-summary-20261223-zh.png" alt="SSO 摘要：仅限 SSO 的用户数、紧急管理员和新用户设置"><figcaption><p>设置结束时的摘要。</p></figcaption></figure>

## 其他提供商的区别

| 提供商 | 不同之处 |
|---|---|
| Infor Ming.le Portal V1 | 第 3 步中的菜单路径为 **User Management → Security Administration → Service Provider**。没有磁贴步骤。 |
| Microsoft Entra ID | 您需要创建一个使用 SAML 登录的企业应用程序。在第 4 步下载 **Federation Metadata XML**。没有磁贴步骤。 |
| 其他 SAML 提供商 | 字段名称可能不同。请查找“IdP metadata”或“SAML metadata”，以获取第 5 步所需的文件。 |

## 如果测试不成功

| 原因 | 处理方法 |
|---|---|
| SSO URL 和 SLO URL 填反了 | 对照第 3 步检查提供商处的这两个字段。 |
| 上传了错误的文件 | 点击 **上传其他元数据文件**，并选择来自提供商的文件。 |
| 电子邮件地址不一致 | 在 DocBits 和提供商处为该用户使用相同的地址。 |
| 用户未分配 | 在提供商处授予该用户访问 DocBits 的权限。 |

## 相关页面

* [配置单点登录（SSO）](README.md)
* [仅限单点登录](../../company-information/sso-only-sign-in.md)
* [Settings Assistant：聊天可以做什么](../../../settings-assistant/settings-assistant-chat.md)
