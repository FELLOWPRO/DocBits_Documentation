# AI Model

## Overview

The **AI Model** setting allows you to define which AI model is used by default for **field extraction** and **table extraction** during document processing.\
The model choice affects extraction quality, processing time and token cost. Charges depend on your subscription terms.

## How to Access

1.  Navigate to **Settings** → **Document Processing** → **Classification and Extraction** → **General**

    <figure><img src="../../../../.gitbook/assets/site-complete-global-ai-model-options-en.png" alt="The Extraction section of the Classification and Extraction settings with the AI Model menu open"><figcaption><p>The <strong>AI Model</strong> menu in the Extraction settings.</p></figcaption></figure>
2.  Expand **Extraction** and locate the **AI Model** setting.



## AI Model Options

The current menu offers **Full**, **Fast**, **Nexus**, **Nexus Flash**, **Auto** and **Auto Nexus**. These are product tier names, not provider model names. Available options, underlying models and token charges can change, so check your subscription terms for current charges.

| Option | When to use it |
| --- | --- |
| **Full** | Complex layouts where extraction quality matters most; check processing time and cost. |
| **Fast** | Everyday documents where speed matters; the name is not a guarantee for every document. |
| **Nexus** | Alternative tier; compare it with the same document sample before switching. |
| **Nexus Flash** | Faster variant of the Nexus tier; check both quality and latency on your layouts. |
| **Auto** | DocBits selects a tier automatically; check the results and charges. |
| **Auto Nexus** | Automatic selection within the Nexus tiers; check the results and charges. |

The exact selection rules of the automatic options are not described here. Before changing the model, run the same sample of representative documents with each candidate.

When the current extraction template has no override, its model setting falls back to the organization's configuration. An unset supplier-specific value does not universally mean Fast. Compare a fixed sample before changing models; a model change alone does not guarantee field validation, PO matching, approval or export success.



## AI Model Assignment Table

The **Validation screen** provides a supplier-specific model entry point. Its override is stored for the organization and current extraction template (`tfidf_id`); it does not unconditionally update every template or historical document belonging to the same supplier.\
\
For more information, please refer to the corresponding documentation [here](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

The assignment table summarizes template-related extraction preferences. Columns vary by product version; use the current headers to inspect supplier association, model, extraction options and audit information:

* **Supplier ID** – The unique identifier of the supplier
* **AI Model** – The tier configured for this template entry
* **Use Structured Extraction (AI)**, where present – The structured-extraction preference for this entry
* **E-Text** – Indicates whether the E-Text feature is enabled
* **Created By / Modified By / Created On / Modified On** – Who set the entry and when
* **Action** – Contains the option to delete the entry



### Delete Entry – Remove Template Overrides

Before an administrator deletes an entry, identify its extraction template and all preferences it contains. Deletion can remove several template overrides, not only the model setting:

1.  Click the three dots in the **Action** column next to the supplier entry and select **Delete**.


2.  A confirmation dialog will appear—confirm that you want to delete the entry.



After deletion, subsequent processing reads the applicable organization configuration and fallback values for this template. Other templates associated with the same supplier may retain independent overrides. Deletion does not automatically reprocess historical documents.

## Settings and overrides

Structured Output is a separate setting from the model tier. Change it under **More options** on the document; confirming saves the override and restarts that document. The indicators in the settings list are read-only. Deleting a preference entry can remove several overrides at once. See [Structured Output for Tables](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
