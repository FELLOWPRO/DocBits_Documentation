# Sub-Organizations

Sub-organizations let you divide one DocBits organization into parts, for example by department, location or business unit, so that users and documents can be kept apart. Use them for multi-entity setups in which each unit should only work with its own documents. Open them under **Settings → Organization & Access → Sub-Organizations**. The page is available to administrators only.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/sub_organizations/v1/en.mp4" %}

<figure><img src="../../../../../.gitbook/assets/sub_organizations.png" alt="Sub-Organizations list with the columns Name, Description and Actions and the New button"><figcaption><p>Settings → Organization & Access → Sub-Organizations.</p></figcaption></figure>

## Sub-organizations or groups?

| Use… | When you want to… |
|---|---|
| **Sub-organizations** | Separate people and documents by company unit. A user works in one sub-organization at a time and sees that unit's documents. |
| **[Groups and Permissions](../groups-and-permissions/README.md)** | Control what users may do (view, edit, approve, delete) and which documents they may access within the organization. |

The two can be combined. Do not create a sub-organization only to restrict what a role may do; use a group for that.

## Key benefits

* **Structured organization**: Group users and documents by department, location, or business unit.
* **Clear assignment**: A user sees the documents of the sub-organization they are assigned to. Sub-organizations do not carry their own rights; what a user may do is set with [Groups and Permissions](../groups-and-permissions/README.md).

## Sub-organization list

| Column | Description |
|--------|-------------|
| **Name** | The name of the sub-organization. |
| **Description** | A brief description of the sub-organization's purpose; shown as "-" if empty. |
| **Actions** | Row menu with **Manage users**, **Edit** and **Delete**. |

<figure><img src="../../../../../.gitbook/assets/sub-organizations-row-menu-20261207.png" alt="Sub-organization list with the row Actions menu open, showing Manage users, Edit and Delete"><figcaption><p>The row's <strong>Actions</strong> menu with <strong>Manage users</strong>, <strong>Edit</strong> and <strong>Delete</strong>. Some names and descriptions are placeholders.</p></figcaption></figure>

Use the **Search Sub-Organization** bar to find sub-organizations by name; the list filters while you type. The columns can be sorted and reordered by dragging; DocBits remembers your sort order.

## Create a sub-organization

1. Click the **+ New** button in the top-right corner.
2. Enter the **Field Name** (the name of the sub-organization, required) and an optional **Description**.
3. Click **Save**.

Rules for the name:

* DocBits stores the name in **capital letters**, whatever you type ("north" becomes NORTH).
* The form accepts letters, digits, underscores and spaces; other characters such as a hyphen are rejected.
* The name must be unique within your organization; otherwise DocBits reports that another sub-organization with this name already exists.
* The name can have up to 80 characters and the description up to 255.

Creating a sub-organization only adds the name and description; it does not copy settings or documents from another unit.

<figure><img src="../../../../../.gitbook/assets/s150-edit_user_in_sub_organization.png" alt="Dialog for creating a sub-organization with the fields Name and Description"><figcaption><p>The dialog for creating a sub-organization.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/sub-organization-create-error-20261207.png" alt="Create New Sub Organization dialog with a hyphen in the name and the validation message Field can only contain characters"><figcaption><p>A name with a character that is not allowed, here a hyphen, is rejected with a message under the field.</p></figcaption></figure>

## Manage users of a sub-organization

Choose **Manage users** in the row's **Actions** menu to see the users of the sub-organization. The dialog has a search field for the user name and an **Add User** button.

<figure><img src="../../../../../.gitbook/assets/manage_users_in_sub_organization-20261207.png" alt="List of the users of a sub-organization"><figcaption><p>The users of a sub-organization.</p></figcaption></figure>

To add a user, select the user in the **Add user** dialog. The option **Remove From Other Sub-Organizations** decides whether the user is taken out of their other sub-organizations at the same time; leave it off if the user should work in several units.

<figure><img src="../../../../../.gitbook/assets/sub-organization-add-user-20261207.png" alt="Add User dialog on top of the user list of a sub-organization, with the field Select User and the checkbox Remove From Other Sub-Organizations"><figcaption><p>Adding a user to a sub-organization. The names in the list behind the dialog are placeholders.</p></figcaption></figure>

To take a user out of the sub-organization, open the row menu of the user in the dialog and choose **Delete**. This only removes the assignment; the user account stays. User accounts themselves (name, rights, active state) are edited on the [Users](../users/README.md) page.

## Edit or delete a sub-organization

* **Edit** in the row's **Actions** menu changes the **Name** and **Description**.
* **Delete** asks for confirmation before it removes the sub-organization. The sub-organization is marked as deleted and disappears from the list, but nothing is moved or deleted with it: user assignments, documents and configuration are not migrated. A user who currently works in the deleted sub-organization is switched back to the main organization. You cannot undo the deletion on this page, so check which users and documents belong to the unit before you delete it.

## Show Cross Organisation Option

This setting is a toggle at the top of the Sub-Organizations page. It applies to the whole organization and is saved immediately. When it is on, **CROSS** can be selected in the organization switcher (which is shown once sub-organizations exist), and the dashboard then shows documents from all sub-organizations in one combined view instead of only one.

### How to use Cross

1. Navigate to the **Dashboard**.
2. In the top-right corner, where sub-organizations can be switched, select **CROSS**.
3. The page reloads, showing documents from all sub-organizations.
4. To return to a single sub-organization view, select one sub-organization in the switcher.

<figure><img src="../../../../../.gitbook/assets/cross_org_switcher.png" alt="Cross sub-organisations switcher"><figcaption><p>Selecting Cross in the top-right organisation switcher</p></figcaption></figure>

This is useful for administrators who need a central overview of all documents across the organization.
