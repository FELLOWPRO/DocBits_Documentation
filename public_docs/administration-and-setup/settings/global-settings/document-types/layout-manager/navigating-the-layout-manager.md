# Navigating the Layout Builder

Use the **Layout Builder** to arrange the groups and fields that people see on a document. The examples use the **Invoice** document type.

## Open the Invoice layout

1. Go to **Settings → Document Processing → Document Types**.
2. Find **Invoice** and select **Layouts** in the row of links under its name.
3. In the list of layouts, select **Edit** on the layout you want to work on. The Layout Builder opens for that document type. A **System default** layout shows **View** instead of **Edit** and opens read-only.

The **Layouts** link always opens **Layouts & Selection Rules**. If **Manage Layouts** is switched off for the document type, the layouts open in the origin-based builder instead; see [Origin Layouts](../../../../setup/document-types/origin-layouts.md). If you open a builder address without a layout, DocBits takes you back to the list: a layout is only created when you select **New layout**.

<figure><img src="../../../../../.gitbook/assets/layout-builder-document-types-en-20261102.png" alt="Settings page Default Document Types with the Invoice card showing its Standard badge, the Activate and Extraction toggles and the links Layouts, Fields, Tables, Validation Rules, Transformation Rules, Scripts, Model Training, E-Doc, Document Sub Types and Logs"><figcaption><p>Select <strong>Layouts</strong> on the Invoice card.</p></figcaption></figure>

The header of the builder shows the name of the layout with a pencil icon to rename it (a layout needs a name to be saved), the **Document Type** and the **Layout type** of the layout.

Choose another **Document Type** or **Layout type** to switch to a layout of that type. If your organisation has exactly one layout of the target type, it opens. If it has several, DocBits asks you to choose one (**Choose a layout**). If it has none yet, you are asked whether to create it: **Copy default** copies the system default layout, **Create empty** starts with an empty layout. The new layout is named after the document type and the layout type. Unsaved changes are checked first, see [Save and Apply Changes](save-and-apply-changes.md).

<figure><img src="../../../../../.gitbook/assets/layout-builder-choose-layout-20261207.png" alt="Choose a layout dialog for Invoice Approval listing the existing layouts with their last edit dates"><figcaption><p>The <strong>Choose a layout</strong> dialog appears when several layouts of the target type exist.</p></figcaption></figure>


## Work with the three panel tabs

The panel on the left has three tabs: **Structure**, **Fields** and **Elements**. The builder opens on **Fields**.

**Structure** shows the layout as a tree, in the same order as the groups and fields appear on the document. Expand a group with its chevron to see the fields it contains. The search box filters the tree, and selecting a row selects the same element on the canvas.

<figure><img src="../../../../../.gitbook/assets/layout-builder-structure-tab-en-20261102.png" alt="Layout Builder on the Structure tab: the tree with INVOICE DETAIL and the expanded Delivery Details group listing Supplier ID, Supplier Name, Supplier VAT, Supplier IBAN, Bank Id and Address, the Invoice layout on the canvas and the Properties panel on the right"><figcaption>The Structure tree next to the canvas.</figcaption></figure>

**Fields** lists every field the document type offers, grouped into groups. The counter next to a group name tells you how many of its fields are already placed, for example **4/14**. Each field that is already in the layout carries a green check mark. The three buttons below the search box filter the list: the list icon shows all fields, the circle icon only the ones that are not in the layout yet and the eye icon only the hidden ones.

<figure><img src="../../../../../.gitbook/assets/layout-builder-fields-tab-en-20261102.png" alt="Layout Builder on the Fields tab: the search box, the All, Unused and Hidden filter icons, the Invoice details group expanded with the counter 4/14 and its fields each marked with a green check, and the Properties panel of the selected Supplier ID field"><figcaption>Filter the fields and drag the ones you need onto the canvas.</figcaption></figure>

Next to each label the list shows the technical field name in grey (shortened if it is long; hover over the field to see it in full). The **Properties** panel shows it as well, and you can configure the field itself in the [Fields settings](../fields/configuring-field-properties-1.md).

**Elements** holds the blocks you drag onto the canvas: **Groups** with the groups of this layout, and **Form Elements**. The form elements depend on the screen:

- **Field Validation** layouts: Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes, Button, Extracted Tables, Invoice Buttons, Vertex Panel, QR Code Fields and Sub Group.
- **Approval**, **Reject** and **Review** layouts: a different palette with PO Tables, Quote Compare Lines, Auto Accounting, Document Approver, Second Approver, Notes and Button.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-tab-en-20261102.png" alt="Layout Builder on the Elements tab with the Groups section listing the eight Invoice groups and the Form Elements section listing twelve form elements from Text to Sub Group"><figcaption>The Groups and Form Elements palettes.</figcaption></figure>

## Place and arrange elements

- Drag a field from **Fields**, or an element from **Elements**, to the group where it should appear. Fields that are already placed carry a check mark in the **Fields** tab.
- Drag a field within or between groups to reorder it.
- The **+** button above the canvas creates an empty group; the JSON button next to it creates a group from a JSON definition.
- In a group header you can rename the group in **Group Title**, copy its JSON, move the group down or up, or delete it. Use the handle on the right of the header to drag the group.
- Select a field on the canvas to open it in the **Properties** panel on the right. The small toolbar that appears under the selected field removes it from the layout.

## The Properties panel

The panel on the right is always open and follows the element you selected. Its settings are grouped into **Display**, **Behaviour**, **Values & lists** and **Automation**, plus **Borders & spacing** for groups and horizontal separators and **Table** for table elements; only the sections that apply to the selected element are shown. **Display** holds the label, the field name and the **Element Width in Percentage**, which you set with the presets 25, 33, 50, 66, 75 and 100. See [Configuring Field Properties in the Layout Builder](configuring-field-properties.md) for the individual options.

Validation, OCR and matching settings belong to the field itself, not to the layout: configure them in the separate [Fields settings](../fields/configuring-field-properties-1.md).

## Preview and save

The canvas shows the layout as it will look on the document. Use the **Main layout** and **Table** tabs to switch between the page and a line-item table; **Document** opens the sample document beside the canvas. See [Using the Template Preview](using-the-template-preview.md).

Select **Save** in the header when you are done (or press **Ctrl+S**). See [Save and Apply Changes](save-and-apply-changes.md) for the check before saving, undo and redo, the JSON buttons, the layout settings and, for the origin-based builder, default templates and applying a layout to origins.
