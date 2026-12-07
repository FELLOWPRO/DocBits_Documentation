# EDI Structure Descriptor File Guide

## 1. Overview

The **Structure Descriptor File** is a **JSON** file that defines how repeating EDI segments (for example `N1`–`N4`) are grouped into structured output. It is the first step of EDI processing:

* **Accurate parsing** of related segments as single units.
* **Consistent output** for the [Transformation](../edi-transformation-file-guide.md) and downstream systems.

_For a full example with segment details, see_ [_Structure Descriptor Example_](edi-structure-descriptor.md)_._

## 2. Access & Basic Editing

#### **Accessing the File**

1. Go to **Settings → Document Processing → Document Types** and open **E-Doc** for the document type you want to configure (for example _Purchase Order_). Administrators normally maintain these files.

    <figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-list-en.png" alt="Older view of the E-Doc page with the EDI format expanded and the STRUCTURE DESCRIPTOR JSON row listed above TRANSFORMATION, PREVIEW and EXTRACTION PATHS"><figcaption>Open E-Doc for your document type; the EDI format lists its configuration files.</figcaption></figure>

2. Expand the **EDI** format. Its steps are shown as pipeline cards, and the Structure Descriptor is listed with the other attributes of the format.
3. Select the **Structure Descriptor** (type JSON) to open it.

#### **Draft Management**

The **Version** dropdown in the header lists the versions of the file. The version marked **Active** is the one DocBits uses.

* **Create a Draft**: Click **Edit** (or the ✏️ pencil in the dropdown) to begin editing. The active file itself cannot be edited directly.
* **Delete Drafts**: Use the 🗑️ trashcan icon to remove unused, inactive drafts.
* **Activate Changes**: Click the ✅ checkmark icon on a draft to approve and publish your changes.
* **Save** is disabled while the JSON is invalid.
  * <mark style="color:red;">**Note**</mark>: Activating a new version will **automatically deactivate** the previous one.

<figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-detail-en.png" alt="Older view of the Structure Descriptor JSON editor with the version list on the left showing version 1 marked Active and a pencil icon to create a draft"><figcaption>The Structure Descriptor file with its version list; the pencil creates a draft you can edit.</figcaption></figure>

## 3. Test with a sample document (parsed output)

The **Sample document** picker and **Run all steps** let you test how an uploaded EDI file is parsed with the currently shown Structure Descriptor, before activating any change.

#### Usage

* Upload an EDI file via the standard upload flow.
* Open the **Structure Descriptor** file as described above.
* Under **Sample document**, choose the uploaded file from the list of latest documents, or paste its document ID or URL.

    <div align="left"><figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-preview-en.png" alt="Older view of the Structure Descriptor page with the test panel open, showing the Document Id input field and the Test button" width="560"><figcaption>The test panel in the older view; today you choose a Sample document and click Run all steps.</figcaption></figure></div>

* Click **Run all steps**.
* The resulting **structured output** is displayed next to the editor.

This is especially useful for debugging mappings and validating structural groupings in real time. A representative EDI document of your own format is required; the result shown depends on the uploaded file.

## 4. Video Walkthrough

A video guide for this file type is available on the [Videos page.](../edi-videos.md)\
Use it to follow along with setup, editing, and previewing.

**Risk:** activating a draft replaces the active version immediately for new EDI documents. Validate changes in a draft with **Run all steps** before you activate.
