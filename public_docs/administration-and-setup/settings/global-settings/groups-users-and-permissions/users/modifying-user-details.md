# Modifying User Details

Use this page to change a user's data or rights, to switch an account off when someone leaves, or to remove a user for good. You need administrator rights. Open **Settings → Organization & Access → Users**.

<figure><img src="../../../../../.gitbook/assets/users-row-menu-20261207.png" alt="User list with the row Actions menu open, showing Edit and Delete"><figcaption><p>Settings → Organization &#x26; Access → Users. Click a row to open the user, or use the row's Actions menu with Edit and Delete.</p></figcaption></figure>

## Edit a user

1. Open **Settings → Organization & Access → Users**.
2. Find the user (use the **Search** bar, which searches name and e-mail address, if the list is long) and choose **Edit** in the row menu, or click the row and use **Edit** on the detail page.
3. Change the fields in the **Edit User** dialog:

   | Field | What it does |
   |---|---|
   | **First Name**, **Last Name** | The user's name as shown in DocBits. The last name is required. |
   | **E-Mail** | Read-only. The e-mail address cannot be changed. |
   | **Password** and **Confirm Password** | Optional. Fill them in only if you want to set a new password for the user. The password needs at least 8 characters with a lowercase letter, an uppercase letter, a digit and a special character; the dialog shows which rules are met and warns if the two entries do not match. A new password set here ends the user's current sessions. |
   | **Account Active** | Switch it off to block the user from logging in without deleting the account. |
   | **May only sign in through SSO** | Shown when single sign-on is configured for your organisation and you edit another member. Tick it to stop the member from signing in with a DocBits password; the password fields are then hidden. See [Configuring Single Sign-On (SSO)](../../integration/configuring-single-sign-on-sso/README.md#restrict-members-to-sso-only-sign-in). |
   | **Admin** | Gives administrator rights: access to all settings and user management. Ticking **System Admin** sets it automatically. |
   | **System Admin** | The single account DocBits uses for automatic actions. If the organization already has one, DocBits refuses a second. You cannot change this for your own account. See [Admin Privileges](admin-privileges.md#admin-vs-system-admin). |

   <figure><img src="../../../../../.gitbook/assets/prior-u002-en.png" alt="Edit User dialog with name, e-mail, password, Account Active and role fields"><figcaption><p>The Edit User dialog.</p></figcaption></figure>

4. Click **Save**.

A role change takes effect for what the user may do in Settings. If you give or take away **Admin** rights, check afterwards that the user can still do their work. Which documents the user sees is controlled separately by [Groups and Permissions](../groups-and-permissions/README.md).

## The user detail page

Click a row to open the detail page. It shows the name, an **Active** or **Inactive** badge, the e-mail address and the last login, and offers the buttons **Resend set-password email**, **Edit** and **Delete User**. Below, cards show the account information (creation date, company, role, whether the user is Admin or System Admin), the groups and sub-organizations the user belongs to, and recent activity (last login, who edited the account last, login history).

<figure><img src="../../../../../.gitbook/assets/users-detail-20261207.png" alt="User detail page with the buttons Resend set-password email, Edit and Delete User and the cards Account Information, Access and Membership and Recent Activity; the name and e-mail address are placeholders"><figcaption><p>The user detail page. The name and e-mail address are placeholders.</p></figcaption></figure>

**Resend set-password email** sends a new link after a confirmation. The link is valid for 24 hours; an earlier link stays valid. DocBits allows one e-mail per user and minute, and does not send it for deactivated accounts.

## Deactivate a user instead of deleting

When someone leaves the company or is away for a longer time, switch **Account Active** off. The user can no longer log in, and the account stays in the list (shown with the **Active** box cleared), so you can switch it on again later. Sub-organization memberships are kept. Prefer this to deleting.

## Delete a user

Deleting is permanent and removes the user from your organization and from all its sub-organizations. You cannot delete your own account. DocBits warns you: *This will permanently remove the user and all assigned permissions. This action cannot be undone.*

1. Before you delete, check which tasks or documents are assigned to the user and hand them over to a colleague, so that nothing is left unfinished.
2. Choose **Delete** in the user's row menu (or **Delete User** on the detail page).
3. Confirm with **Delete User**.

<figure><img src="../../../../../.gitbook/assets/users-delete-dialog-20261207.png" alt="Confirmation dialog Delete User with the warning that the user and all assigned permissions are removed permanently, and the buttons Cancel and Delete User"><figcaption><p>The confirmation dialog. Use <strong>Cancel</strong> if you are not sure.</p></figcaption></figure>
