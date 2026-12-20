# Groups and Permissions

Groups and Permissions decide what users may do in DocBits and which documents they may see. You collect users in **groups** (for example ACCOUNTS_PAYABLE or PROCUREMENT) and give each group its own rights per document type and field. A user inherits the rights of every group they belong to; if several groups grant different levels for the same action, the highest one applies. Organization administrators are never restricted by groups.

Typical use: the Accounts Payable team should see and edit invoices but not delete them, and the purchasing team should only see purchase orders. You create one group per team, add the users and set the permissions once, instead of configuring every person separately.

Open it under **Settings → Organization & Access → Groups and Permissions**.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Groups & Permissions Tutorial: Set User Roles, Access Rights & Secure Your Workspace
{% endembed %}

<figure><img src="../../../../../.gitbook/assets/prior-t009-en.png" alt="Groups and Permissions page with the group navigator on the left and the details of the selected group on the right"><figcaption><p>The group navigator (left) and the details of the selected group (right).</p></figcaption></figure>

## Switch the system on or off

The toggle **Activate/de-activate Groups & Permissions** at the top of the page switches the whole group-based system on or off. The toggle saves immediately; there is no **Save** button. While it is off, the group list is not shown, the group settings stay stored but are not applied, and all users get full access. What changes, and the risks of switching it off, are described in [Activating Permissions](activating-permissions.md).

## The group navigator

The page is split into two panes. The left pane is the group navigator:

| Element | Description |
|---------|-------------|
| **Search Group** | Filters the list of groups by name and description as you type. |
| **+ New** | Creates a new group. See [Create or edit a group](#create-or-edit-a-group). |
| **Group entry** | Selects the group and opens its details in the right pane. Until a group is selected, the right pane shows *Select a group to view details*. |

Each group entry has a **⋮** (more actions) menu. The details pane on the right offers the same actions as icon buttons (edit, manage access control, delete) and a close button.


| Action | Description |
|--------|-------------|
| **Edit** | Change the group's name and description. |
| **Manage Access Control** | Opens the group's permission matrix, where document-type and field-level permissions are set. See [Access Control](access-control.md). |
| **Delete** | Removes the group after a confirmation. |

## Create or edit a group

1. Click **+ New** in the group navigator. To change an existing group, open its **⋮** menu and choose **Edit**.
2. Enter a **Group Name** (required, up to 80 characters) and an optional **Description**. The name may contain only letters, digits and underscores; spaces and special characters are not allowed, so use a name such as ACCOUNTS_PAYABLE.
3. Click **Save**. The new group appears in the navigator.
4. Select the group, then add its users in the **Group Members** card: choose **Add User**, select the user and click **Save**. The option **Remove From Other Groups** takes the user out of all other groups at the same time; leave it off (default) if the user should keep their other groups. The member list has its own search. To remove a member, use the delete action in the member's row; it takes effect immediately.
5. Open **⋮ → Manage Access Control** and set what the group may do per document type and field (see [Access Control](access-control.md)).

<figure><img src="../../../../../.gitbook/assets/group-create-dialog-error-20261207.png" alt="Create new group dialog with a group name that contains a space and an exclamation mark and the message Spaces and special characters are not allowed"><figcaption><p>The group name accepts only letters, digits and underscores. Anything else is rejected with a message.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/group-add-user-dialog-20261207.png" alt="Add User dialog for a group with the field Select User and the option Remove From Other Groups"><figcaption><p>Adding a user to a group. The option <strong>Remove From Other Groups</strong> is set to <strong>No</strong> by default.</p></figcaption></figure>

If a user cannot see a document or action they should, see [Troubleshooting](troubleshooting.md).

## Menu Tab Access

Administrators see a **Menu tabs** section in the group details pane. It defines, for this group, which menu tabs the group's members may see:

* Tick a tab to grant it to this group.
* Clear a tab to take it away from this group.
* Each click is saved immediately; a short message confirms it.

Every group is configured on its own, so two groups can see different menu tabs. The list only contains tabs that an administrator may hand to a group, currently the **Analytics dashboard**.

{% hint style="info" %}
**Empty = organisation admins only.** If no tab is ticked for a group, members of that group see none of the gated tabs; only organisation admins keep access to them.
{% endhint %}

<figure><img src="../../../../../.gitbook/assets/settings-roles-menu-tabs-en-20261010.png" alt="Group details with the Menu tabs section"><figcaption><p>Selecting a group opens its details, including the <strong>Menu tabs</strong> section.</p></figcaption></figure>
