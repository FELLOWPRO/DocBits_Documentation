# Activating Permissions

The group-based permission system is switched on or off with one toggle, **Activate/de-activate Groups & Permissions**, at the top of **Settings → Organization & Access → Groups and Permissions**. The switch affects every user of the organization at once, so decide deliberately when to change it.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Groups & Permissions Tutorial: Set User Roles, Access Rights & Secure Your Workspace
{% endembed %}

| | Switched on | Switched off |
|---|---|---|
| Group list on the page | Shown; you can create groups and set permissions | Not shown |
| Access for users | Non-admin users get only what their groups allow | Group permissions are not applied; users typically have unrestricted access to all resources |
| Organization administrators | Never restricted | Never restricted |

## Enabling the permission system

<figure><img src="../../../../../.gitbook/assets/groups-and-permissions-toggle-on-20261207.png" alt="Groups And Permissions page with the activation toggle switched on and the list of groups"><figcaption><p>The activation toggle at the top of the page is on; the groups are listed below it.</p></figcaption></figure>

* When the permission system is enabled, the access permissions of users and groups are applied.
* Users get access only to what the permissions of their groups explicitly allow.
* Administrators manage the permissions per group and make sure only authorized people can view or edit the data.

<figure><img src="../../../../../.gitbook/assets/group-permission-matrix-20261207.png" alt="Access Control page of a group with Access, List, View, Edit, Delete, Mass Update and approval levels per document type"><figcaption><p>The permission matrix of a group (see <a href="access-control.md">Access Control</a>).</p></figcaption></figure>

{% hint style="warning" %}
Before you switch the system on in a live organization, set up the groups and their permissions first and test them with a non-admin test user. A user who belongs to no group with the needed permissions may lose access to documents and actions they use today.
{% endhint %}

## Only Assigned Documents

If a group offers the **Only assigned documents** option, it controls the visibility of documents for the members of that group:

* **Off**: members who have the view permission can see all documents of the permitted document types, regardless of assignment.
* **On**: members can only see documents that are assigned to them or to a group they belong to.

**Example.** A user in the "Sales" group can see every invoice that the group may view while the option is off. With the option on, the user only sees invoices assigned to them or to "Sales". 

{% hint style="warning" %}
With the option on, documents that nobody has assigned to the user or their group are invisible to that user. Check your assignment process before you switch it on, otherwise users may think documents are missing.
{% endhint %}

## Disabling the permission system

* When the permission system is switched off, group permissions are not applied and users typically have unrestricted access to all resources.
* This can be useful when open collaboration is temporarily required.
* The risk of data leakage or unauthorized access increases, because users may be able to open sensitive information they are not authorized to see.

Enabling or disabling the permission system is an important decision based on your security requirements and the way your organization works. Where privacy and access control are critical, leave the system enabled. Switch it off only temporarily and with caution.

## Related pages

* [Access Control](access-control.md) for the permission matrix.
* [Troubleshooting](troubleshooting.md) if users cannot see documents or actions.
