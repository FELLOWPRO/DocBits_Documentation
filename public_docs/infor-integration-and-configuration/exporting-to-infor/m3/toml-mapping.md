# M3 export with a TOML mapping

Use a TOML mapping to tell DocBits **which invoice information M3 should receive and how to prepare it**. For example, you can send the invoice number, currency and purchase-order lines to the matching M3 fields. You can also define rules for handling certain differences between an invoice and its purchase order.

Think of the TOML file as instructions for preparing an export. It does not send an invoice on its own. DocBits uses it when an active **Infor IDM + M3 (TOML)** export configuration is selected for the document.

## What can I do with TOML?

| Your goal | What you configure | Example |
| --- | --- | --- |
| Send invoice details to M3 | Map a DocBits field to an M3 header field. | Send the invoice number to `SINO`. |
| Send purchase-order information | Map values on each prepared receipt line. | Send the line's purchase-order number to `PUNO`. |
| Send amounts and additional lines | Map tax, cost and charge lines when those lines are present. | Send an applicable cost amount to the M3 cost line. |
| Handle invoice and order differences | Set rule criteria and actions for the cases your process supports. | Define what should happen when a price is outside the agreed tolerance. |
| Handle debit or credit notes | Configure the separate note mappings when the process creates them. | Map the header and lines of a resulting note. |

Your M3 setup determines which fields and values are required. The rules and accounting outcomes must be agreed with the people responsible for your M3 and finance processes. A mapping does not guarantee that every document will have every line type.

## Follow one invoice through the export

Imagine a test invoice with invoice number **INV-1001** and a purchase-order line:

1. DocBits reads the invoice and its extracted fields.
2. If the invoice is matched to a purchase order, the configured rules help determine which lines and values are prepared for export.
3. The TOML mapping places those values in M3 fields. In this example, the DocBits invoice number is mapped to `SINO` and the purchase-order number on each receipt line is mapped to `PUNO`.
4. The active TOML export configuration sends the prepared data to the configured destination. Check the result in DocBits and confirm receipt and posting in M3.

The example explains the flow; it does not mean that every export creates a purchase-order line or posts automatically. A preview or an active configuration alone does not prove that M3 received or posted an invoice.

## Step 1: Prepare a safe test

1. Identify the DocBits organization, document type and, if applicable, sub-organization for the export.
2. Obtain an approved TOML template and the correct Infor connection and IDM mapping files from your administrator. The connection file can contain credentials and should be handled securely.
3. Keep a copy of the working mapping before changing it. Prepare a representative test invoice and an M3 **test** destination; include the purchase-order and difference cases relevant to your process.

## Step 2: Choose what information goes to M3

Open **Settings → Document Processing → Lookup Master Data → Rule Management** and open the applicable rule set. If you start from a read-only **Default** template, make an editable duplicate first. The **TOML-File** panel shows the mapping; the rule list shows the rules that can affect the prepared data.

For example, find the invoice header mapping and the receipt-line mapping. The following is a small illustration, **not a complete file**:

```toml
[export_configuration.header.fields]
SINO = "[invoice_id]"

[export_configuration.receipt_lines.fields]
PUNO = "[[purchase_order]]"
```

Read `SINO = "[invoice_id]"` like this:

1. **`SINO`** is the field on the M3 side.
2. **`[invoice_id]`** is the DocBits document field to read.
3. If the test invoice's `invoice_id` is `INV-1001`, the intended value sent as `SINO` is `INV-1001`.

The second line works on receipt lines: `[[purchase_order]]` refers to the order number on the **current line**. In these examples, single brackets inside quotes refer to a document field; double brackets refer to a line value. Text in quotes without brackets is a fixed value. The brackets around a section heading identify the part of the TOML file and have a different purpose.

Before changing a field, confirm the DocBits field ID and the target M3 field with your integration administrator. Keep the quotes and brackets when editing. A file can be valid TOML and still send the wrong value if a field name or line type is wrong. Save the rule set after your changes.

### Where are other settings in the file?

| Section | Purpose |
| --- | --- |
| `metadata` | Describes the file, for example its version. It does not activate the export. |
| `export_configuration.header.fields` | Maps information for the whole invoice. |
| `export_configuration.receipt_lines.fields` | Maps information for individual prepared receipt lines. |
| `tax_lines`, `cost_lines`, `order_header_charges`, `order_line_charges` | Map the corresponding tax, cost and charge lines when present. |
| `debit_note` and `credit_note` | Provide separate mappings for notes created by the configured flow. |
| `conflict_resolution.rule` | Contains rules with an active flag, criteria and actions. |
| `enums` | Lists named options used in the configuration; it does not itself enable every option as a rule. |

To learn how to edit the criteria and actions for a rule, see [Rule Management](../../../administration-and-setup/settings/document-processing/rule-manager/README.md). Test both a matching case and a case that should not match; the correct outcome depends on the agreed rule.

## Step 3: Assign TOML to the export

<figure><img src="../../../.gitbook/assets/prior-u024-en.png" alt="DocBits export configuration with Infor IDM + M3 (TOML) selected and empty ION API, IDM mapping and TOML mapping file fields"><figcaption><p>Example of an unsaved TOML export configuration. Choose the Infor type and provide the files required by your integration.</p></figcaption></figure>

1. Open **Settings → Export** in the intended organization. Create a configuration or open one you are authorized to maintain.
2. Choose the **Document Type** and, if required, the **Sub-Organization**.
3. Set **Export** to **Infor** and **Infor Type** to **Infor IDM + M3 (TOML)**.
4. Add the connection and IDM mapping files required for your integration. For **TOML Mapping File**, upload the approved file or choose the saved rule set with **Select Toml Sample** (called **Select TOML** in some versions). The `.properties` M3 mapping used by the non-TOML variant is a different file.
5. Review the document type, scope and selected files, then save. Reopen the configuration to check which TOML is assigned. Follow your change-control process when activating or changing an existing configuration.

## Step 4: Check that the TOML export is active

Return to the export list and find the row for the intended document type and sub-organization. Check all three points:

1. The row is **active**: its indicator is green.
2. **Export Method** is `infor-m3-toml-cloud`. The similarly named `infor-m3-cloud` is the other M3 mapping variant.
3. The configuration contains the intended TOML file or saved rule set. Check the method and assigned file, not just the configuration title: titles can be chosen freely.

An active row and an assigned file show the current configuration. They do not prove which mapping a previous export used or whether an invoice reached M3.

## Step 5: Test the values and the transfer

1. In a non-production environment, save the rule set and assign it to the relevant export configuration. In Rule Management, open **Test Export Json**, enter the test document ID and select **Test**. The test uses the saved, assigned export configuration, not unsaved editor changes.
2. Compare the resulting values with the test invoice. Start with the invoice number, supplier, currency, dates and total. Then check each applicable receipt, tax, cost and charge line. For the example above, check that `SINO` contains `INV-1001`.
3. Test the purchase-order and difference cases that matter to your process. A correct header does not prove that lines or rules are correct.
4. With an authorized test destination, run the agreed end-to-end export. Check the DocBits result and ask the M3 owner to confirm **receipt and posting separately**. An accepted request alone is not proof of posting.

## If the result is not what you expected

| What you see | Check first |
| --- | --- |
| An M3 field is empty or wrong | Check the DocBits field ID, the brackets, the line type and the saved TOML assigned to the active configuration. |
| A line is missing or an amount differs | Check the source document, prepared lines and applicable rule outcome before changing the mapping. |
| M3 rejects the transfer | Compare the response with the target field requirements and integration settings. Check whether the document was already received before resending. |

See also [line items in export](../../../administration-and-setup/settings/document-processing/export/line-items-in-export.md) and the [M3 integration overview](README.md).
