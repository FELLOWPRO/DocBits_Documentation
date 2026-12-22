# Electronic documents and EDI configuration

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits E-Invoice Tutorial: Process XRechnung / ZUGFeRD (Factur-X), Validate Data & Automate Workflows
{% endembed %}

Electronic documents such as XRechnung, ZUGFeRD/Factur-X, CFDI or FatturaPA arrive as XML or as a hybrid PDF. DocBits reads the file, extracts the invoice data and renders a readable PDF from it. The **E-Doc** settings hold the rules for every format your organization uses.

**When do you need this page?** In most cases the default rules are enough and you do not have to change anything. Open the E-Doc administration when a field is read from the wrong place, a document type such as credit note is not recognized, or your customer needs a layout change in the readable PDF. Changing rules is a task for administrators who know the XML format involved. The E-Doc pages show New, Reset all to default and Delete only to administrators; the other actions are visible to every user who can open the page, so restrict access to the page to people who should change rules.

{% hint style="warning" %}
**Effect on live documents:** The active version of a rule applies to all new electronic documents of that format in your organization. Test changes on a draft with a sample document first and activate the draft only when the result is correct. Documents that were already processed are not changed by activating a new version.
{% endhint %}

## Open the E-Doc administration

1. Open **Settings → Document Processing → Document Types**.
2. Select the document type, for example **Invoice**, and open **E-Doc** in the footer of its card. The link appears only for document types that support electronic documents.

The formats are grouped by country. Each country shows its flag, its name and how many formats it contains.

<figure><img src="../../../../../.gitbook/assets/edoc-format-list.png" alt="The E-Doc administration with the formats grouped by country, each country showing its flag, name and number of formats"><figcaption><p>Formats are grouped by country and collapsed at the start.</p></figcaption></figure>

Select a country to open its formats. Inside a country the newest version comes first. Combined formats such as Factur-X / ZUGFeRD sit under Germany. The search field looks through format and country names at the same time; DocBits remembers your search per user and document type.

<figure><img src="../../../../../.gitbook/assets/edoc-country-germany.png" alt="Germany opened in the E-Doc administration, listing the German formats with their number of steps"><figcaption><p>Open a country to see its formats.</p></figcaption></figure>

## Formats and their steps

Every format shows its steps as three cards with arrows, in the order DocBits runs them:

| Step | What it does |
| --- | --- |
| **Transformation** | Maps the incoming XML to the DocBits XML. |
| **Extraction paths** | Defines which values DocBits takes from the transformed XML. |
| **Preview** | Defines the layout of the readable PDF that DocBits renders. |

Other attributes of the format, for example the Structure Descriptor of EDI formats, are listed below the cards. Each card shows whether the step is **Default** or **Custom**, its type (XSLT or JSON), its version number and its date. A country and a format show a **custom** badge with the number of custom steps they contain.

<figure><img src="../../../../../.gitbook/assets/edoc-format-pipeline.png" alt="One format expanded in the E-Doc administration with the cards Transformation, Extraction paths and Preview connected by arrows"><figcaption><p>The three steps of a format: Transformation, Extraction paths and Preview.</p></figcaption></figure>

Select a card to open that step. The three-dot menu on a card offers these actions:

| Action | When | What it does |
| --- | --- | --- |
| **Customize** | Default step | Creates your organization's own copy (version 1 of your custom step) and opens it. The default stays unchanged. |
| **Edit** | Custom step | Opens the step. |
| **Reset to default** | Custom step | Removes your custom step with **all its versions**, so the default applies again. This cannot be undone. |
| **Delete** | Administrator view | Deletes the custom step with all its versions. A default step cannot be deleted. This cannot be undone. |

<figure><img src="../../../../../.gitbook/assets/edoc-card-menu-20261207.png" alt="Three-dot menu of the Transformation card of the EDI format with the action Customize"><figcaption><p>The three-dot menu of a default step offers <strong>Customize</strong>.</p></figcaption></figure>

Above the cards, **New** adds an additional attribute for the format, and **Reset all to default** (shown only when custom steps exist) removes all custom steps of the format with all their versions. The UI shows **New**, **Reset all to default** and **Delete** only to administrators.

## Edit a step

The detail page has the same structure for all three steps:

* The header shows the format and a dropdown with its versions, including the status of each version. From the dropdown you can activate, edit or delete a version.
* **Builder**, **Code** and **Flow** switch between the visual editor, the underlying stylesheet or JSON, and the pipeline result.
* **Sample document** offers the latest documents of this format; you can also paste a document ID or URL.
* **Run all steps** runs transformation, extraction and preview for the sample document in one go. A run is limited to 5 MB per value and 20 runs per minute for your organization; wait a moment if DocBits reports too many requests.
* **Save** (or **Ctrl + S**) saves a draft. Save is disabled while the XML (XSLT) or JSON is invalid, so errors are caught before they are stored.
* If you leave a step with unsaved changes, DocBits asks whether to cancel, discard or save them.

<figure><img src="../../../../../.gitbook/assets/edoc-version-dropdown-20261207.png" alt="Version dropdown of the EDI transformation opened in the header, listing v4 Active, v3 Approved and v2 Approved with their dates, checkmarks to activate and pencils to edit"><figcaption><p>The version dropdown lists every version with its status and offers activate and edit actions.</p></figcaption></figure>

Editing an active or already used version does not change it: DocBits creates a draft copy and opens that. A default step is never changed: the first edit creates your organization's own copy. An unused draft is edited in place. A step that was written by hand is not a builder template yet: the **Builder** tab says so and offers **Create new version and convert**, and the **Code** tab shows the same offer as a banner (**Convert to builder template**). Converting creates a new version, and the original stays available.

<figure><img src="../../../../../.gitbook/assets/edoc-convert-to-builder-20261207.png" alt="Builder tab of the EDI Preview step with the message This step is not a builder template yet and the buttons Show code and Create new version and convert"><figcaption><p>A hand-written step offers to be converted into a builder template.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-detail.png" alt="The detail page of a transformation with the version dropdown, Builder, Code and Flow tabs, the sample document picker and the stylesheet in the code editor"><figcaption><p>The detail page: version dropdown in the header, Builder, Code and Flow tabs, sample document and the step itself.</p></figcaption></figure>

### Transformation

The **Builder** shows the source XML on the left, the mapping in the middle and the resulting XML on the right. Select an element in the source tree and drag it onto a field, or add a fixed text value.

A field can be built from several parts, and each part can have a condition: **exists**, **is missing**, **equals**, **does not equal** or a free XPath expression, joined with **all** or **any**. The three panels can be resized, and the result area has a **Fields** list and the **XML** view.

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-builder-20261207.png" alt="Builder tab of the EDI transformation with the source XML tree on the left, the mapping with conditions in the middle and the result with the Fields and XML views on the right; no sample document is selected yet"><figcaption><p>The transformation builder: source XML, mapping with conditions and result.</p></figcaption></figure>

### Extraction paths

The extraction paths builder shows the DocBits XML on the left, the fields in the middle and the path each field uses on the right. Select a field and set its path; existing entries, including older flat entries, keep working. When a stored rule key is a field UUID, the builder lists the field by its name.

<figure><img src="../../../../../.gitbook/assets/edoc-extraction-paths-builder.png" alt="The extraction paths builder with the DocBits XML tree on the left, the field list in the middle and the XPath of each field on the right"><figcaption><p>The extraction paths builder: DocBits XML, fields and their paths.</p></figcaption></figure>

### Preview

The preview builder arranges the PDF with drag-and-drop blocks and shows the result next to them. Page size, margins, font size, colours and block spacing are set for the whole document and apply to every block.

### Flow

**Flow** shows the whole pipeline for the chosen sample document: what the transformation produced, which values the extraction paths found and how the preview renders them. Use it to check a change end to end without leaving the page.

<figure><img src="../../../../../.gitbook/assets/edoc-flow-tab-20261207.png" alt="Flow tab of the EDI transformation showing the pipeline Source XML, Transformation, DocBits XML, Extraction paths with Fields and tables, and Preview with Preview document; the details area asks to choose a sample document first"><figcaption><p>The Flow tab shows the whole pipeline. Choose a sample document to see the data at each stage.</p></figcaption></figure>

## Effective rules and activation

Your organization can have its own version of a rule, which then takes precedence over the default for that format. A new or changed version is a **draft** until you activate it from the version dropdown in the header; only the active version runs. To go back to an earlier custom version, activate it again. To go back to the standard rule, use **Reset to default**, which also removes your custom versions.

If an electronic credit note appears as Invoice, follow the [classification troubleshooting guide](credit-note-recognized-as-invoice.md). It covers the default or organization-specific source, type codes, Extraction Paths and safe activation.

## Country guides

For each country, the country guides list the exact format labels, XML syntax, versions and the available rule components: [eDocs formats, versions and country guides](supported-electronic-documents/README.md). Example files and export screenshots are in [E-Invoice examples](e-invoice-examples/README.md).

## Related pages

* [EDI settings](edi/README.md)
* [EDI Transformation File Guide](edi/edi-transformation-file-guide.md)
* [Supported Electronic Documents](supported-electronic-documents/README.md)
