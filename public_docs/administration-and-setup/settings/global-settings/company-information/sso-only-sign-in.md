# 仅限单点登录

## 概述

您可以将个别用户限制为只能使用**单点登录（SSO）**。受限用户通过贵组织的身份提供商登录，不能再使用 DocBits 密码、通行密钥，也不能通过 Microsoft、Google 或 LinkedIn 登录。

您可以为每个用户单独决定。其他用户保留现有的登录方式，这样当身份提供商不可用时，至少仍有一位管理员可以访问 DocBits。

## 开始之前

* 为贵组织设置 SAML，并先用一位用户进行测试。参见[配置单点登录（SSO）](../integration/configuring-single-sign-on-sso/README.md)。如果没有 SAML 配置，DocBits 会拒绝此限制。
* 希望有引导？助手会带您完成设置，并可一次切换多位用户：[使用 Settings Assistant 设置 SSO](../integration/configuring-single-sign-on-sso/set-up-sso-with-the-assistant.md)。
* 至少保留一位无需 SSO 即可登录的管理员。DocBits 不允许限制最后一位这样的管理员。
* 您不能限制自己的账户，也不能限制同时属于其他组织的用户。贵组织的子组织不算作其他组织。

## 将用户限制为仅使用 SSO

1. 前往 **设置 → 组织与访问 → 用户**。
2. 找到该用户，在行菜单中选择 **编辑**。
3. 勾选 **只能通过 SSO 登录**，然后点击 **保存**。

<figure><img src="../../../../.gitbook/assets/users-sso-only-dialog-20261223-zh.png" alt="编辑用户对话框，已勾选“只能通过 SSO 登录”选项"><figcaption><p>编辑用户对话框，已勾选 <strong>只能通过 SSO 登录</strong>。</p></figcaption></figure>

{% hint style="warning" %}
保存后，该用户当前的会话会终止。用户必须通过您的身份提供商重新登录。
{% endhint %}

用户列表会用 **仅限 SSO** 标记受限用户。

<figure><img src="../../../../.gitbook/assets/users-sso-only-list-20261223-zh.png" alt="用户列表，用户姓名旁显示“仅限 SSO”标签"><figcaption><p>用户列表中的 <strong>仅限 SSO</strong> 标签。</p></figcaption></figure>

要解除限制，请取消勾选该选项并保存。之后用户可以重新使用密码登录。

## 自动限制新用户

当有人首次通过您的身份提供商登录时，DocBits 可以为其创建账户。要从一开始就将这些新账户限制为仅使用 SSO：

1. 前往 **设置 → 组织与访问 → 公司信息**。
2. 打开 **仅限单点登录** 部分。
3. 开启 **通过 SSO 登录的新用户只能使用 SSO。**，然后点击 **保存**。

<figure><img src="../../../../.gitbook/assets/company-sso-policy-20261223-zh.png" alt="“仅限单点登录”部分，包含针对新用户的开关"><figcaption><p>公司信息中的“仅限单点登录”部分。</p></figcaption></figure>

此开关不会更改现有用户。

## 受限用户会看到什么

* 他们在登录页面点击 **使用 SSO 登录**，然后输入工作邮箱地址。DocBits 会将他们转到您的身份提供商。
* 如果他们尝试使用密码登录，DocBits 会提示他们使用 SSO。
* 如果他们请求重置密码，则会改为收到一封包含 SSO 登录链接的电子邮件。

## 相关页面

* [修改用户详细信息](../groups-users-and-permissions/users/modifying-user-details.md)
* [双重身份验证（管理员）](two-factor-authentication.md)
