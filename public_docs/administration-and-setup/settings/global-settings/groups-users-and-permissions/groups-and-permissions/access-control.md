# 访问控制

## 概述

访问控制针对单个**组**（角色）精确定义其成员可以执行的操作，包括**文档类型级别**（他们可以查看哪些文档类型以及可以执行哪些操作）和**字段级别**（他们可以读取或编辑哪些具体字段）。

权限始终按**组**评估。用户会继承其所属所有组的权限；如果多个组对同一操作设置了不同级别，则以**最高**权限为准。

{% hint style="info" %}
只有启用 **Groups & Permissions**（组与权限）系统后，才会强制执行访问控制（请参阅[激活权限](activating-permissions.md)）。**管理员始终不受访问控制限制**，无论此页面上的设置如何，都可以查看和执行所有操作。如果用户看不到或无法执行本应可以的操作，请参阅[故障排查](troubleshooting.md)。
{% endhint %}

每个组都可以配置以下内容：

* **文档访问权限** — 该组是否可以使用某种文档类型。
* **操作权限** — 该组可以执行哪些操作（列表、查看、编辑、删除、批量更新、审批），以及*可以对哪些文档*执行这些操作。
* **字段级权限** — 文档类型中的每个字段是可编辑、只读还是隐藏。

## 激活

访问控制是 Groups & Permissions 系统的一部分。请使用 **设置 → 组织与访问权限 → 组和权限** 页面顶部的开关 **Activate/de-activate Groups & Permissions** 将其开启。它没有第二个开关。参见[激活权限](activating-permissions.md)。

## 打开组的访问控制

1. 打开 **设置 → 组织与访问权限 → 组和权限**。
2. 在组导航中，打开要配置的组（例如 PROCUREMENT\_DIRECTOR）的 **⋮** 菜单。
3. 选择 **Manage Access Control**。

<!-- Obsolete illustration retired: Retire an obsolete English menu/scope/example illustration. Complete access-scope and field-permission explanations remain; the native matrix is shown separately without claiming hidden policy values. -->

## 访问控制页面

页面以组名称为标题，并带有返回 **Groups and Permissions** 的箭头，以及用于保存矩阵的 **Save** 按钮。

## 如何评估权限

用户尝试对文档执行操作时，DocBits 会按以下顺序检查：

1. **Groups & Permissions 系统是否已启用，且用户是否为非管理员？** 如果系统未启用，或者用户是管理员 → 则拥有完全访问权限。
2. **用户所属的某个组是否已启用该Document Types？** 如果未启用 → 用户无法查看或使用该Document Types。
3. **该操作设置了什么访问范围？**（例如，*Edit = Owner*）。系统会根据用户与*此特定文档*的关系匹配范围 — 用户是所有者、受派人、两者都是，还是两者都不是？
4. **字段级权限是什么？** 即使用户可以打开文档，个别字段仍可能被隐藏或锁定。

## 文档类型权限

矩阵中的每一行代表一种文档类型（发票、贷项通知单、采购订单等）。

**Access** 列显示一个徽章，**ENABLED** 或 **Disabled**，点击即可切换。将其禁用后，该组将完全无法使用此文档类型 — 此类型会从他们的仪表板中消失，并且该行显示为灰色。启用后，七个操作列即可编辑。新建的或尚未配置的文档类型起初为 Disabled，且为 **No Access**。每个列标题都有一个 (i) 提示，用于说明该操作。

<figure><img src="../../../../../.gitbook/assets/access-control-column-tooltip-20261207-zh.png" alt="访问控制矩阵，已显示“编辑”列标题的提示。"><figcaption><p>将鼠标悬停在列标题旁的 (i) 上，即可阅读该操作控制的内容。</p></figcaption></figure>

| 操作 | 控制该组是否可以… |
|--------|----------------------------------|
| **List**（列表） | 在仪表板列表中查看此文档类型。 |
| **View**（查看） | 打开文档并查看其详细信息。 |
| **Edit**（编辑） | 更改文档上的字段值。 |
| **Delete**（删除） | 删除文档。 |
| **Mass Update**（批量更新） | 一次对多个文档应用批量更新。 |
| **First Approval**（首次审批） | 授予第一级审批。 |
| **Second Approval**（二级审批） | 授予第二级审批。 |

最后一行 **Unclassified** 涵盖尚无文档类型的文档。它始终处于启用状态，只提供 **Everyone** 和 **Owner**（默认为 **Owner**），并且没有审批列。

<figure><img src="../../../../../.gitbook/assets/access-control-unclassified-20261207-zh.png" alt="访问控制矩阵底部的“未分类”行，该行已启用，五列中只提供“所有者”范围。"><figcaption><p>矩阵末尾的“未分类”行。</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/site-complete-access-control-matrix-zh.png" alt="中文访问控制矩阵的列结构。AI_TEST_ACL 是测试组标识；权限范围和字段数据已隐藏，不能据此判断某个用户的有效权限。"><figcaption><p>中文访问控制矩阵的列结构。AI_TEST_ACL 是测试组标识；权限范围和字段数据已隐藏，不能据此判断某个用户的有效权限。</p></figcaption></figure>

### 访问范围

每个操作列都是一个下拉菜单。选择的值用于回答以下问题：*“该组可以对哪些文档执行此操作？”*

| 范围 | 允许的用户 | 对文档的影响 |
|-------|----------------|----------------------|
| **No Access**（无访问权限） | 组内无人。 | 该操作对组内所有人均被阻止 — 按钮会被隐藏或禁用。 |
| **Everyone**（所有人） | 组内每位成员。 | 任何组成员都可以对该类型的**任何**文档执行此操作。 |
| **Owner**（所有者） | 仅创建 / 上传该文档的用户。 | 此操作仅适用于该用户自己上传的文档。 |
| **Assignee**（受派人） | 被指派该文档的用户或组。 | 此操作仅适用于当前指派给该用户或其所属组的文档。 |
| **Owner & Assignee**（所有者与受派人） | 所有者**或**受派人。 | 如果用户是上传者*或*受派人，则可以执行此操作。 |

{% hint style="info" %}
**Owner**（所有者）和 **Assignee**（受派人）取决于*用户与每个具体文档之间的关系*，因此同一组的两名成员对同一张发票可能拥有不同权限 — 请参阅下方的虚构示例。
{% endhint %}

<!-- Obsolete illustration retired: Retire an obsolete English menu/scope/example illustration. Complete access-scope and field-permission explanations remain; the native matrix is shown separately without claiming hidden policy values. -->

### 审批还需要编辑权限 <a href="#approval-also-needs-edit" id="approval-also-needs-edit"></a>

审批文档时，后台会触发**两个操作**：DocBits 先**Save**文档，然后将其状态更改为已审批。保存步骤需要**Edit**权限，因此这两种权限是关联的。

如果用户只获得 **First Approval**（首次审批）或 **Second Approval**（二级审批）权限，*却没有* **Edit**（编辑）权限，那么保存步骤可能会触发权限错误，用户也就可能无法审批该文档。

{% hint style="warning" %}
授予 **First Approval**（首次审批）或 **Second Approval**（二级审批）权限时，也要为同一文档类型授予 **Edit**（编辑）和 **View**（查看）权限。仅授予审批权限是不够的。
{% endhint %}

## 字段级权限

点击已启用文档类型的名称，即可在下方打开 **Field Permissions**（字段权限）面板。该面板有自己的 **Save** 和一个 **Close** 按钮；页面顶部的 **Save** 只保存上方的矩阵，因此两者都更改后请分别保存。字段默认为 **Read/Write**。字段按选项卡分类（例如 *Table columns*（表格列）、*Invoice details*（发票详细信息）、*Payment details*（付款详细信息）、*Tax rates & Amounts*（税率和金额））。每个字段都有自己的访问级别：

| 级别 | 对字段的影响 |
|-------|---------------------|
| **Read/Write**（读写） | 字段可见，**并且**可以编辑。 |
| **Read Only**（只读） | 字段可见，但**无法编辑**（显示为灰色）。 |
| **Approval**（审批） | 该字段被标记为需要审批。 |
| **No Access**（无访问权限） | 字段会被**完全隐藏** — 用户始终看不到该字段。 |

{% hint style="info" %}
字段级规则对该组的**所有**成员一视同仁 — 不受所有者 / 受派人关系影响。可使用这些规则为整个组隐藏或锁定敏感字段（例如折扣或总金额）。
{% endhint %}

<!-- Obsolete illustration retired: Retire an obsolete English menu/scope/example illustration. Complete access-scope and field-permission explanations remain; the native matrix is shown separately without claiming hidden policy values. -->

## 虚构示例：访问控制对一张发票的影响

假设你为应付账款文员创建了一个 **AP_CLERK** 组，并按以下方式配置 **Invoice**（发票）文档类型：

**Invoice（发票）的文档类型权限**

| 操作 | 范围 |
|--------|-------|
| Enabled（已启用） | 开 |
| List（列表） | Everyone（所有人） |
| View（查看） | Everyone（所有人） |
| Edit（编辑） | Owner & Assignee（所有者与受派人） |
| Delete（删除） | No Access（无访问权限） |
| Mass Update（批量更新） | No Access（无访问权限） |
| First Approval（首次审批） | Assignee（受派人） |
| Second Approval（二级审批） | No Access（无访问权限） |

**Invoice（发票）的字段权限**

| 字段 | 级别 |
|-------|-------|
| `TOTAL_AMOUNT` | Read Only（只读） |
| `CUSTOMER_DISCOUNT` | No Access（无访问权限） |
| *(所有其他字段)* | Read/Write（读写） |

假设有一张发票 **INV-4711**；以下姓名、编号和权限均为讲解用的虚构示例。该发票由 **Maria 上传**，并且**指派给了 Maria**。Maria 和她的同事 Tom 都属于 **AP_CLERK** 组。

**Maria（INV-4711 的所有者*和*受派人）：**

* 在仪表板列表中看到 INV-4711（*List = Everyone*）。
* 打开该发票（*View = Everyone*）。
* 编辑供应商名称和行项目（*Edit = Owner & Assignee — 她是所有者*）。
* 可以看到 `TOTAL_AMOUNT`，但该字段显示为灰色，她无法更改（*Read Only*）。
* 完全看不到 `CUSTOMER_DISCOUNT` 字段（*No Access*）。
* **Delete**（删除）按钮已隐藏（*Delete = No Access — 组内无人可以删除*）。
* 可以授予**首次审批**（*First Approval = Assignee — 她是受派人*）。

**Tom（同属此组，但他*没有*上传 INV-4711，而且该发票也*没有*指派给他）：**

* 在列表中看到该发票，并且可以打开（*List & View = Everyone*）。
* 无法编辑任何内容 — 文档以**Read Only**方式打开（*Edit = Owner & Assignee — Tom 两者都不是*）。
* 看到的字段可见性与 Maria 完全相同：`TOTAL_AMOUNT` 已锁定，`CUSTOMER_DISCOUNT` 已隐藏（*字段规则适用于整个组*）。
* 无法授予首次审批（*First Approval = Assignee — Tom 不是受派人*）。
* 无法删除（*No Access*）。

**此示例说明**

* **Everyone**（所有人）允许组内所有成员打开文档；**Owner / Assignee**（所有者 / 受派人）则将某项操作限制为与该特定文档有关联的人员。
* **No Access**（无访问权限）会移除某项操作（删除），或为整个组隐藏某个字段（`CUSTOMER_DISCOUNT`）。
* **Read Only**（只读）会保留字段以供查看（`TOTAL_AMOUNT`），但禁止更改。
* **同一组**中的两个人对同一张发票可以拥有**不同权限**，区别完全取决于谁上传了该文档以及文档被指派给谁。

**哪个用户组能查看发票？** · [连接和权限](../../../../../practice/50-cases.md#set-4)
