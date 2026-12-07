# Save and apply changes

Changes made in the Layout Builder are not live until you save them. Saving stores the layout for the document type so that new documents use it.

## Saving your changes

After you edit the layout, select **Save** in the header at the top right, or press **Ctrl+S** (**Cmd+S** on a Mac).

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-saved-20261207.png" alt="Layout Builder with the layout name, Document Type and Layout type on the left and the icon buttons Auto generate template, Undo, Redo, Edit JSON, Copy JSON, Layout settings and the greyed-out Save button on the right"><figcaption><p>The header of the Layout Builder with nothing changed: <strong>Save</strong> is greyed out.</p></figcaption></figure>

While you work, the header shows the state of your changes:

- **Save** is greyed out as long as the layout is unchanged — there is nothing to store.
- **Unsaved changes** appears as soon as you modify the layout, including renaming it. **Save** is then available.

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-unsaved-20261207.png" alt="Layout Builder header showing the Unsaved changes indicator next to the icon buttons, with Undo available and Save active"><figcaption><p>The Unsaved changes indicator appears while the layout has not been saved yet.</p></figcaption></figure>

After a successful save, the indicator is replaced by the time the layout was last saved.

A **System default** layout cannot be changed. Its header shows "This is a system default layout and cannot be edited." and has no **Save** button. [Clone](README.md) the layout on the **Layouts** tab and edit the copy.

### The check before saving

Before a layout is stored, DocBits checks it. If something is wrong, a dialog lists every problem, and selecting an entry jumps to the element on the canvas:

- the layout has **no name** (every layout needs one — rename it with the pencil next to the name),
- a **field is used twice** in the layout,
- a **group is empty**,
- a field in the layout **no longer exists** in the document type's [Fields settings](../fields/configuring-field-properties-1.md), for example because it was renamed.

For the last case the dialog offers **Remove missing fields** and **Remove missing fields (and save)**. Both take the affected elements out of the layout; you can then place the field again under its new name. Fix the other problems on the canvas and select **Save** again. Layouts with a field name used twice are also refused with a message that names the field.

### Leaving with unsaved changes

If you try to leave the Layout Builder with unsaved changes, DocBits asks **Discard changes?**. Select **Cancel** to stay and save, or **OK** to leave without saving. The same question appears when you switch the document type, the layout type or, in the origin-based builder, the origin. If you close the browser tab, the browser itself warns you.

<figure><img src="../../../../../.gitbook/assets/layout-builder-save-leave-prompt-en.png" alt="Dialog asking to confirm leaving the Layout Builder with unsaved changes"><figcaption>Confirmation shown when leaving with unsaved changes.</figcaption></figure>

## Other header actions

The other layout actions are separate icon buttons next to **Save**; hover over an icon to see its name:

- **Undo** and **Redo** — step back and forward through your edits in the builder. **Ctrl+Z** undoes, **Ctrl+Shift+Z** (or **Ctrl+Y**) redoes; on a Mac use **Cmd** instead of **Ctrl**. Inside a text field the browser's own undo applies.
- **Edit JSON** (on a read-only layout: **View JSON**) — show or edit the raw layout definition as JSON. Use it only if you understand the layout format.
- **Copy JSON** — copy the layout definition to the clipboard.
- **Layout settings** — open the general settings of the layout, see below.
- **Auto generate template** — build a layout automatically from the fields of the document type. Only available on Field Validation layouts.
- **Apply Default layout to Origins** and **Use default template** — only shown when **Manage Layouts** is switched off for the document type (the origin-based builder, see [Origin Layouts](../../../../setup/document-types/origin-layouts.md)). **Apply Default layout to Origins** copies the default layout to the layouts of the origins you select; **Use default template** resets the current layout to the default after you confirm. Both replace the arrangement you see, so check the document type and layout first, or clone the layout before.

{% hint style="warning" %}
**Auto generate template** and **Use default template** replace the arrangement in the builder. Check the result before you select **Save**.
{% endhint %}


### Layout settings

**Layout settings** opens a small dialog with check boxes for the whole layout:

- **Show Tab Index** — shows the tab index number on the fields in the builder, so you can check the tabbing order. It is a display aid for editing.
- **Auto generate tab index** — tab indexes are assigned to the input fields automatically, in sequential order.
- **Disable Extraction** — hides the grey extraction confirmation box on the field validation screen.
- **Validation time spent counter** — shows a time-spent counter on the validation view.

<figure><img src="../../../../../.gitbook/assets/layout-builder-settings-dialog-20261207.png" alt="Layout settings dialog with the four check boxes Show Tab Index, Auto generate tab index, Disable Extraction and Validation time spent counter"><figcaption><p>The <strong>Layout settings</strong> dialog.</p></figcaption></figure>

Remember to select **Save** after you change a setting.

## Applying the changes

A layout is not copied onto a document. DocBits chooses the layout for a document each time the document is opened, and again after it is saved, by checking the [selection rules](layout-selection-rules.md) against the current values of the document:

- Once saved, the updated layout is used by every document that the rules assign to it, new and already processed ones alike.
- To change which layout a document gets, change the selection rules, not the layout.

## Testing the changes

After saving, open a document of that document type and check that the fields and groups appear as intended. If something is missing, return to the Layout Builder, adjust the layout and save again.
