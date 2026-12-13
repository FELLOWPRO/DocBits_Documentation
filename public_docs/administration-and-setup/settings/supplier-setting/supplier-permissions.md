# Supplier Permissions

Supplier groups and the mapping of your users to them decide which of your employees can access and manage which suppliers. Set them up before you invite suppliers, so that every supplier is handled by the right people from the start.

Both pages are in **Settings → Supplier Settings**: **Supplier Group** and **User and Supplier Group Mapping**. Only administrators can change them.

## Supplier Group

<figure><img src="../../../.gitbook/assets/prior-t015-en.png" alt="Supplier groups with configured names hidden."><figcaption><p>Supplier groups with configured names hidden.</p></figcaption></figure>

Supplier groups categorize suppliers, for example by type, region or role. A group is described by two names:

| Field | Meaning |
| --- | --- |
| **Group API Name** | The technical name that is used by integrations. |
| **Group Name** | The display name shown to users. |

* Click **+ New** to create a group.
* Use the three-dot menu on each row to edit or delete a group.

{% hint style="warning" %}
The **Group API Name** is used by integrations. Check where a group is used before you rename or delete it.
{% endhint %}

## User and Supplier Group Mapping

<figure><img src="../../../.gitbook/assets/prior-t016-en.png" alt="User and supplier-group mapping."><figcaption><p>User and supplier-group mapping.</p></figcaption></figure>

The mapping assigns your users to supplier groups. This controls which employees can access and manage which sets of suppliers. For example, a procurement manager can be mapped to all supplier groups, while a project manager is mapped only to the groups of suppliers that belong to their projects.

Each group is shown as an expandable section listing its assigned users with a member count.

* Click **+ New** within a group to add a user mapping.
* Use the three-dot menu to remove a mapping.

If a user cannot see the suppliers they are responsible for, check that they are mapped to the corresponding supplier group.

**Related guides** · [Supplier Setting](README.md)
