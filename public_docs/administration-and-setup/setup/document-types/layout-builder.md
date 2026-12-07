# Layout Builder

Use the Layout Builder to arrange the fields and controls that people see when they validate or approve a document. A layout belongs to one document type and one layout type (Field Validation, Approval, Reject or Review), so check those at the top of the page before you save. Which layout a document gets is decided by [selection rules](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md); only when **Manage Layouts** is switched off for the document type does the origin of the document decide, see [Origin Layouts](origin-layouts.md).

{% embed url="https://youtu.be/-m45XGiIeig" %}
DocBits Layout Builder Tutorial: Create Custom Document Layouts for Faster, Cleaner Validation
{% endembed %}

## Open the layout

1. Open **Settings → Document Processing → Document Types**.
2. Find the document type and select **Layouts** on its card. This opens **Layouts & Selection Rules**, the list of layouts. For a document subtype, open the layouts from the subtype.
3. Select **Edit** on a layout, or **New layout** to start a new one. A **System default** layout opens read-only (**View**).
4. Check the header. It shows the layout name with a pencil to rename it, followed by **Document Type** (for example **Invoice**) and **Layout type** (for example **Field Validation**). Each selector opens a list; choosing another entry loads a layout of that type, or offers to create one. When **Manage Layouts** is switched off, the left selector is the **origin** instead of the layout name, see [Origin Layouts](origin-layouts.md). If the Layout Builder is unavailable, an administrator may need to enable the module for your organization.

<figure><img src="../../../.gitbook/assets/layout-builder-overview.png" alt="The Layout Builder for an invoice in DocBits, with the header selectors, the Structure, Fields and Elements tabs, the layout canvas and the Properties panel on the right"><figcaption><p>The Layout Builder: the header, the element lists on the left, the canvas in the middle and the Properties panel on the right.</p></figcaption></figure>

## Work with the header

* **Document Type** and **Layout type** switch between layouts. If the target type has several of your layouts you pick one; if it has none you can **Copy default** or **Create empty**.
* Next to **Save**, DocBits shows **Unsaved changes**, or when the layout was last saved. **Save** is greyed out while nothing has changed; **Ctrl+S** (**Cmd+S** on a Mac) saves as well. Before saving, DocBits checks the layout and lists problems such as a missing name, a field used twice or an empty group.
* Icon buttons next to **Save**: **Undo** and **Redo**, **Edit JSON** (**View JSON** on a read-only layout), **Copy JSON** and **Layout settings**. **Auto generate template** appears on Field Validation layouts and replaces the arrangement, so check the result before you save. **Edit JSON** is for advanced configuration and should only be used when you understand the template format.
* When **Manage Layouts** is off, **Apply Default layout to Origins** and **Use default template** are also shown. They replace layouts, so check the selected document type and layout first.
* If you leave the page with unsaved changes, DocBits asks **Discard changes?**.

All header actions are explained in [Save and Apply Changes](../../settings/global-settings/document-types/layout-manager/save-and-apply-changes.md).

## Find elements: Structure, Fields, Elements

The left side has three tabs:

| Tab | Use it for |
| --- | --- |
| **Structure** | See the layout as a tree. Groups and their fields are listed in the order they appear on the canvas, with the number of fields placed and available. |
| **Fields** | All fields configured for the document type, grouped by field group and collapsed by default. The filter switches between **All**, **Unused** and **Hidden** fields, and the technical field name is shown in grey next to the field label. |
| **Elements** | Presentation and interaction controls such as Text, Label, Check Box, separators, tables, buttons and subgroups. Approval, Reject and Review layouts have their own set, for example Document Approver, Second Approver and Notes. |

<figure><img src="../../../.gitbook/assets/layout-builder-structure.png" alt="The Structure tab of the Layout Builder showing the groups Invoice details, Payment details, Purchase Order and Delivery Details expanded into their fields"><figcaption><p>The Structure tab shows the built layout as a tree of groups and fields.</p></figcaption></figure>

Select an item to add it, or drag it into the canvas. A group title tells the person validating the document what belongs in that section. Create or rename reusable document fields in [Document Types](README.md) first.

## Work on the canvas

* **Main layout** shows the layout of the document itself. **Table** shows the table layout used for line items.
* **Document** opens or closes the example document next to the canvas, so you can compare the layout with a real document.
* Groups are drawn as cards; the fields inside a group can be arranged in rows and given different widths.

## Change an element's properties

Select an element or a group on the canvas. **Properties** on the right is always visible and is organised in sections:

* **Display** – label, field name, label position and element width.
* **Behaviour** – read-only, hidden and tab index.
* **Values & lists** – the values offered for the element.
* **Automation** – rules that fill or change the element.
* **Borders & spacing** – borders of a group and the space around a horizontal separator.
* **Table** – settings of table elements.

For the width, choose one of the presets (25, 33, 50, 66, 75 or 100 percent) instead of typing a value; check the result on the canvas. Which sections and options appear depends on the selected element. For more detail, see [Configuring Field Properties](../../settings/global-settings/document-types/layout-manager/configuring-field-properties.md).

## Translate button labels

Buttons such as **Save Rules**, **Auto Accounting**, **PO Match**, **Export**, **Export Without Validation** and **Reject** resolve their label from a translation key. The viewer shows the label in the language of the person who opens the layout. If the key has no text for that language, DocBits shows the label that was saved in the layout.

* A standalone button has a **Translation Key** field in **Properties**.
* **Invoice Buttons** groups several buttons. Set the key for a single child button, or set one key per child in the list on the panel of the group.

Layouts that were built before this change keep their labels: DocBits fills in the default key of each button type for them. Layouts that are saved with a key keep that key, also after a reload.

## Save and go back to Dashboard

A button of the type **Save and go back to Dashboard** stores the document values like **Save** and then opens the Dashboard. The type suits layouts where a reviewer works through a queue of documents one after another.

* Add a button element on the canvas and choose the type in its **Properties**.
* If the save fails, the button stays on the validation screen and does not open the Dashboard, so the problem can be corrected first.
* The label is resolved like the label of any other button; see *Translate button labels* above.

## Review and save

Arrange the groups and fields, check the layout on the canvas and use **Save** in the header when the result is correct. A saved layout applies to every document that the selection rules assign to it, including documents that were processed earlier, as soon as they are opened again. For origin-specific layouts, see [Origin Layouts](origin-layouts.md).
