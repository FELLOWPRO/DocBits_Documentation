# Troubleshooting Access Control & Permissions Issues

Use this page when users report unexpected restrictions, such as missing documents, fields that cannot be edited or actions that are denied. Work through the quick table first, then the checklist.

## Quick table

| What the user reports | Check first |
|---|---|
| "I cannot see any documents of a type" | The document type is **Enabled** for one of the user's groups and **List** and **View** are not **No Access** ([step 3](#3-review-the-groups-access-permissions)) |
| "I see some documents but not others" | The **Owner** or **Assignee** scope of **List**/**View**, and whether the document is assigned to the user ([step 5](#5-check-document-assignments)) |
| "I cannot edit a field" | The field level is **Read Only** or **No Access** ([step 4](#4-confirm-field-level-permissions)) |
| "I cannot approve" | **First/Second Approval** is set, and **Edit** and **View** are granted as well ([Access Control](access-control.md#approval-also-needs-edit)) |
| "Nothing is restricted for anybody" | The Groups & Permissions toggle is off, or the user is an administrator ([step 1](#1-verify-that-groups-and-permissions-is-on)) |

## 1. Verify that Groups & Permissions is on

Access Control is only applied while the group system is switched on.

* Open **Settings → Organization & Access → Groups and Permissions**.
* Make sure the toggle **Activate/de-activate Groups & Permissions** at the top is on.
* If it is off, group permissions are not applied. Also remember that **organization administrators always bypass Access Control**, so test with a non-admin user.

## 2. Check group assignments

* On **Settings → Organization & Access → Groups and Permissions**, select the group in the navigator.
* Confirm that the user is a member of the expected group.
* A user who belongs to no group is limited to the documents they uploaded or that are assigned to them. If the user belongs to several groups, the highest permission per action applies.

## 3. Review the group's access permissions

Access is granted per document type and per action.

* Open the group's **⋮** menu and choose **Manage Access Control**.
* Check the document type (for example Invoice or Purchase Order): is its **Access** badge **ENABLED**? New document types start as **Disabled** with **No Access**.
* Check the actions **List**, **View**, **Edit**, **Delete**, **Mass Update**, **First Approval** and **Second Approval**.
* Check the scope of each action: **No Access**, **Everyone**, **Owner**, **Assignee** or **Owner & Assignee**. A scope of **Owner** or **Assignee** only works for documents the user uploaded or that are assigned to them.

## 4. Confirm field-level permissions

* In the group's Access Control, click the document-type row and open the **Field Permissions** panel.
* Check whether the field is **Read/Write**, **Read Only**, **Approval** or **No Access**. Adjust it according to the user's role.

## 5. Check document assignments

If an action is set to **Owner**, **Assignee** or **Owner & Assignee**, users only see or handle documents they uploaded or that are assigned to them or to one of their groups. Open the document as an administrator and check or change the assignment in the document detail view. See [Activating Permissions](activating-permissions.md#limiting-users-to-their-own-or-assigned-documents).

## 6. Compare with a known-working user

Log in as a user from a group with confirmed access and compare which documents and actions are available. This shows whether the problem is specific to one user, one group or the whole organization.

## 7. Change permissions carefully

If permissions were changed recently or users moved between groups, check that the Access Control settings still match the new group setup.

{% hint style="warning" %}
Do not experiment with broad permissions on a live group. Create a test group and a test user to try changes, or use a test organization, because a group with broad permissions gives its members access to real documents.
{% endhint %}

**Why can I read but not approve?** · [Connections and access](../../../../../practice/50-cases.md#set-4)
