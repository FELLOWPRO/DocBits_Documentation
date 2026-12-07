# New Fields with Charges

Some amounts on a document are not ordinary line items — freight, a fuel surcharge, an add-on fee. DocBits can capture them in a **field of their own** and map that field to a **costing element**, so the amount reaches your ERP as the correct charge instead of as a generic line.

This page shows how to add such a field to a document type. Fields in general are described under [Fields](README.md) and [Adding and Editing Fields](adding-and-editing-fields.md).

## Step 1 — Open the field settings of the document type

1. Go to **Settings → Document Processing → Document Types**.
2. On the card of the document type, click **Fields**.

The **Field Settings** page of that document type opens. At the top are the **OCR** and **MATCH SCORE** sliders and **Restore defaults** — and below them the fields, grouped by area of the document: *Invoice details*, *Payment details*, *Purchase order* and so on. Every group has its own **Create field** button.

<figure><img src="../../../../../.gitbook/assets/field-settings-overview.png" alt="The Field Settings page of a document type"><figcaption><p>The field groups of a document type, each with its own Create field button</p></figcaption></figure>

Each row is one field. Next to the field name you find the **REQUIRED**, **Read Only**, **Hidden** and **FORCE VALIDATION** switches, the **Use AI** choice, and the **OCR** and **MATCH SCORE** thresholds.

## Step 2 — Create the field and enable the charge

1. Click **Create field** in the group the new field belongs to, for example *Invoice details*.
2. In the **Document field details** dialog, enter the **Name** — the technical name of the field. It must start with a letter, may contain only letters, digits and underscores (maximum 64 characters), must be unique and cannot be changed later.
3. Enter the **Title** — the name users see in the interface.
4. Pick the data type under **Select field type**. It also cannot be changed after the field is created.
5. Tick **Enable charges element**. The **Please select costing mapping** dropdown appears.
6. Choose the charge type the amount belongs to. The costing mapping is required when the charges element is ticked.

<figure><img src="../../../../../.gitbook/assets/field-charges-dialog.png" alt="The Document field details dialog with Enable charges element ticked"><figcaption><p>Ticking Enable charges element opens the costing mapping dropdown</p></figcaption></figure>

{% hint style="info" %}
The list of costing elements is not part of the field settings — it comes from your master data and is only filled when table extraction for costing elements is switched on for your organization. The charges you want to map must be configured before you create the field: see [Table Extraction for Costing Element](../../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md).
{% endhint %}

## Step 3 — Save

1. Click **Save** in the dialog. The field is created immediately and appears in its group; **Back** closes the dialog without creating it.
2. **Save Settings** is only needed for later changes in the field rows.

From now on the field is extracted with the document and carries its charge type.

## Effect and limits

* The amount of the field is passed on with the charge type you selected instead of as a generic line. The costing elements come from your master data; if the dropdown is empty, configure them first (see the hint above).
* Name and data type cannot be changed afterwards. Choose the costing mapping carefully when you create the field.

Editing fields, groups, search, **OCR** and **MATCH SCORE** per field and **Master Data Settings** are described in [Fields](README.md) and [Adding and Editing Fields](adding-and-editing-fields.md).
