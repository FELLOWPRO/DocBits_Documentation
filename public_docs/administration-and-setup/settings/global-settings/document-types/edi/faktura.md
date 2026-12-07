# FatturaPA: show an attribute on invoice lines

FatturaPA is the Italian electronic invoice format (see the [Italy guide](supported-electronic-documents/italy.md) for the supported formats). This page explains where to check a line attribute, such as a purchase order number, before changing its mapping or the invoice preview. Use it when a value from the XML is missing in the invoice table of the validation screen, or when it is extracted but does not appear in the invoice preview. **Do not add a second `PURCHASE_ORDER` column without checking the active mapping first:** the standard mapping already contains one.

## Find the three FatturaPA files

Open **Settings → Document Processing → Document Types → Invoice → E-Doc**, then expand **FATTURAPA**. The current list has three different files:

* **TRANSFORMATION (XSLT)** reads the source FatturaPA XML and produces the normalized invoice data.
* **PREVIEW (XSLT)** builds the visual HTML/PDF-style invoice preview from that data.
* **EXTRACTION PATHS (JSON)** maps the normalized values into DocBits fields and table columns.

<figure><img src="../../../../../.gitbook/assets/dbdc-173-fatturapa-list-en.png" alt="E-Doc settings showing FATTURAPA with Transformation, Preview and Extraction Paths"><figcaption><p>The FATTURAPA file list in the E-Doc settings.</p></figcaption></figure>

## Check the extracted line value

Open **EXTRACTION PATHS (JSON)**. In the active version, find the `tables` array and its `columns`. The standard version already includes `{"name": "PURCHASE_ORDER", "path": "PURCHASE_ORDER"}`. Check the value in a real test invoice before editing it. If you need another attribute, identify its value in the normalized data, then add a distinct column name and the corresponding path in a draft version.

<figure><img src="../../../../../.gitbook/assets/dbdc-173-fatturapa-json-en.png" alt="FATTURAPA Extraction Paths JSON with active version and an existing PURCHASE_ORDER table column"><figcaption><p>The active JSON extraction mapping already has a purchase order column.</p></figcaption></figure>

## Change the transformation or preview only when needed

If the normalized value is missing, inspect **TRANSFORMATION (XSLT)** and the source XML path that should produce it. A change here affects the data used by later mapping and preview steps. If the value is extracted correctly but is absent from the visual invoice, inspect **PREVIEW (XSLT)** and the relevant table row in that template. The two XSLT files have different purposes.

<figure><img src="../../../../../.gitbook/assets/dbdc-173-fatturapa-transformation-en.png" alt="FATTURAPA active Transformation XSLT producing normalized INVOICE data"><figcaption><p>Transformation reads source XML and builds normalized invoice fields.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc-173-fatturapa-preview-en.png" alt="FATTURAPA active Preview XSLT with HTML output and invoice table styles"><figcaption><p>Preview controls the visual invoice output.</p></figcaption></figure>

Use the pencil on a version card to prepare a change. Review the draft and use **Preview** with a representative FatturaPA invoice before activating it. Activating a draft changes the output for all future FatturaPA invoices of your organization, so test first.

Do not assume a fixed country of origin for all electronic documents. Check the invoice's country, currency and number format against the source document and your organization's configuration.
