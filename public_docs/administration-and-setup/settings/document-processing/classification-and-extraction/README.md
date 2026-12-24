# Classification and Extraction

## Overview

**Classification and Extraction** controls how DocBits recognizes what kind of document it received (classification) and how it reads the values and tables from it (extraction). It is used by administrators to tune splitting, table extraction, amount comparison and automatic document-type assignment for the whole organization. Changes affect documents processed afterwards.

In these settings, you can:

* Control how uploaded documents are **split** and how many pages are processed
* Configure **amount formatting** for amount comparison
* Set up **table extraction**, including the AI model used per supplier
* Toggle processing of unsupported **ZUGFeRD** files
* Define **classification rules** that assign a document type automatically
* Review the **AI Models** and their trained labels

The page has **General** and **Classification Rules**, plus **AI Models** when the model and label module is enabled for your organization. Custom classification models and labels in **AI Models** are separate from the extraction-tier selector under **General → Extraction**.

| Tab | Contents |
|---|---|
| General | Document Splitting, Document Processing, Amount Formatting, Table Extraction, Electronic Document |
| Classification Rules | Regex rules that classify documents by source name |
| AI Models | Custom-trained models with their labels, document types and priority |

## Accessing Classification and Extraction Settings

Go to **Settings** → **Document Processing** → **Classification and Extraction**.

## Which setting works at which process step?

<figure><img src="../../../../.gitbook/assets/process-extraction-en-20261028.png" alt="Process from file to recognized data: input, document type, extracted values and result"><figcaption><p>Classification and extraction at each process step. The diagram is schematic; the active settings of your organization determine the actual behavior.</p></figcaption></figure>

Classification answers the question **“What kind of document is this?”**. Extraction answers **“What values does it contain?”**. The settings on this page affect different points of processing and should not be understood as a single AI switch.

1. **Prepare input:** For PDFs, existing text or OCR can be used; supported electronic documents can provide structured values. An activated split can separate an incoming document based on the configured barcode or QR criteria.
2. **Determine document type:** Classification rules and models assign documents to a type and, if necessary, a subtype. This assignment is to be distinguished from the later field and table extraction.
3. **Extract values:** Tables can follow different paths depending on the configuration and applicable saved rules. Header fields have their own source indicators. The selected AI model alone therefore does not explain every row or field value.
4. **Trace the result:** In the validation screen, check which table tab contains the rows and which source indicator a header field has. If a processing step is missing, read the document logs before changing settings.

### Distinguish between rule path and AI path

Appropriate saved table rules can determine the table extraction for the relevant template or supplier. Without suitable rules, the AI path can be used when AI table extraction is activated. Individual columns can have their own AI options. A header field that was filled by AI does not mean the table was extracted by AI as well; header fields and tables are decided separately.

The [Which extraction path was used?](../../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) diagnostic guide explains tabs, source identifiers and protocols. The page [AI model](ai-model.md) explains the organization standard and template-related overrides.

<figure><img src="../../../../.gitbook/assets/dbdc-193-general-overview-en-20261030.png" alt="Classification and Extraction with General, Classification Rules and AI Models, plus Document Splitting and Document Processing"><figcaption><p>General contains processing settings. AI Models is visible here because the module is enabled; its custom classification models are separate from the extraction-tier selector.</p></figcaption></figure>

## General

{% hint style="warning" %}
Settings here apply to the whole organization and to documents processed afterwards. Restart a document to re-extract it with a changed setting.
{% endhint %}

The **General** tab groups settings into collapsible sections. Most controls save when their value changes. A changed nonempty **Barcode Pattern** uses its validation/**Save** action, and a table-extraction version change requires confirmation. Review the organization and intended behavior before editing a control.

### Document Splitting

**Split** decides whether an uploaded document is split into several documents when a barcode appears on one of its pages. The dropdown offers:

* **Do not split uploaded documents** – the default; the document is processed as one file.
* **Split by Barcode/QR-Code** – the document is split at every detected barcode.

<figure><img src="../../../../.gitbook/assets/dbdc-193-document-splitting-en-20261030.png" alt="Document Splitting with barcode and QR-code splitting, selected barcode types and the obscured Barcode Pattern field"><figcaption><p>Review the split method and barcode types before changing them.</p></figcaption></figure>

When **Split by Barcode/QR-Code** is selected, two more fields appear:

* **Barcode Type** – one or more barcode types to detect, for example *CODE-128* or *QR-CODE*.
* **Barcode Pattern** – a regex the barcode value must match before the split is triggered. Leave it empty to split on any barcode of the selected types. The pattern is validated before it is stored; an invalid expression is reported immediately.

After a successful split, the parent document is deleted and the pages continue as separate documents that share the same batch.

<figure><img src="../../../../.gitbook/assets/anatomy-barcode-split.svg" alt="Isometric illustration of eight sheets in a tray with a scanner reading a barcode on sheet 6. Dividers stand in front of sheets 3 and 6, splitting the sheets into three documents, and one rubber band runs round the whole tray."><figcaption><p>Example with the pattern <code>^INV\d{6}$</code>: the codes on sheets 3 and 6 match and each starts a new document, the code on sheet 4 does not match and splits nothing, and the rubber band stands for the batch the resulting documents share.</p></figcaption></figure>

### Document Processing

**Pages to process** limits how many pages are OCRed, classified and extracted per document.

<figure><img src="../../../../.gitbook/assets/dbdc-193-document-processing-en-20261030.png" alt="Document Processing showing Pages to process set to 10 and the explanation that later pages remain stored and read-only"><figcaption><p>This example has a limit of 10 processed pages. The field explains that empty or 0 means all pages; the displayed value has not been changed.</p></figcaption></figure>

* Empty or **0** means all pages are processed.
* A number *N* limits OCR, classification and extraction to the first *N* pages. The complete document is still stored, displayed and exported; pages beyond the limit are shown read-only.

### Amount Formatting

Two switches control how amounts are compared against master data and purchase orders.

<figure><img src="../../../../.gitbook/assets/dbdc-193-amount-formatting-en-20261030.png" alt="Amount Formatting with Allow Rounding During Amount Comparison and Require Exact Match for Amount Comparison"><figcaption><p>The two amount-comparison switches are shown off in this example. Inspect the intended policy before changing either switch.</p></figcaption></figure>

| Allow Rounding | Require Exact Match | Allowed difference when comparing amounts |
| --- | --- | --- |
| off | off | ±0.05 (default behavior) |
| on | off | ±0.5 |
| off | on | none, amounts must match exactly |

Only one of the two switches can be active at a time; enabling one disables the other. Choose the exact match only if your master data and purchase orders carry the same amounts to the cent.

### Table Extraction

{% hint style="info" %}
**Prerequisites for a working table extraction**

* The document type has **table columns** (Settings → Document Processing → Document Types → [Table Columns](../../global-settings/document-types/table-columns/README.md)). Without columns there is nothing to extract into.
* **Table Extraction** or **AI Table Extraction** is switched on below, for the whole organization.
* The document has readable text: OCR ran, or E-Text is used for born-digital PDFs ([OCR Settings](../ocr-settings.md)).
* Training and AI model overrides apply **per layout**, not per supplier name. A trained table applies to all documents that DocBits assigns to this layout. These usually come from one supplier, but can also come from another supplier with a very similar layout.
{% endhint %}

You can extract tables from documents by enabling either **Table Extraction** or **AI Table Extraction**. A trained table (whether AI-based or manual) is always linked to a recognized layout.

<figure><img src="../../../../.gitbook/assets/dbdc-193-table-extraction-en-20261030.png" alt="Extraction controls for rule and AI table extraction, vision mode, structured extraction, hidden fields and the AI model selector"><figcaption><p>The extraction-tier selector is inside General → Extraction.</p></figcaption></figure>

**Table Extraction:** Activates rule-based table extraction. Tables are trained per layout on the validation screen (*Go to table extraction view*).\
Learn more about training [here](../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).

**AI Table Extraction:** Uses AI to extract the table of any supplier without training. If the results for one layout are not accurate enough, train the table on a document with this layout; the saved rules then take precedence over the AI for this layout.

**Use Table Extraction Vision (AI):** Choose the input for AI table extraction from a four-mode dropdown. This is a mode selection, rather than a separate on/off switch. Changing the selected mode saves the setting immediately:

* **Off (text only)** – Only OCR text is used.
* **Images only** – Only the page image is read.
* **Hybrid (text and images)** – Text layer and page image are combined in the same request.
* **Auto (decided per document)** – DocBits chooses text only or hybrid input for each document.

<figure><img src="../../../../.gitbook/assets/dbdc-3-four-vision-options-en-20261031.png" alt="Current English Vision dropdown showing Off (text only), Images only, Hybrid (text and images) and Auto (decided per document)"><figcaption><p>The four input modes </p></figcaption></figure>

**Use Structured Extraction (AI):** The switch sets the organization's structured-output default. The requested columns depend on the three-state Use AI selection; template overrides and supplier training also matter. Read the complete [configuration, preview and example guide](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md) for Structured Output for Tables.

<figure><img src="../../../../.gitbook/assets/structured-output-settings-en-20261104.png" alt="Current Extraction controls. Structured Output is off in this existing configuration, so no schema preview is shown."><figcaption><p>Current Extraction controls. Structured Output is off in this existing configuration, so no schema preview is shown.</p></figcaption></figure>

**Table Extraction for Costing Element:** When enabled, DocBits can extract costing elements from tables at the line level and classify them accordingly.\
Detailed explanation available [here](table-extraction-for-costing-element.md).

**Auto Extract Tax Code:** When enabled, the system automatically fills the **Tax Code** field on the Validation Screen, provided that a tax code field is configured.\
More information on this setting [here](auto-extract-tax-code.md).

**Save extraction rules (Admin only):** Only administrators can click *Save Rules* in table training. Switch it on when users keep saving rules that break a supplier's extraction.

**Extract hidden fields:** Fields marked as hidden in the field settings are extracted as well. Use it when a value is needed for a rule or an export but should not be shown on the validation screen.

**AI Model:** Sets the organization model for field and table extraction. The menu offers Full, Fast, Nexus, Nexus Flash, Auto and Auto Nexus. Check availability, quality, runtime and cost with representative documents. A tier is not always the most accurate or fastest for every document. Template overrides can replace the organization setting. The table below the selector shows:

* Which **suppliers** use which AI model
* Whether they use structured extraction (AI) and E-Text
* Options to delete an entry and thereby reset the supplier to the default

This setting is explained in detail [here](ai-model.md).

#### Why does the table look different per supplier?

Table processing depends on saved rules and settings in the relevant supplier or template context:

* **Saved rules** (table training): position of the table and mapping of its columns on that supplier's layout.
* **AI table tags and formatting rules**: hints the user saved for the AI table of that layout.
* **Template-specific AI model:** The selection made on the validation screen is saved per organization and current extraction template. It does not automatically change every template of the same supplier. Without an override, the applicable organization setting is used.

So supplier A with saved rules shows a deterministic table in the *Extracted table* tab of the validation screen, while supplier B without rules gets the *AI Extracted table*. To make supplier B behave like A, train B's table once. To reset a supplier, delete its rules on the validation screen or reset its training data in the AI Model table. This assumes that DocBits assigns A and B to different layouts: if both share a layout, they also share the saved rules, and deleting the rules affects both.

#### Preference keys

Every toggle in this section is stored as an organization preference. Use the key when you set the value through the API (`/preferences/set_preference`), a script, or the DocBits MCP (`set_preference`).

| Setting (UI label) | Preference key | Values | Default | Scope |
|---|---|---|---|---|
| Split | `SPLIT_DOCUMENT_ON_BARCODE` | `true` / `false` | `false` | Organization |
| Barcode Type | `SPLIT_DOCUMENT_BARCODE_TYPE` | list of barcode type names | empty | Organization |
| Barcode Pattern | `SPLIT_DOCUMENT_BARCODE_PATTERN` | regex string | empty | Organization |
| Pages to process | `RESTRICT_TO_PAGES` | number; empty or `0` = all pages | `150` (see notes) | Organization |
| Allow Rounding During Amount Comparison | `AMOUNTS_ROUNDING` | `true` / `false` | `false` | Organization |
| Require Exact Match for Amount Comparison | `AMOUNTS_NO_ROUNDING` | `true` / `false` | `false` | Organization |
| Table Extraction | `TABLE_EXTRACTION_SETTING` | `true` / `false` | `false` | Organization |
| AI Table extraction | `USE_AI_TABLE_EXTRACTION` | `true` / `false` | `false` | Organization |
| Use Table Extraction Vision (AI) | `TABLE_EXTRACTION_VISION_MODE` | `off`, `vision`, `hybrid`, `auto`; when unset, the legacy preference determines the mode | empty, resolves to `off` (see notes) | Organization |
| Use Table Extraction Vision (AI) – legacy switch | `TABLE_EXTRACTION_USE_VISION` | `true` / `false`; effectively means `vision` | `false` | Organization |
| Use Structured Extraction (AI) | `USE_STRUCTURED_EXTRACTION` | `true` / `false` | environment default (see notes) | Organization; override per layout |
| Table extraction for costing element | `CHARGES_TABLE_EXTRACTION` | `true` / `false` | `false` | Organization |
| Auto extract tax code | `AUTO_EXTRACT_TAX_CODE` | `true` / `false` | `false` | Organization |
| Save extraction rules (Admin only) | `ONLY_ADMIN_CAN_SAVE_RULES` | `true` / `false` | `false` | Organization |
| Extract hidden fields | `EXTRACT_HIDDEN_FIELDS` | `true` / `false` | `true` | Organization |
| AI Model | `AI_MODEL` | tier name: Full, Fast, Nexus, Nexus Flash, Auto, Auto Nexus (set through the AI Model selector; the stored technical values are managed by DocBits) | environment default (see notes) | Organization; override per layout |
| Table extraction version (confirmation dialog) | `TBL_EXT_VERSION` | version string | – | Organization |
| OCR Settings → Use AI data for tables if available | `USE_AI_DATA_FOR_TABLE` | `true` / `false` | `true` | Organization |
| OCR Settings → Use E-Text if available | `USE_ETEXT_IF_AVAILABLE` | `true` / `false` | `true` | Organization; override per layout |

Notes:

* Boolean preferences are stored as the strings `true` / `false`. An unset key uses the default for that setting; the UI shows **Extract hidden fields** as on when unset. Do not assume every absent key means false. For most of these keys, DocBits converts `1` or `0` to `true` / `false`. It does not do this for every key: `USE_STRUCTURED_EXTRACTION`, `EXTRACT_HIDDEN_FIELDS` and `CHARGES_TABLE_EXTRACTION`, for example, are stored exactly as sent. Always send `true` or `false`.
* `RESTRICT_TO_PAGES`: as long as your organization has not saved its own value, the default of `150` pages applies. A saved empty value or `0` means all pages.
* `AI_MODEL` and `USE_STRUCTURED_EXTRACTION` have no fixed default: as long as your organization has not saved its own value, the default of your DocBits environment applies. The settings page shows the value in effect. For a new layout without saved table rules, DocBits can switch structured extraction on automatically and save that for the layout, see [Structured Output for Tables](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* `TABLE_EXTRACTION_VISION_MODE` unset is resolved from the legacy `TABLE_EXTRACTION_USE_VISION` switch: `true` resolves to `vision`, anything else to `off`.
* Changing a key takes effect for documents processed afterwards. Restart a document to re-extract it with the new setting.
* `AI_MODEL`, `USE_STRUCTURED_EXTRACTION` and `USE_ETEXT_IF_AVAILABLE` can be overridden for a single layout: an admin opens a document with this layout on the validation screen and changes the setting under **More options**. The override then takes precedence over the organization preference, and the document restarts. See [Supplier-Specific AI Model](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md) and [Structured Output for Tables](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Through the [DocBits MCP](../../../../advanced-functions-and-tools/docbits-mcp/README.md), `get_preference` reads one key and `set_preference` writes it. Writing requires an organization administrator.

### Electronic Document

**Process Unsupported ZUGFeRD PDF:** If enabled, unsupported **ZUGFeRD** versions will be processed as standard PDFs, and the embedded XML will be ignored.

The list of supported **ZUGFeRD** versions can be found [here](../../global-settings/document-types/edi/zugferd/README.md).

<figure><img src="../../../../.gitbook/assets/dbdc-193-electronic-document-en-20261030.png" alt="Electronic Document with the Process Unsupported ZUGFeRD PDF switch"><figcaption><p>Electronic Document contains the option for unsupported ZUGFeRD PDFs. Its displayed state is an existing setting; no document processing was performed for this capture.</p></figcaption></figure>

## Classification Rules

The **Classification Rules** tab lists the rules that assign a document type automatically during processing. Each rule matches a **regex pattern** against the source name of the document and, on a match, sets the document type and optionally a sub document type.

Switch to the tab by clicking **Classification Rules** at the top of the page.

<figure><img src="../../../../.gitbook/assets/dbdc-193-rules-list-en-20261030.png" alt="Classification Rules with Search by column, Add and the rule-table headings"><figcaption><p>Search existing rules or choose Add to prepare a rule.</p></figcaption></figure>

The table has one row per rule with these columns:

* **Type** – where the pattern is applied. Two types exist: **Barcode** and **E-Mail**.
* **Pattern** – the regex stored for the rule.
* **Document Type** – the document type assigned when the pattern matches.
* **Sub Document Type** – the sub document type assigned when the pattern matches.
* **Sub Organization** – the sub organization the rule is limited to. Empty means the rule applies to all sub organizations.
* **Actions** – the row menu with *Edit* and *Delete*.

The search field above the table filters all columns, including the display labels of the dropdown columns.

### Add a New Classification Rule

1.  Click **Add** above the table.

    <figure><img src="../../../../.gitbook/assets/dbdc-193-rule-add-en-20261030.png" alt="Blank Configure classification Rule dialog with Pattern, Show help, Type, organization, document type, Cancel and Save"><figcaption><p>Add opens this blank rule form.</p></figcaption></figure>
2. Fill in the fields:
   * **Pattern** (required) – the regex the rule looks for.
   * **Type** (required) – **Barcode** or **E-Mail**. This decides which source name the pattern is matched against.
   * **Sub Organization** *(optional)* – limits the rule to one sub organization.
   * **Document Type** – the document type assigned when the pattern matches.
   * **Sub Document Type** *(optional)* – a more specific type; the list depends on the selected document type. Changing the document type clears the sub document type.
3.  Click **Save**.

The dialog validates the pattern before saving. A pattern that is already used by another rule is rejected with *Pattern already exists*; an empty pattern is rejected with the required-field message.

#### Pattern help

The **Show help** switch below the pattern field opens an inline reference with the source-name formats the pattern is matched against:

* **O365** – `Shared Email + Folder › Shared Email › Folder › Email › Id`
* **Gmail** – `Email + Folder › Folder › Email › Id`

<figure><img src="../../../../.gitbook/assets/dbdc-193-rule-pattern-help-en-20261030.png" alt="Pattern help showing O365 and Gmail source-name formats, regular-expression examples and matching tips"><figcaption><p>Show help explains which source name the regex matches. The reference and examples are displayed without entering or saving a rule.</p></figcaption></figure>

Examples given in the panel:

* `.*@acme\.de.*` – any source from that mailbox
* `^ap@acme\.de:.*` – a specific mailbox, any folder

Tip: anchor with `^` / `$` for exact matches, escape dots as `\.`, and use `:` as the field separator. The first set of fields present in the source name wins.

If you use the **E-Mail** type, the pattern is matched against the mailbox and folder names of the imported mail, not against the document content.

### Edit a Classification Rule

1.  Click the three dots in the **Actions** column of the rule you want to change.
2.  Select **Edit**. The dialog opens with the rule's current values.
3. Make your changes to the pattern, type, sub organization, document type or sub document type.
4.  Click **Save**.

The same validation applies as when adding a rule: the pattern must not be empty and must not duplicate another rule's pattern.

### Delete a Classification Rule

1. Click the three dots in the **Actions** column.
2. Select **Delete**.

The rule is removed from the list immediately. Deleting a rule does not change documents that were already classified with it.

## AI Models

The **AI Models** tab shows the custom-trained models available for document classification and their labels. It only appears when the model and label module is enabled for your organization.

<figure><img src="../../../../.gitbook/assets/dbdc-193-ai-models-empty-en-20261030.png" alt="AI Models tab selected with No Record Found in the current organization"><figcaption><p>AI Models is an optional tab for custom classification models and labels. In this organization its successful list read returned no models; this does not describe the extraction-tier setting.</p></figcaption></figure>

If no custom model is available for the organization, the tab shows *No Record Found!*.

### Models

Each model is an expandable entry with:

* The **model name** and a badge **Default** on the model that is used when nothing else applies.
* The number of **labels** trained for that model.
* Per model, once expanded: **Type**, **First page only** and **Version**.

Below that information, the labels of the model are listed.

### Labels

Labels are what the model learns. Each label maps a pattern the model recognizes to a document type.

* **Name** – the label's name.
* **Next model** – a model that continues processing the output of this label.
* **DOC TYPE** – the document type assigned by the label.
* **Sub Document Type** – a more specific type for the label.
* **Priority** – the order in which the labels are evaluated; lower numbers first.

The search field above the label table filters the labels of the selected model.

### Editing a label

Click the pen icon on a label row to open the edit dialog. It offers **Next model** and **Document Type**; set one of them, since the dialog requires either a next model or a document type. Click **Save** to apply the change.

## Related pages

* [AI Table](../../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Structured Output for Tables](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)
* [AI Model](ai-model.md) – the six extraction tiers and how a supplier gets its own model
* [Auto Extract Tax Code](auto-extract-tax-code.md)
* [Table Extraction for Costing Element](table-extraction-for-costing-element.md)
* [OCR Settings](../ocr-settings.md)

