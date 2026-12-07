# ZUGFeRD Configuration

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits E-Invoice Tutorial: Process XRechnung / ZUGFeRD (Factur-X), Validate Data & Automate Workflows
{% endembed %}

ZUGFeRD invoices work out of the box: the standard configuration is always active. Change it only if your supplier files carry values in places the default does not read, or if you need an additional field in the validation screen. This page explains where to change the three configuration steps of a ZUGFeRD format and how to put a change live safely. For the list of fields that DocBits reads by default, see the [ZUGFeRD Overview](README.md).

## Supported versions

DocBits supports the ZUGFeRD versions 1.0, 2.0, 2.1, 2.2, 2.3, 2.3.2, 2.4 and 2.5 (CII and UBL), each with its own E-Doc entries. See the [version table](README.md#supported-zugferd-versions) and the [Germany guide](../supported-electronic-documents/germany.md) for details.

## Open the configuration

1. Go to **Settings → Document Processing → Document Types → Invoice**.
2. Click **E-Doc**. The list shows all available electronic document formats, grouped by country.
3. Open the ZUGFeRD version you want to change. Every version has the three steps **Transformation**, **Preview** and **Extraction Paths**.

## Which step do I change?

| Step | What it does | Change it when |
| --- | --- | --- |
| **Transformation** | Reads the XML inside the PDF and saves the values in a new, simpler XML structure. | A value sits in a place the default does not read, or you want to derive a value. |
| **Preview** | Produces a readable view of the document. | Only for **Factur-X**. ZUGFeRD documents use the original PDF as preview. |
| **Extraction Paths** | Fills the DocBits fields in the validation screen, for example the invoice table. | You want another XML value in an existing DocBits field, or a new field to be filled. |

## Change a step safely

All three steps follow the same pattern. A draft never affects live documents until you activate it.

1. Open the step (**Transformation**, **Preview** or **Extraction Paths**).
2. Create a new draft with the **pencil icon** and select the draft.
3. Create a new field or modify an existing one (see the step-specific notes below).
4. Click **Save**. Saving stores a draft only.
5. Test the draft with the **Preview** test panel and a representative uploaded document.
6. Activate the draft with the **checkmark**.

{% hint style="warning" %}
After activation the new version is used for all future ZUGFeRD documents of this format in your organization. Test with a representative invoice and a credit note first.
{% endhint %}

### Transformation

In the transformation you define the path that locates a value in the XML file and save it in a new structure, which makes the data easier to access later.

If you add or rename values here, you must use the **newly created XML paths**, not the original ones, in the **Preview** and in the **Extraction Paths**.

### Preview

The preview is used only for **Factur-X** and not for ZUGFeRD; ZUGFeRD uses the original PDF. For Factur-X it generates a user-readable version of the document that you can customize with HTML. If you changed the Transformation, reference the new XML paths in the preview layout.

### Extraction Paths

The extraction paths fill the validation screen, such as the invoice table or the fields configured in the invoice layout.

* The left side is the **DocBits field ID**. You find the IDs under **Settings → Document Processing → Document Types → Invoice → Fields**.
* The right side is the **path to the value** created in the Transformation.

## Effective rules and activation

Organization-specific rules take precedence over defaults for the detected eDoc format. Check the active Transformation and check which node supplies `invoice_type` in the transformed XML; the path depends on the format. A rendered Preview does not prove the stored document type. See the [classification troubleshooting guide](../credit-note-recognized-as-invoice.md) for codes 381/261, later scripts and reprocessing safeguards.
