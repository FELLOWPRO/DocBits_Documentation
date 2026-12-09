# M3 export with a TOML mapping

Use **Infor IDM + M3 (TOML)** when the M3 export is configured to build its field values from a TOML mapping. The mapping describes how DocBits values are placed in M3 fields and can contain rules for handling purchase-order differences. The actual field names, required values and accounting treatment depend on your M3 setup and document flow. Agree them with your M3 and finance administrators.

## Before you start

* Identify the DocBits organization, document type and, if used, sub-organization for the export. Obtain the correct Infor connection and IDM mapping files from your administrator; connection files can contain credentials.
* Start with an approved TOML template for your integration and document type. Keep a copy of the previously working mapping before making changes.
* Prepare representative non-production documents and an M3 test destination. Include a document with a purchase order, a document without one if applicable, and examples of relevant tax and price or quantity differences.

## How the mapping is used

DocBits first prepares the invoice data, including the results of applicable rules. It then maps the prepared values to M3 fields. The TOML can contain a `metadata` section, rule definitions and an `export_configuration` section. Depending on the flow, the export configuration contains mappings for the invoice header, tax lines, receipt lines, cost lines, order charges and debit or credit notes. An empty or missing line group in a particular document does not necessarily mean that its mapping is wrong: the document and its rules determine which lines are generated.

A mapping section's `fields` associates a target M3 field with a value expression. A single pair of brackets, such as `[invoice_id]`, refers to a DocBits document field. A double pair, such as `[[purchase_order]]`, refers to a value on the current prepared line. Text without a placeholder is a fixed value. Check the names and required values against your approved template and the M3 API used by your integration.

The following fragment illustrates the direction of mapping. It is **not a complete or ready-to-use configuration**; it does not define the other sections, credentials, rules or all fields required for an M3 export.

```toml
[export_configuration.header.fields]
SINO = "[invoice_id]"

[export_configuration.receipt_lines.fields]
PUNO = "[[purchase_order]]"
```

In this example, the document's `invoice_id` supplies the M3 header field `SINO`; each prepared receipt line supplies its `purchase_order` to `PUNO`. A field name is a technical identifier, not necessarily the label shown on the validation screen. Verify that both the source and target exist in your setup. A syntactically valid TOML file can still produce empty or incorrect values if a referenced field is missing or the wrong line type is used.

## Configure the export

1. In the intended organization, open **Settings → Export**. Create a configuration or open the configuration you are authorized to maintain.
2. Select the intended **Document Type** and, where required, **Sub-Organization**. Under **Export**, choose **Infor**, then choose **Infor IDM + M3 (TOML)** as the **Infor Type**.
3. Provide the connection and IDM mapping files required by your integration. For the M3 mapping, either select the approved TOML file or use **Select TOML** to select a rule set from [Rule Management](../../../administration-and-setup/settings/document-processing/rule-manager/README.md). Do not substitute the `.properties` M3 mapping used by the non-TOML variant.
4. Review the selected files, document type and scope before saving. Reopen the configuration to check which mapping is assigned. Follow your change-control process when activating or changing an existing configuration.

## Test and verify

1. In a non-production environment, save the rule set and assign it to the relevant export configuration. In Rule Management, **Test Export Json** uses the saved, assigned configuration for the document type, not unsaved editor changes. Enter a representative document ID and inspect the resulting JSON.
2. Check the invoice number, supplier, currency, dates, totals and the intended M3 field names against the source document. Inspect receipt, tax, cost and charge lines separately when they apply. Test both a matching purchase order and the relevant difference cases; a correct header does not prove that the lines or rules are correct.
3. With an authorized test destination, run the agreed end-to-end export and check the result in DocBits and the receiving Infor systems. A preview, saved configuration or accepted request alone does not establish that the invoice was received or posted. Confirm receipt and posting separately with the M3 owner.

If a field is empty, check the exact DocBits field ID, the single or double brackets, the applicable line type and the assigned saved TOML. If a line is missing or an amount differs, inspect the source data and rule outcome before changing the mapping. If M3 rejects a request, compare its response with the target field requirements and the integration configuration; do not repeatedly resend a production invoice without checking whether it was already received.

See also [Rule Management](../../../administration-and-setup/settings/document-processing/rule-manager/README.md), [line items in export](../../../administration-and-setup/settings/document-processing/export/line-items-in-export.md) and the [M3 integration overview](README.md).
