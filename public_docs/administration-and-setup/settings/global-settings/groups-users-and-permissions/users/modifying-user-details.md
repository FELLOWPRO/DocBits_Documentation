# 修改用户详细信息

本页用于更改用户的数据或权限、在有人离职时停用账户，或永久移除用户。您需要管理员权限。请打开 **设置 → 组织与访问权限 → 用户**。

<figure><img src="../../../../../.gitbook/assets/prior-u001-zh.png" alt="设置中的用户列表，包含姓名、电子邮件、上次登录、管理员、系统管理员和启用等列。"><figcaption><p>设置 → 组织与访问权限 → 用户。点击某一行即可打开该用户，或使用该行的操作菜单。</p></figcaption></figure>

## 编辑用户

1. 打开 **设置 → 组织与访问权限 → 用户**。
2. 找到该用户（列表较长时，可使用按姓名和电子邮件地址搜索的**搜索**栏），在行菜单中选择 **Edit**，或点击该行并在详情页上使用 **Edit**。
3. 在 **Edit User** 对话框中更改各字段：

   | 字段 | 作用 |
   |---|---|
   | **First Name**、**Last Name** | 用户在 DocBits 中显示的姓名。姓氏为必填。 |
   | **E-Mail** | 只读。电子邮件地址无法更改。 |
   | **Password** 和 **Confirm Password** | 可选。仅当您想为用户设置新密码时才填写。密码至少需要 8 个字符，并包含小写字母、大写字母、数字和特殊字符；对话框会显示已满足哪些规则，并在两次输入不一致时给出警告。在此设置的新密码会终止该用户当前的会话。 |
   | **Account Active** | 关闭后会阻止该用户登录，但不会删除账户。 |
   | **Admin** | 授予管理员权限：可访问所有设置和用户管理。勾选 **System Admin** 会自动设置它。 |
   | **System Admin** | DocBits 用于自动操作的唯一账户。如果组织已有一个，DocBits 会拒绝设置第二个。您不能对自己的账户更改此项。参见[管理员权限](admin-privileges.md#admin-vs-system-admin)。 |

   <figure><img src="../../../../../.gitbook/assets/prior-u002-zh.png" alt="Edit User 对话框，包含姓名、电子邮件、密码、Account Active 和角色字段。"><figcaption><p>Edit User 对话框。</p></figcaption></figure>

4. 点击 **Save**。

角色更改会影响用户在设置中可以执行的操作。如果您授予或收回 **Admin** 权限，请事后检查该用户是否仍能完成其工作。用户可以看到哪些文档，则由[用户组和权限](../groups-and-permissions/README.md)单独控制。

## 用户详情页

点击某一行即可打开详情页。它显示姓名、**Active** 或 **Inactive** 标记、电子邮件地址和上次登录，并提供按钮 **Resend set-password email**、**Edit** 和 **Delete User**。下方的卡片显示账户信息（创建日期、公司、角色、用户是否为 Admin 或 System Admin）、用户所属的用户组和子组织，以及最近活动（上次登录、最后编辑该账户的人、登录历史）。

**Resend set-password email** 在确认后发送新的链接。该链接有效期为 24 小时；之前的链接仍然有效。DocBits 对每个用户每分钟只允许发送一封电子邮件，并且不会向已停用的账户发送。

## 停用用户而不是删除

当有人离开公司或长期不在时，请关闭 **Account Active**。该用户将无法再登录，账户仍保留在列表中（以取消勾选的 **Active** 框显示），因此您之后可以再次启用它。子组织成员关系会保留。请优先选择此方式，而不是删除。

## 删除用户

删除是永久性的，会将用户从您的组织及其所有子组织中移除。您不能删除自己的账户。DocBits 会警告您：*This will permanently remove the user and all assigned permissions. This action cannot be undone.*

1. 删除之前，请检查分配给该用户的任务或文档，并将其交接给同事，确保没有任何内容未完成。
2. 在用户的行菜单中选择 **Delete**（或在详情页上选择 **Delete User**）。
3. 使用 **Delete User** 确认。
