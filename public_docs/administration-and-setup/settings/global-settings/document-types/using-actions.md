# Using Actions

The **Actions** menu of a sub type also offers **Copy** and **Delete**. Open it from **Settings → Document Processing → Document Types → Document Sub Types**, in the row of the sub type. The other entries (**Fields**, **Layout Builder**, **Scripts**) are described in [Configure subtypes](configure-subtypes.md).

## Copy a sub type

Use **Copy** when a new sub type should start from an existing one, for example a second supplier variant with small differences.

1. In the row of the sub type, open **Actions** and select **Copy**.
2. In the **Clone Sub Document Type** dialog, keep the suggested name (it ends in `_copy`) or enter a clearer one.
3. Select **Save** to create the copy, or **Cancel** to leave without creating it.

The copy starts with the fields, field settings and layouts of the original. Scripts are **not** copied; attach them to the copy again under **Scripts**. The title of the copy is initially the same as its name, so change it under **Edit** if you want a different display name. Changes to the copy do not change the original.

## Delete a sub type

1. In the row of the sub type, open **Actions** and select **Delete**.
2. Confirm the message **Are you sure?** with **Delete**.

{% hint style="warning" %}
Deleting removes only the sub type itself; the parent document type and its documents are not deleted. Delete a sub type only when it is no longer needed, and check beforehand whether documents or suppliers still use it. There is no undo in the interface; if you only want to try something, use **Copy** and work on the copy.
{% endhint %}
