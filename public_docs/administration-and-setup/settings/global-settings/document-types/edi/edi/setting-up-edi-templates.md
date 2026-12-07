---
hidden: true
---

# Configure EDI attributes

An EDI template in DocBits is made of up to four files for one E-Doc format of a document type. You manage all of them under **Settings → Document Processing → Document Types → E-Doc**: open the format group (for example **EDI**), and each file is shown as a card with the chips **Default** or **Custom**, its type (JSON or XSLT), its version and its date.

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-list-en-20261010.png" alt="Older view of the E-Doc settings page listing the four EDI template files for the PURCHASE_ORDER document type: Structure Descriptor, Transformation, Preview and Extraction Paths"><figcaption><p>The EDI template files of a document type on the E-Doc settings page.</p></figcaption></figure>

Click a card to open its editor. The detail page shows a **Version** dropdown in the header (the version in use is marked **Active**), the **Sample document** picker, **Run all steps**, the editor and **Save**. In the code view you can re-indent the code with **Format**. Editing a Default file creates your organization's own copy as a draft first; activate a version from the version dropdown to make it live.

| File | Type | Purpose | Details |
| :--- | :--- | :--- | :--- |
| Structure Descriptor | JSON | Groups repeating EDI segments; DocBits then creates intermediate XML. | [Guide](edi-structure-descriptor-file-guide/README.md) |
| Transformation | XSLT | Maps the intermediate XML to the structured XML DocBits uses. It is not a direct JSON-to-XML operation. | [Guide](edi-transformation-file-guide.md) |
| Extraction Paths | JSON | XPath expressions that map the resulting XML to DocBits fields and table columns. | [Guide](edi-extraction-paths-file-guide.md) |
| Preview | XSLT | Readable display of the document; configured separately. | [Guide](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-transformation-en-20261010.png" alt="The Transformation template editor for the EDI format of the PURCHASE_ORDER document type, showing the version list with an Active badge, the XSLT code editor, and the Format and Save buttons."><figcaption><p>The Transformation (XSLT) editor with the version list on the left.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-extraction-paths-en-20261010.png" alt="The Extraction Paths template editor for the EDI format of the PURCHASE_ORDER document type, showing the JSON file with field and table extraction paths."><figcaption><p>The Extraction Paths (JSON) editor with field and table paths.</p></figcaption></figure>

## Test before you activate

Open the template you want to check, choose a **Sample document** and click **Run all steps**. The result shows the output of the selected version so you can verify it with a representative message. Test fields, rows and amounts against real examples and validate a draft before activation. See the [EDI settings overview](README.md) for the full picture.
