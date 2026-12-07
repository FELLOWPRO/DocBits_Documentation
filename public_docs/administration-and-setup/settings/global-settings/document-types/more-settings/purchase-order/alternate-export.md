# Alternate Export

## Overview

An **alternate export** adds a second export option to the export dropdown of the purchase order matching screen. The option appears only while the document is in a status you choose, and it exports with an export configuration you choose. Use it when documents in a given status need a different export than the standard one, for example a different target or a different field mapping for documents that are approved and waiting for export.

The setting lives in the **Export Settings** section of the document type, not in the Purchase Order section. This page explains how to set it up.

## Activation Steps

1. Go to **Settings → Document Processing → Document Types**.
2. Find the card of the document type and click its gear icon (**More Settings**).
3. Open the **Export Settings** section and switch on **Alternate Export**.

<figure><img src="../../../../../../.gitbook/assets/po-settings-alternate-export-en-20261031.png" alt="Export Settings section of the Invoice document type with the Alternate Export switch on, the Status dropdown and the Export Configuration dropdown"><figcaption>The <strong>Alternate Export</strong> switch in the <strong>Export Settings</strong> section. With the switch on, the <strong>Status</strong> and <strong>Export Configuration</strong> dropdowns appear next to it.</figcaption></figure>

## How to set up

Once the setting is enabled, you can choose a document status and assign a predefined export configuration.

* **Status** — the document status in which the extra export option is offered.
* **Export Configuration** — the export configuration the option uses.

To create or change export configurations, see [Export](../../../../document-processing/export/README.md).

Choose one of the following statuses. Statuses such as **Validated, pending export** or **Approved pending export** are typical choices, because the document is ready to leave DocBits in them:

* Classified
* Pending confirmation
* Pending Approval
* Pending second approval
* Validated, pending export
* Approved pending export
* Rejected
* Finished
* Exported
* On hold
* Workflow
* Error
* In Review

After setup, the additional export option appears in the export options of the purchase order matching screen. It uses the specified export configuration and is offered only while the document is in the defined status.
