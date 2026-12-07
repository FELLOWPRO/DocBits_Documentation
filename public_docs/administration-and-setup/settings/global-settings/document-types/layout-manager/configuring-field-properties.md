# Configuring field properties

The **Layout Builder** controls how a field appears on a document layout: its label, how wide it is and how it behaves while someone edits a document. It is separate from the document type's [Fields settings](../fields/configuring-field-properties-1.md), where you configure required values, validation, OCR and matching.

The **Properties** panel on the right of the builder is always open and follows whatever you select, so you can work through the layout and adjust one field after another without leaving the screen.

## Select the field you want to change

1. Go to **Settings → Document Types** and select **Layouts** on a document type card.
2. Select **Edit** on the layout you want to change. The Layout Builder opens on the **Fields** tab.
3. Select the field on the canvas, or a row in the **Structure** or **Fields** tab. The field is highlighted on the canvas and the **Properties** panel shows it: the label, and directly below the heading the technical field name with a copy icon.

<figure><img src="../../../../../.gitbook/assets/layout-builder-field-properties-en-20261102.png" alt="Layout Builder with the Invoice number field selected on the Invoice canvas; the Properties panel on the right shows the label Invoice number, the technical name invoice_id with a copy icon and the Display section with Element Width in Percentage 50 and the presets 25, 33, 50, 66, 75 and 100"><figcaption><p>The Properties panel shows the selected field, here <strong>Invoice number</strong> with the technical name <code>invoice_id</code>.</p></figcaption></figure>

Read the technical field name before you change an option. Two fields can carry the same label, for example two fields named **Delivery date**, and only the technical name tells them apart.

## The sections of the Properties panel

The panel groups its options into collapsible sections. Only the sections that apply to the selected element are shown — a text element, for instance, has no **Behaviour** section. Select a section heading to open or close it.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-display-en-20261102.png" alt="Properties panel of the Invoice number field with the Display section open showing Label, Field Name, Display Label On Left, Element Width in Percentage with the presets 25 to 100 and Is Textarea, and the Behaviour section open showing Readonly, Hidden and Tab index"><figcaption><p><strong>Display</strong> and <strong>Behaviour</strong> of the selected field.</p></figcaption></figure>

| Section | Options | What it changes |
| --- | --- | --- |
| **Display** | **Label**, **Field Name**, **Display Label On Left**, **Element Width in Percentage**, **Is Textarea** | The text shown for the field, the name the app stores for it, the place of the label, the width inside its row and whether the input takes several lines. |
| **Behaviour** | **Readonly**, **Hidden**, **Tab index** | Whether the field can be edited, whether it is hidden in this layout, and its position when someone moves through the form with the Tab key. |
| **Values & lists** | **Select AI modeltype**, **Select list of values**, **Field length**, **Banned keywords** | Which AI model and which list of values the field may use, the maximum number of characters and the words the field must not accept. |
| **Automation** | **Run workflow on change**, **Run script on Change** | Start a workflow or a script as soon as the value of the field changes. Configure the workflow or script first. |

**Element Width in Percentage** takes a number; the presets **25**, **33**, **50**, **66**, **75** and **100** next to it set it with one click. A field at **50** fills half of its row; two fields at **50** fit side by side.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-values-automation-en-20261102.png" alt="Properties panel scrolled to the Behaviour, Values & lists and Automation sections: Readonly, Hidden and Tab index, then Select AI modeltype, Select list of values, Field length and Banned keywords, then Run workflow on change and Run script on Change"><figcaption><p><strong>Values & lists</strong> and <strong>Automation</strong> for the same field.</p></figcaption></figure>

**Banned keywords** accepts a comma-separated list, for example `_, *`. **Field length** limits how many characters the field accepts.

### Options that depend on the element

Some options only appear for certain elements:

| Element | Option | What it does |
| --- | --- | --- |
| Field with **Display Label On Left** on | **Label Width in Percentage** | Share of the row taken by the label, from 3 to 100. |
| Text field | **Enforce list of values** (after you select a list of values) | Only values from the selected list are accepted. |
| Check Box | **Field group**, **Field threshold** | Group and threshold the check box belongs to. |
| Button | **Select Button Type** | What the button does. Buttons on approval layouts also have **Select Button Appearance**. |
| Save and go back to Dashboard button | **Enforce validation** | Validates the document before the button saves it. |
| Horizontal Separator | **Color**, **Size** | Colour and thickness (1 to 10) of the line. |
| Extracted Tables | **Column Header Prefix** | Text placed in front of the column headers. |
| Group | **Is Sticky Group**, **Is Hidden Group**, group shortcut | A sticky group is marked as a sticky area of the validation screen. A hidden group is left out, see below. With the shortcut you define a key combination for the group; if it is already in use, the builder says so and **Shift+K** shows the existing shortcuts. |
| Group | **Borders & spacing**: **Active Right Border**, **Active Bottom Border** | Which borders of the group are drawn. |
| Horizontal Separator | **Borders & spacing**: **Space From Top**, **Space From Bottom** | The space above and below the line. |
| Table Of Checkboxes, Extracted Table | **Table** section | Settings of the selected table, row or column. |
| Button | **Translation Key** | Label translation, see [Layout Builder](../../../../setup/document-types/layout-builder.md). |

If a field is marked as hidden in the [Fields settings](../fields/configuring-field-properties-1.md), users do not see it even when it is part of the layout; the **Properties** panel tells you so and offers a **Make visible** button.


## Hide a group

A whole group, for example **Invoice Details**, can be hidden on the validation screen. Select the group on the canvas or in the **Structure** tab and switch on **Is Hidden Group** in the **Properties** panel. New groups start visible.

A hidden group is only left out of the validation screen. Its fields keep their values and are still validated and exported.

To hide or show a group per document instead, use the script function [`set_group_is_hidden()`](../script/scripting-in-docbits/field-functions.md#set_group_is_hidden). A script setting overrides the switch for that document: a script can show a group the layout hides, or hide a group the layout shows.

## Save the change

Every change shows on the canvas immediately and stays unsaved until you select **Save** in the header of the builder. See [Save and Apply Changes](save-and-apply-changes.md) for the other header actions, including template generation and default templates.

Validation, OCR, matching and required values are not part of this panel. Configure them in the document type's Fields settings, described in [Configuring Field Properties](../fields/configuring-field-properties-1.md). For a tour of the whole screen, see [Navigating the Layout Builder](navigating-the-layout-manager.md).

Technical field names and configured origin names are not translated automatically. Save only intended changes and test the resulting validation screen with representative documents. For document-type validation and recognition thresholds, see [Setting Validation and Match Score](../fields/setting-validation-and-match-score.md).
