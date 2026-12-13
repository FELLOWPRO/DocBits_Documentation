# 访问控制和权限问题排查

当用户反映出现意外的限制时，例如看不到文档、字段无法编辑或操作被拒绝，请使用本页。先查看速查表，再按清单逐项排查。

## 速查表

| 用户反映 | 首先检查 |
|---|---|
| “我看不到某种类型的任何文档” | 该文档类型已对用户所属的某个用户组 **Enabled**，且 **List** 和 **View** 不是 **No Access**（[步骤 3](#review-the-groups-access-permissions)） |
| “我能看到一些文档，但看不到另一些” | **List**/**View** 的 **Owner** 或 **Assignee** 范围，以及文档是否已分配给该用户（[步骤 5](#check-document-assignments)） |
| “我无法编辑某个字段” | 字段级别为 **Read Only** 或 **No Access**（[步骤 4](#confirm-field-level-permissions)） |
| “我无法审批” | 已设置 **First/Second Approval**，并且同时授予了 **Edit** 和 **View**（[访问控制](access-control.md#approval-also-needs-edit)） |
| “对任何人都没有限制” | Groups & Permissions 开关已关闭，或该用户是管理员（[步骤 1](#verify-that-groups-and-permissions-is-on)） |

## 1. 确认 Groups & Permissions 已开启 <a href="#verify-that-groups-and-permissions-is-on" id="verify-that-groups-and-permissions-is-on"></a>

只有在用户组系统开启期间，才会应用访问控制。

* 打开 **设置 → 组织与访问权限 → 组和权限**。
* 确认顶部的开关 **Activate/de-activate Groups & Permissions** 已开启。
* 如果已关闭，则不会应用用户组权限。另请记住，**组织管理员始终不受访问控制限制**，因此请使用非管理员用户进行测试。

## 2. 检查用户组分配

* 在 **设置 → 组织与访问权限 → 组和权限** 中，在导航里选择该用户组。
* 确认该用户是预期用户组的成员。
* 不属于任何用户组的用户，只限于其上传的或分配给他们的文档。如果用户属于多个用户组，则每项操作以最高权限为准。

## 3. 检查用户组的访问权限 <a href="#review-the-groups-access-permissions" id="review-the-groups-access-permissions"></a>

访问权限按文档类型和操作授予。

* 打开该用户组的 **⋮** 菜单并选择 **Manage Access Control**。
* 检查文档类型（例如 Invoice 或 Purchase Order）：其 **Access** 徽章是否为 **ENABLED**？新的文档类型起初为 **Disabled**，且为 **No Access**。
* 检查操作 **List**、**View**、**Edit**、**Delete**、**Mass Update**、**First Approval** 和 **Second Approval**。
* 检查每个操作的范围：**No Access**、**Everyone**、**Owner**、**Assignee** 或 **Owner & Assignee**。范围为 **Owner** 或 **Assignee** 时，只对用户上传的或分配给他们的文档有效。

## 4. 确认字段级权限 <a href="#confirm-field-level-permissions" id="confirm-field-level-permissions"></a>

* 在该用户组的访问控制中，点击文档类型所在的行并打开 **Field Permissions** 面板。
* 检查字段是 **Read/Write**、**Read Only**、**Approval** 还是 **No Access**。请根据用户的角色进行调整。

## 5. 检查文档分配 <a href="#check-document-assignments" id="check-document-assignments"></a>

如果某个操作设置为 **Owner**、**Assignee** 或 **Owner & Assignee**，用户就只能查看或处理其上传的、或分配给他们或其所属某个用户组的文档。请以管理员身份打开该文档，并在文档详情视图中检查或更改分配。参见[激活权限](activating-permissions.md#limiting-users-to-their-own-or-assigned-documents)。

## 6. 与已知正常的用户进行比较

使用某个已确认拥有访问权限的用户组中的用户登录，比较可用的文档和操作。这样可以判断问题是特定于某个用户、某个用户组，还是整个组织。

## 7. 谨慎更改权限

如果最近更改过权限或用户在用户组之间发生了移动，请检查访问控制设置是否仍与新的用户组设置相符。

{% hint style="warning" %}
请勿在正在使用的用户组上试验宽泛的权限。请创建测试用户组和测试用户来尝试更改，或使用测试组织，因为拥有宽泛权限的用户组会让其成员访问真实文档。
{% endhint %}

**为什么我能查看却不能审批？** · [连接和权限](../../../../../practice/50-cases.md#set-4)
