# Activating Permissions

The group-based permission system is switched on or off with one toggle, **Activate/de-activate Groups & Permissions**, at the top of **Settings → Organization & Access → Groups and Permissions**. The switch affects every user of the organization at once and is saved immediately, so decide deliberately when to change it.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Groups & Permissions Tutorial: Set User Roles, Access Rights & Secure Your Workspace
{% endembed %}

| | Switched on | Switched off |
|---|---|---|
| Group list on the page | Shown; you can create groups and set permissions | Not shown |
| Access for users | Non-admin users get only what their groups allow; if a user is in several groups, the highest permission per action applies | Group permissions are not applied; all users have full access |
| Organization administrators | Never restricted | Never restricted |

## Enabling the permission system

<figure><img src="../../../../../.gitbook/assets/groups-and-permissions-toggle-on-20261207.png" alt="Groups And Permissions page with the activation toggle switched on and the list of groups"><figcaption><p>The activation toggle at the top of the page is on; the groups are listed below it.</p></figcaption></figure>

* When the permission system is enabled, the access permissions of users and groups are applied.
* Users get access only to what the permissions of their groups explicitly allow.
* Administrators manage the permissions per group and make sure only authorized people can view or edit the data.

<figure><img src="../../../../../.gitbook/assets/group-permission-matrix-20261207.png" alt="Access Control page of a group with Access, List, View, Edit, Delete, Mass Update and approval levels per document type"><figcaption><p>The permission matrix of a group (see <a href="access-control.md">Access Control</a>).</p></figcaption></figure>

{% hint style="warning" %}
Before you switch the system on in a live organization, set up the groups and their permissions first and test them with a non-admin test user. A document type that no group has enabled is not available to non-admin users. A user who belongs to no group is limited to the documents they uploaded or that are assigned to them on the dashboard, so check that every user is in the right group.
{% endhint %}

## Limiting users to their own or assigned documents

There is no separate switch for this. In the group's [Access Control](access-control.md), set the scope of an action such as **List** or **View** to **Owner**, **Assignee** or **Owner & Assignee**. Members then only see or handle documents they uploaded or that are assigned to them or to one of their groups. Documents that nobody has assigned are invisible to such members, so check your assignment process before you use these scopes.

## Disabling the permission system

* When the permission system is switched off, the group settings stay stored but are not applied, and all users have full access.
* This can be useful when open collaboration is temporarily required.
* The risk of data leakage or unauthorized access increases, because users may be able to open sensitive information they are not authorized to see.

Enabling or disabling the permission system is an important decision based on your security requirements and the way your organization works. Where privacy and access control are critical, leave the system enabled. Switch it off only temporarily and with caution.

## Related pages

* [Access Control](access-control.md) for the permission matrix.
* [Troubleshooting](troubleshooting.md) if users cannot see documents or actions.

**How do I enable group permissions?** · [Operations and handover](../../../../../practice/50-cases.md#set-9)
