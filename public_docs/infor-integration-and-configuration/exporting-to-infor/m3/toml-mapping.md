# M3 export with a TOML mapping

A TOML file is a set of instructions for the export. It tells DocBits which value goes into which M3 field. It can also contain rules that decide how to handle differences between an invoice and its purchase order.

For example, the file can say: take the invoice number from DocBits and send it as the M3 field `SINO`. It can map a purchase-order number for each receipt line, or define how a price difference is handled. The file does not send anything by itself: an active **Infor IDM + M3 (TOML)** export configuration must use it.

The actual fields, required values and accounting treatment depend on your M3 setup. Agree changes with your M3 and finance administrators.

## Before you start

* Identify the DocBits organization, document type and, if used, sub-organization for the export. Obtain the correct Infor connection and IDM mapping files from your administrator; connection files can contain credentials.
* Start with an approved TOML template for your integration and document type. Keep a copy of the previously working mapping before making changes.
* Prepare representative non-production documents and an M3 test destination. Include a document with a purchase order, a document without one if applicable, and examples of relevant tax and price or quantity differences.

## How the mapping is used

A TOML mapping has several parts. Start with the export fields, then check any rules that can change the prepared lines:

| Part | What to check |
| --- | --- |
| `metadata` | The version and description help identify the file; they do not activate it. |
| `export_configuration.header.fields` | Assigns document-wide values, such as invoice number and currency, to M3 header fields. |
| `export_configuration.receipt_lines.fields` | Assigns values for each prepared purchase-order receipt line. |
| `tax_lines`, `cost_lines`, `order_header_charges` and `order_line_charges` | Map the corresponding prepared tax, cost and charge lines when those lines are present. |
| `debit_note` and `credit_note` | Contain separate mappings for notes created by the configured flow. |
| `conflict_resolution.rule` | Contains rules with an active flag, criteria and actions. Review them together with the mapping. |
| `enums` | Lists named options used in the configuration; do not assume every option is enabled as a rule. |


DocBits first prepares the invoice data, including the results of applicable rules. It then maps the prepared values to M3 fields. The TOML can contain a `metadata` section, rule definitions and an `export_configuration` section. Depending on the flow, the export configuration contains mappings for the invoice header, tax lines, receipt lines, cost lines, order charges and debit or credit notes. An empty or missing line group in a particular document does not necessarily mean that its mapping is wrong: the document and its rules determine which lines are generated.

A mapping section's `fields` associates a target M3 field with a value expression. A single pair of brackets, such as `[invoice_id]`, refers to a DocBits document field. A double pair, such as `[[purchase_order]]`, refers to a value on the current prepared line. Text without a placeholder is a fixed value. Check the names and required values against your approved template and the M3 API used by your integration.

The following fragment illustrates the direction of mapping. It is **not a complete or ready-to-use configuration**; it does not define the other sections, credentials, rules or all fields required for an M3 export.

```toml
[export_configuration.header.fields]
SINO = "[invoice_id]"

[export_configuration.receipt_lines.fields]
PUNO = "[[purchase_order]]"
```

Read the first assignment from left to right:

1. `SINO` is the target field in M3.
2. The equals sign connects it to the value on the right.
3. `[invoice_id]` tells DocBits to look up its document field named `invoice_id`. The quotation marks make the expression a TOML string.
4. If the test document has invoice number `INV-1001` in that field, the intended value of `SINO` is `INV-1001`.

For a receipt line, `PUNO = "[[purchase_order]]"` uses the purchase order on **that line**. The brackets around a section heading such as `[export_configuration.header.fields]` identify the TOML section; brackets *inside quotation marks* mark a value to look up. They serve different purposes.

| Value in a mapping | Meaning | Example result |
| --- | --- | --- |
| `"[invoice_id]"` | Read a document field. | `INV-1001` for the example invoice. |
| `"[[purchase_order]]"` | Read a value from the current prepared line. | The order number belonging to that line. |
| `"example"` | Use the same literal text for each applicable document. | `example`. |

These are illustrations, not settings to copy into production. A field name is a technical identifier, not necessarily the label on the validation screen. Confirm the source and target fields for your integration. A valid TOML file can still produce an empty or incorrect value if a field is missing or the wrong line type is used.

### Change one field safely

Suppose the M3 owner asks you to review which DocBits field supplies the invoice number:

1. Open **Settings → Document Processing → Lookup Master Data → Rule Management** and open the applicable rule set. If it is a read-only **Default** template, first make an editable duplicate.
2. In **TOML-File**, find `[export_configuration.header.fields]` and the `SINO` line. The text to the left is the M3 target; the value in quotation marks on the right is the source expression.
3. Confirm the correct DocBits field ID with the document-type administrator. Edit the expression only if a change is needed; retain the quotation marks and brackets. Do not copy company-specific fixed values from another mapping.
4. Save the rule set. Assign the saved rule set to the intended TOML export configuration using the steps below. An unsaved change is not used by the export test.
5. With a non-production test invoice, use **Test Export Json** and check that `SINO` contains the expected invoice number. Then verify the actual transfer separately.

The same approach applies to a line field, but check a representative line and use that mapping's line expression. A rule change is different from a field mapping change: a rule's criteria determine when its actions apply. Test an example both inside and outside the intended condition before relying on it.

## Configure the export

<figure><img src="../../../.gitbook/assets/prior-u024-en.png" alt="DocBits export configuration with Infor IDM + M3 (TOML) selected and empty ION API, IDM mapping and TOML mapping file fields"><figcaption><p>Example of an unsaved TOML export configuration. Select the Infor type, then provide the applicable connection and mapping files. No customer files are shown.</p></figcaption></figure>

1. In the intended organization, open **Settings → Export**. Create a configuration or open the configuration you are authorized to maintain.
2. Select the intended **Document Type** and, where required, **Sub-Organization**. Under **Export**, choose **Infor**, then choose **Infor IDM + M3 (TOML)** as the **Infor Type**.
3. Provide the connection and IDM mapping files required by your integration. For the M3 mapping, either select the approved TOML file or use **Select Toml Sample** (called **Select TOML** in some versions) to select a rule set from [Rule Management](../../../administration-and-setup/settings/document-processing/rule-manager/README.md). Do not substitute the `.properties` M3 mapping used by the non-TOML variant.
4. Review the selected files, document type and scope before saving. Reopen the configuration to check which mapping is assigned. Follow your change-control process when activating or changing an existing configuration.
5. Back in the export list, locate the row for the same document type and sub-organization. Check that the TOML configuration is active (green indicator) and that **Export Method** is `infor-m3-toml-cloud`. The similarly named `infor-m3-cloud` method uses the other M3 mapping variant. A configuration title can be chosen freely, so check the method and active state rather than relying on its title. Also confirm that the intended TOML is assigned inside that configuration.

An active row and an assigned file establish the configuration shown in DocBits; they do not by themselves prove which mapping a past export used or that a document reached M3. Check the execution result for the specific document as described below.

## Test and verify

1. In a non-production environment, save the rule set and assign it to the relevant export configuration. In Rule Management, **Test Export Json** uses the saved, assigned configuration for the document type, not unsaved editor changes. Enter a representative document ID and inspect the resulting JSON.
2. Check the invoice number, supplier, currency, dates, totals and the intended M3 field names against the source document. Inspect receipt, tax, cost and charge lines separately when they apply. Test both a matching purchase order and the relevant difference cases; a correct header does not prove that the lines or rules are correct.
3. With an authorized test destination, run the agreed end-to-end export and check the result in DocBits and the receiving Infor systems. A preview, saved configuration or accepted request alone does not establish that the invoice was received or posted. Confirm receipt and posting separately with the M3 owner.

If a field is empty, check the exact DocBits field ID, the single or double brackets, the applicable line type and the assigned saved TOML. If a line is missing or an amount differs, inspect the source data and rule outcome before changing the mapping. If M3 rejects a request, compare its response with the target field requirements and the integration configuration; do not repeatedly resend a production invoice without checking whether it was already received.

See also [Rule Management](../../../administration-and-setup/settings/document-processing/rule-manager/README.md), [line items in export](../../../administration-and-setup/settings/document-processing/export/line-items-in-export.md) and the [M3 integration overview](README.md).
