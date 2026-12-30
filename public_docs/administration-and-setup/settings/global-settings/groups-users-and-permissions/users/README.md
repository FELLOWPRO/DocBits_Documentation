# Users

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/users/v1/en.mp4" %}

<figure><img src="../../../../../.gitbook/assets/users-list-20261207.png" alt="User list in Settings with the columns Name, E-Mail, Last Login, Admin, System Admin, Active and Actions; names and e-mail addresses are placeholders"><figcaption><p>Settings → Organization &#x26; Access → Users. Names and e-mail addresses are placeholders.</p></figcaption></figure>

The Users page is where administrators manage the people who work in your DocBits organization: add a user, give or take away administrator rights, and switch accounts off when someone leaves. Open it under **Settings → Organization & Access → Users**. Who may see which documents is not decided here but by [Groups and Permissions](../groups-and-permissions/README.md).

## User List

The user table displays the following columns:

| Column | Description |
|--------|-------------|
| **Name** | The full name of the user. |
| **E-Mail** | The user's email address, used as their login identifier. |
| **Last Login** | Date and time of the user's most recent login. The column cannot be sorted. |
| **Admin** | Checkbox for administrator privileges. Admins can access all settings and manage other users. You can tick or clear it directly in the list; the change is saved **immediately**, without a confirmation question (a short message confirms it). |
| **System Admin** | Checkbox indicating the organization's single System Admin — the account DocBits uses for automatic, behind-the-scenes actions (such as automated imports and exports). A System Admin always has Admin privileges too. Read-only in the list. See [Admin Privileges](admin-privileges.md#admin-vs-system-admin) for the difference between Admin and System Admin. |
| **Active** | Shows whether the user account is currently active (read-only in the list). Inactive users cannot log in. Change it with **Account Active** in the edit dialog. |
| **Actions** | Row menu with **Edit** and **Delete**. Clicking a row opens the user's detail page, which also offers **Resend set-password email**. See [Modifying User Details](modifying-user-details.md). |

Use the **Search** bar at the top to find users by first name, last name or e-mail address (not by ID). The list updates after a short pause in typing, or at once when you press Enter. The other columns can be sorted by clicking the heading and reordered by dragging; DocBits remembers the order in your browser. The list has no paging.

A member who may sign in only through single sign-on carries the **SSO only** badge next to the name in the **Name** column. You set this per member in the edit dialog; see [Restrict members to SSO-only sign-in](../../integration/configuring-single-sign-on-sso/README.md#restrict-members-to-sso-only-sign-in). Such a member has no password sign-in, and DocBits refuses a password attempt.

## Sign-in history

The Users page itself shows only the date of the last login. For the full history of successful and failed sign-ins, open **Settings → System & Administration → Activity & Audit** and choose the **Sign-ins** tab. See [Sign-ins (Activity & Audit)](login-analytics.md).

## Adding a New User

1. Click the **Add User** button in the top-right corner.
2. Fill in the dialog:
   * **First Name** and **Last Name**: The user's full name. The last name is required.
   * **E-Mail**: Used as the login identifier and for notifications. It must be a valid e-mail address and cannot be changed later. If the address is already in use, DocBits shows an error.
   * **Admin** and **System Admin**: Tick **Admin** to give administrator rights. Leave both unticked for a standard user. Ticking **System Admin** also grants Admin rights.
3. Click **Save** to create the user account. The new user receives an e-mail with a link to set the first password on the Set Password page. If the e-mail does not arrive, open the user and use **Resend set-password email**. See [Getting Access and Signing In](../../../../../end-user-and-partner-section/end-user-section/getting-access-and-signing-in.md#first-password-for-admin-created-accounts).

<figure><img src="../../../../../.gitbook/assets/users-add-dialog-20261207.png" alt="Add User dialog with the fields First name, Last name and E-Mail and the options Admin and System Admin"><figcaption><p>The Add User dialog.</p></figcaption></figure>

There is no field for a user name or a password: the user signs in with the e-mail address and sets the password through the e-mail link.

> **Note:** Each organization can have only one System Admin, and choosing it automatically grants Admin rights too. You can also set or remove it later in the **Edit User** dialog, but not for your own account. See [Admin Privileges](admin-privileges.md#admin-vs-system-admin) to learn when to use it.

## Next steps

* Change or remove a user: [Modifying User Details](modifying-user-details.md).
* Decide what the user may see and do: [Groups and Permissions](../groups-and-permissions/README.md).
* Understand the roles: [Admin Privileges](admin-privileges.md).
