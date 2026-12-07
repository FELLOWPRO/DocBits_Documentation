# Admin 与 System Admin 角色

DocBits 有两种管理员角色，在[用户](README.md)页面（**设置 → 组织与访问权限 → 用户**）中按用户设置：**Admin** 和 **System Admin**。本页说明两者的区别，以便您将正确的角色授予正确的账户。

## Admin 与 System Admin <a id="admin-vs-system-admin"></a>

它们听起来相似，但承担的工作不同。

### Admin — 管理组织的人员

**Admin** 是团队中获准管理 DocBits 的真实人员。Admin 可以：

* 打开 **Settings**（设置）的所有区域，并更改组织的工作方式。
* 添加用户、编辑用户、启用或停用用户，并决定由谁担任 Admin。
* 设置用户组、权限、集成和工作流。

您可以根据需要设置**任意数量的 Admin**，并且可以随时为任何用户授予或撤销 Admin 角色。团队中的大多数管理员都属于这一类型。

### System Admin — DocBits 用于自动运行的帐户

**System Admin** 是**每个组织唯一的一个特殊帐户**，DocBits 使用它来执行**无需任何人点击按钮即可自动完成的操作**，例如从电子邮件导入文档、将文档导出到另一个系统，或由已连接的服务在后台传递文档。

可以把它看作组织的“机器人”帐户。当系统自行执行操作时，会**以 System Admin 的身份**执行，因此很容易识别这些自动操作，也不会与真实团队成员的工作混淆。

System Admin 有三个特别之处：

* **它同时始终是 Admin。** 选择 System Admin 会自动为该帐户授予完整的 Admin 权限。
* **每个组织只能有一个。** System Admin 创建后，您不能再将其他用户标记为 System Admin。
* **可以在添加用户时或之后设置。** 在 **Add User** 或 **Edit User** 对话框中勾选 **System Admin**。如果组织已有 System Admin，DocBits 会拒绝设置第二个；请先在当前的 System Admin 上取消勾选。您不能更改自己账户的 System Admin 状态。

> **建议：** 为此用途创建一个专用帐户，例如 `system@your-company.com`，并将其标记为 System Admin。这样，DocBits 自动执行的所有操作都会在日志和文档历史记录中清楚地显示为 **System Admin**，与真实用户的操作区分开来。

### 一览

| | Admin | System Admin |
|---|---|---|
| 拥有管理组织的完整访问权限 | 是 | 是 |
| 可设置的数量 | 根据需要设置 | 仅一个 |
| 创建用户后能否更改 | 可以，随时更改 | 可以，在 Edit User 对话框中（不能对自己的账户操作） |
| 用于自动在后台执行的操作 | 否 | 是 |
| 始终拥有 Admin 权限 | — | 是 |

## 建议

* **保持 Admin 数量较少。** 只向真正管理组织的人员授予 Admin 权限。Admin 可以打开所有设置，因此每增加一名 Admin 就增加一分风险。请不时检查“用户”页面上的**管理员**列。
* **使用第二重验证保护 Admin 账户。** 使用[双因素身份验证](../../company-information/two-factor-authentication.md)，这样仅凭被盗的密码是不够的。
* **使用一个专用的 System Admin 账户**（例如 `system@your-company.com`），并且不要将其用于日常工作。
* **审查 Admin 的操作。** [访问审计](../../../log-settings/access-audit.md)会记录您组织中的创建、更新和删除操作；[Activity & Audit](login-analytics.md) 的 **Sign-ins** 选项卡会显示人员何时登录以及哪些尝试失败。
