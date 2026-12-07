# Users

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/users/v1/en.mp4" %}

<figure><img src="../../../../../.gitbook/assets/prior-u046-en.png" alt="User list with names and accounts hidden."><figcaption><p>User list with names and accounts hidden.</p></figcaption></figure>

The Users page is where administrators manage the people who work in your DocBits organization: add a user, give or take away administrator rights, and switch accounts off when someone leaves. Open it under **Settings → Organization & Access → Users**. Who may see which documents is not decided here but by [Groups and Permissions](../groups-and-permissions/README.md).

## User List

The user table displays the following columns:

| Column | Description |
|--------|-------------|
| **Name** | The full name of the user. |
| **E-Mail** | The user's email address, used as their login identifier. |
| **Last Login** | Date and time of the user's most recent login. |
| **Admin** | Checkbox for administrator privileges. Admins can access all settings and manage other users. You can tick or clear it directly in the list. |
| **System Admin** | Checkbox indicating the organization's single System Admin — the account DocBits uses for automatic, behind-the-scenes actions (such as automated imports and exports). A System Admin always has Admin privileges too. Read-only in the list. See [Admin Privileges](admin-privileges.md#admin-vs-system-admin) for the difference between Admin and System Admin. |
| **Active** | Shows whether the user account is currently active (read-only in the list). Inactive users cannot log in. Change it with **Account Active** in the edit dialog. |
| **Actions** | Row menu with **Edit** and **Delete**. Clicking a row opens the user's detail page, which also offers **Resend set-password email**. See [Modifying User Details](modifying-user-details.md). |

Use the **Search** bar at the top to quickly find users by name or ID.

## Login Analytics

Click **Login Analytics** to view login activity data across your organization, including login frequency and patterns. See [Login Analytics](login-analytics.md) for the full breakdown.

## Adding a New User

1. Click the **Add User** button in the top-right corner.
2. Fill in the dialog:
   * **First Name** and **Last Name**: The user's full name.
   * **E-Mail**: Used as the login identifier and for notifications. It cannot be changed later.
   * **Admin** and **System Admin**: Tick **Admin** to give administrator rights. Leave both unticked for a standard user. Ticking **System Admin** also grants Admin rights.
3. Click **Save** to create the user account. The new user receives an e-mail with a link to set the first password on the Set Password page. If the e-mail does not arrive, open the user and use **Resend set-password email**. See [Getting Access and Signing In](../../../../../end-user-and-partner-section/end-user-section/getting-access-and-signing-in.md#first-password-for-admin-created-accounts).

> **Note:** The **System Admin** role is meant to be chosen while creating a user. Each organization can have only one System Admin, and choosing it automatically grants Admin rights too. See [Admin Privileges](admin-privileges.md#admin-vs-system-admin) to learn when to use it.

## Next steps

* Change or remove a user: [Modifying User Details](modifying-user-details.md).
* Decide what the user may see and do: [Groups and Permissions](../groups-and-permissions/README.md).
* Understand the roles: [Admin Privileges](admin-privileges.md).
