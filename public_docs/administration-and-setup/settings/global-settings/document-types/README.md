# Document Types

A document type tells DocBits what kind of document it is processing (for example an invoice or an order confirmation) and how: which fields and table columns are extracted, how values are corrected and checked, which layout the reviewer sees and which scripts run. Each document type is configured separately.

**Where:** Settings → Document Processing → Document Types (sidebar group **Document Processing**). You need administrator access.

{% embed url="https://youtu.be/pFz_6tvNlU4" %}
DocBits Document Types Explained: Create, Configure & Assign Processing Settings
{% endembed %}

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207.png" alt="The Document Types page with the Default Document Types section: the Invoice, Credit Note, Delivery Note, Order Confirmation, Contract and Total Withholding Tax cards, each with a Standard badge, the Activate and Extraction switches, a settings gear and the configuration links such as Layouts, Fields, Tables and Document Sub Types"><figcaption><p>The Document Types page. Each card carries the Activate and Extraction switches, the settings gear and the configuration links described below.</p></figcaption></figure>

## Overview

The Document Types page lists all document types recognized and processed by DocBits. It is divided into two sections:

* **Default Document Types**: Pre-configured types provided by DocBits (for example Invoice, Credit Note, Delivery Note, Order Confirmation, Purchase Order and Contract; the exact list depends on your organization). Each card carries a **Standard** badge. These types cannot be deleted. Types that are not available to your user group are not shown.
* **Custom Document Types**: Types you create for your specific business needs. A custom card additionally shows a trash icon to delete the type. A custom type cannot be renamed after it is created.

<figure><img src="../../../../.gitbook/assets/doctypes-custom-overview-20261207.png" alt="The Custom Document Types section of the Document Types page with the New button; each custom card shows the Activate and Extraction switches, the settings gear and a trash icon"><figcaption><p>The Custom Document Types section. In contrast to the default types, each custom card has a trash icon.</p></figcaption></figure>

## Controls per Document Type

Each document type card shows:

| Control | Description |
|---------|-------------|
| **Activate** | Switch that enables or disables this document type for processing. See [Activate or deactivate a document type](activation.md). |
| **Extraction** | Switch that selects the extraction mode, **Flex** or **Fix**. It does not switch extraction on or off. The mode can only be changed for custom document types; for default types the change is rejected with an error message. |
| **Settings** (gear icon) | Opens [More Settings](more-settings/README.md) for this document type, for example Custom Validation Rules, Transformation Rules and Duplicate Detection. |
| **Delete** (trash icon, custom types only) | Deletes the custom document type after a confirmation. See [Delete a custom document type](#delete-a-custom-document-type). |

## Configuration Links

Under the Activate and Extraction switches, each card carries links to the configuration areas of that document type. **Layouts**, **Fields**, **Tables**, **Model Training** and **Document Sub Types** are always shown. **Validation Rules**, **Transformation Rules**, **Scripts**, **E-Doc** and **Logs** appear only when the matching feature is switched on for the type or the organization, so a card can show fewer links than the list below.

| Link | What you configure | Guide |
|------|--------------------|-------|
| **Layouts** | Where the fields sit on the document image in the validation view. | [Layout Manager](layout-manager/README.md) |
| **Fields** | The data fields DocBits extracts from this document type. | [Fields](fields/README.md) |
| **Tables** | The columns of the line-item table. | [Table Columns](table-columns/README.md) |
| **Validation Rules** | Your own rules for values that must be correct before a document can be exported. | [Custom Validation Rules](custom-validation-rules.md) |
| **Transformation Rules** | Steps that correct values after extraction and before validation. | [Transformation Rules](transformation-rules/README.md) |
| **Scripts** | Scripts that run while a document is processed. | [Scripts](script/README.md) |
| **Model Training** | The training data and the model for this document type. | [Model Training](model-training/README.md) |
| **E-Doc** | Electronic document standards such as XRechnung, ZUGFeRD, EDI and FatturaPA. | [E-Docs](edi/README.md) |
| **Document Sub Types** | Subcategories of this document type, for example one per supplier template. | [Document Sub Types](document-sub-types.md) |
| **Logs** | One entry per evaluation of a validation, transformation or layout selection rule, including the condition trace. | [Logs](custom-validation-rules.md#logs) |

## Custom Validation Rules

Custom validation rules are rules **you** write for a single document type. They check values that the standard field checks cannot cover, for example a supplier tax ID that is only required for German invoices above 250 EUR, or a due date that must not be earlier than the invoice date. Each rule has a condition that decides whether it applies at all, a check that must be true, and a severity that decides whether a violation blocks the document (Error) or only shows a message (Warning).

Two things to know before you use them:

* The rules are switched on **per document type**, not for the whole organisation. Open the card's settings gear, open the **Custom Validation Rules** panel and turn the toggle on. The card then shows the **Validation Rules** link.
* While the toggle is on, the built-in amount checks (total amount = net + tax, and the line amount checks) are replaced by your rules. Recreate the checks you rely on as rules before switching it on.

The link on the card opens the rule list of the document type, where you create, activate, edit, test and delete rules.

{% hint style="info" %}
To copy a rule instead of rebuilding it, follow [Duplicate a Custom Validation Rule](duplicate-a-custom-validation-rule.md).
{% endhint %}

[Custom Validation Rules](custom-validation-rules.md) explains the whole workflow: enabling, the rule list, the three levels (header field, table line, whole table), the checks (Required, Formula, Pattern, Range, Compare fields, Allowed values, List of Values), the condition step [Rule Conditions (Applies when)](rule-conditions-applies-when.md), testing a rule against a document, the execution [Logs](custom-validation-rules.md#logs), ready-to-use recipes and troubleshooting.

## Fields and required information

The **Fields** link of a card opens the field configuration of the document type: group, technical field name, display label, required, read-only, hidden, and the OCR and Match Score thresholds. A readable display label is a separate setting from the technical field name; changing it does not create a new field. Marking a field as required means that a value must be supplied. It does not invent a missing value and does not guarantee correct extraction. See [Fields](fields/README.md) and [Adding and editing fields](fields/adding-and-editing-fields.md).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/en.mp4" %}
Configuring fields of a document type
{% endembed %}

[Watch with subtitles](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/en.html)

Before you use a changed configuration in production, test it with representative documents.

## Creating a Custom Document Type

1. Scroll down to the **Custom Document Types** section.
2. Click **+ New**.
3. Enter a clear name for the new document type. The name may contain letters, digits, spaces, hyphens and underscores. DocBits converts spaces to underscores and the name to upper case, and it must not match an existing default or custom type. The name cannot be changed later.
4. Complete the offered setup steps for the intended extraction mode, fields, groups and any tables.
5. After you finish, switch on **Activate** on the new card. **A new document type is inactive by default** and processes no documents until you activate it.

Model training and extraction configuration are separate from merely saving a required-field flag.

## Delete a custom document type

Only custom document types can be deleted. Default types have no trash icon.

1. On the card of the custom type, click the trash icon.
2. Confirm the dialog **Are you sure?** with **Delete**. There is no undo in the interface.

<figure><img src="../../../../.gitbook/assets/doctypes-delete-dialog-20261207.png" alt="The confirmation dialog Are you sure? Confirm your selection! with the buttons Cancel and Delete over the Document Types page"><figcaption><p>Deleting a custom type asks for a confirmation. Cancel leaves the type unchanged.</p></figcaption></figure>

Deleting removes the type together with its field groups, fields, field validation rules, tables and table columns. It does not check whether documents of this type exist, and existing documents are not changed or removed. Deactivate the type instead of deleting it if you only want to stop processing, because deactivating keeps all configuration (see [Activate or deactivate a document type](activation.md)).

{% hint style="info" %}
See [Setup Document Type](../../../setup/document-types/) for detailed setup instructions.
{% endhint %}
