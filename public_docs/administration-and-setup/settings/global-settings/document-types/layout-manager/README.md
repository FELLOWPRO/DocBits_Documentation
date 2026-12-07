# Layout Manager

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules for the Invoice document type: the Layouts and Selection rules tabs, the Document Type chip, the Field Validation, Approval, Reject and Review screen tabs, the layout cards with their Custom badge and Edit, Clone and Delete actions, and the New layout button"><figcaption>The Layout Manager for the Invoice document type.</figcaption></figure>

The **Layout Manager** decides how a document type looks to the people who validate, approve, reject and review documents: which fields and groups appear on the screen, in which order, and how each field behaves. Every document type has its own layouts.

The **Layouts** link on the document type card always opens this page, **Layouts & Selection Rules**. Layouts are reusable field arrangements, independent of the document origin, and [selection rules](layout-selection-rules.md) decide which layout a document gets. If **Manage Layouts** is switched off for the document type, the page only manages the layouts, and they open in the origin-based builder described in [Origin Layouts](../../../../setup/document-types/origin-layouts.md).

#### Screens and layout types

Validation, approval, reject and review are separate screens, and each of them has its own layouts, its own rules and its own default layout — an approval rule never changes the validation screen. Switch the screen with the **Field Validation**, **Approval**, **Reject** and **Review** tabs.

#### Layout cards

On the **Layouts** tab every layout of the selected screen is a card. A card shows the layout name, whether it belongs to your organisation (**Custom**) or is the **System default**, when it was last edited, and whether a selection rule targets it (**Not targeted by rules** or **Target of n rules**). **Edit** opens the layout in the Layout Builder. **Clone** copies it under a name you choose; the suggested name is the layout name followed by **(Clone)**, and a name that is already taken gets a number, for example **(2)**. **Delete** removes a custom layout after you confirm; a layout that a selection rule still points to cannot be deleted until you change or remove the rule. The system default can only be viewed (**View** instead of **Edit**) and cloned, not changed or deleted. **New layout** asks for a name and opens the Layout Builder on the new, empty layout. Where only one layout per type is possible (the origin-based builder), DocBits opens the existing layout and tells you so instead of creating a second one. The filter above the cards switches between **All**, **My layouts** and **System** layouts.

#### The Layout Builder

**Edit** opens the [Layout Builder](navigating-the-layout-manager.md):

* **Structure**, **Fields** and **Elements** on the left — the layout as a tree, every field of the document type with a counter of the fields already placed, and the groups and form elements you can drag onto the canvas.
* The **canvas** in the middle shows the layout as the user sees it. **Main layout** and **Table** switch between the page and a line-item table, **Document** opens the sample document beside it.
* The **Properties** panel on the right follows the selected element, with its settings grouped into **Display**, **Behaviour**, **Values & lists** and **Automation**. Groups and horizontal separators also have **Borders & spacing**, and table elements have a **Table** section.

**Save** in the header stores the layout; before that, DocBits checks the layout for problems such as a missing name, a field used twice or an empty group. See [Save and Apply Changes](save-and-apply-changes.md) for the check, undo and redo, the JSON buttons and the layout settings.

#### Which layout a document gets

The **Selection rules** tab of each screen holds the rules that pick the layout, and the **FALLBACK** row is the default layout used when no rule matches. Rules are checked each time a document is opened, so a saved layout change also applies to documents that were processed earlier. See [Layout Selection Rules](layout-selection-rules.md).

#### Good practice

* Group related fields and put the fields people need first at the top of each group.
* Clone the standard layout and adjust the copy instead of starting from scratch, so that all layouts keep the same basic structure. The system default can only be viewed.
* Required, validation and OCR settings belong to the field, not to the layout; a layout only decides what is shown and where.
* After a change, open a real document of the type and check the result. Layouts for the validation, approval, reject and review screens are separate.

#### Related pages

* [Navigating the Layout Builder](navigating-the-layout-manager.md)
* [Configuring Field Properties](configuring-field-properties.md)
* [Using the Template Preview](using-the-template-preview.md)
* [Save and Apply Changes](save-and-apply-changes.md)
* [Layout Selection Rules](layout-selection-rules.md)
* [Troubleshooting](troubleshooting.md)
