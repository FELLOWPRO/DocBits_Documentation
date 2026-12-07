# Sub-Organizations

Sub-organizations let you divide one DocBits organization into parts, for example by department, location or business unit, so that users and documents can be kept apart. Use them for multi-entity setups in which each unit should only work with its own documents. Open them under **Settings → Organization & Access → Sub-Organizations**.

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
* **Granular permissions**: Control which users can access documents in each sub-organization.

## Sub-organization list

| Column | Description |
|--------|-------------|
| **Name** | The name of the sub-organization. |
| **Description** | A brief description of the sub-organization's purpose. |
| **Actions** | Row menu with **Manage Users**, **Edit** and **Delete**. |

Use the **Search** bar to find sub-organizations by name.

## Create a sub-organization

1. Click the **+ New** button in the top-right corner.
2. Enter a **Name** and an optional **Description**.
3. Click **Save**. The new sub-organization appears at the bottom of the list.

<figure><img src="../../../../../.gitbook/assets/s150-edit_user_in_sub_organization.png" alt="Dialog for creating a sub-organization with the fields Name and Description"><figcaption><p>The dialog for creating a sub-organization.</p></figcaption></figure>

## Manage users of a sub-organization

Choose **Manage Users** in the row's **Actions** menu to see the users of the sub-organization.

<figure><img src="../../../../../.gitbook/assets/manage_users_in_sub_organization-20261207.png" alt="List of the users of a sub-organization"><figcaption><p>The users of a sub-organization.</p></figcaption></figure>

To add a user, select the user in the **Add user** dialog. The option **Remove From Other Sub-Organizations** decides whether the user is taken out of their other sub-organizations at the same time; leave it off if the user should work in several units.

<figure><img src="../../../../../.gitbook/assets/add_user_to_sub_organization_modal.png" alt="Dialog for adding a user to a sub-organization with the option to remove the user from other sub-organizations"><figcaption><p>Adding a user to a sub-organization.</p></figcaption></figure>

User accounts themselves (name, rights, active state) are edited on the [Users](../users/README.md) page.

## Edit or delete a sub-organization

* **Edit** in the row's **Actions** menu changes the **Name** and **Description**.
* **Delete** asks for confirmation before it removes the sub-organization. Before you delete one, check which users and documents belong to it and move them as needed, so that nothing is left without an owner.

## Show Cross Organization Option

This setting is a toggle at the top of the Sub-Organizations page. When it is on, **Cross** can be selected in the organization switcher, and the dashboard then shows documents from all sub-organizations in one combined view instead of only one.

### How to use Cross

1. Navigate to the **Dashboard**.
2. In the top-right corner, where sub-organizations can be switched, select **Cross**.
3. The page reloads, showing documents from all sub-organizations.
4. To return to a single sub-organization view, deselect the **Cross** option.

<figure><img src="../../../../../.gitbook/assets/cross_org_switcher.png" alt="Cross sub-organisations switcher"><figcaption><p>Selecting Cross in the top-right organisation switcher</p></figcaption></figure>

This is useful for administrators who need a central overview of all documents across the organization.
