# Modifying User Details

Use this page to change a user's data or rights, to switch an account off when someone leaves, or to remove a user for good. You need administrator rights. Open **Settings → Organization & Access → Users**.

<figure><img src="../../../../../.gitbook/assets/prior-u001-en.png" alt="User list in Settings with the columns Name, E-Mail, Last Login, Admin, System Admin and Active"><figcaption><p>Settings → Organization & Access → Users. Click a row to open the user, or use the row's Actions menu.</p></figcaption></figure>

## Edit a user

1. Open **Settings → Organization & Access → Users**.
2. Find the user (use the **Search** bar if the list is long) and choose **Edit** in the row's **Actions** menu, or click the row and then edit the user on the detail page.
3. Change the fields in the **Edit User** dialog:

   | Field | What it does |
   |---|---|
   | **First Name**, **Last Name** | The user's name as shown in DocBits. |
   | **E-Mail** | Read-only. The e-mail address cannot be changed. |
   | **Password** and **Confirm Password** | Optional. Fill them in only if you want to set a new password for the user; the dialog shows which password rules are met. |
   | **Account Active** | Switch it off to block the user from logging in without deleting the account. |
   | **Admin** | Gives administrator rights: access to all settings and user management. |
   | **System Admin** | The single account DocBits uses for automatic actions. See [Admin Privileges](admin-privileges.md#admin-vs-system-admin). |

   <figure><img src="../../../../../.gitbook/assets/prior-u002-en.png" alt="Edit User dialog with name, e-mail, password, Account Active and role fields"><figcaption><p>The Edit User dialog.</p></figcaption></figure>

4. Click **Save**.

A role change takes effect for what the user may do in Settings. If you give or take away **Admin** rights, check afterwards that the user can still do their work. Which documents the user sees is controlled separately by [Groups and Permissions](../groups-and-permissions/README.md).

If a user did not receive the e-mail to set a first password, open the user and use **Resend set-password email**.

## Deactivate a user instead of deleting

When someone leaves the company or is away for a longer time, switch **Account Active** off. The user can no longer log in, and the account stays in the list (shown with the **Active** box cleared), so you can switch it on again later. Prefer this to deleting.

## Delete a user

Deleting is permanent. DocBits warns you: *This will permanently remove the user and all assigned permissions. This action cannot be undone.*

1. Before you delete, check which tasks or documents are assigned to the user and hand them over to a colleague, so that nothing is left unfinished.
2. Choose **Delete** in the user's **Actions** menu (or on the detail page).
3. Confirm with **Delete User**.
