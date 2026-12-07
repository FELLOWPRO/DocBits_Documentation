# Approval Stamp

The approval stamp marks a document as approved. When the option is on and a reviewer approves a document, DocBits places a stamp on the document page that shows the approver's name and the date and time of the approval. Anyone who opens the document, or the document PDF your workflow produces, can see who released it and when without opening the approval history.

The stamp is added once per document: if the document already carries an approval stamp, a further approval does not add a second one. It is an optional extra of the [approval workflow](README.md) and is separate from **Second Approval** and [Approval History](approval-history.md); switching one on does not switch the others on.

## Switch the stamp on

1. Open **Settings → Document Processing → Document Types**.
2. On the card of the document type, for example **Invoice**, select the **gear icon** to open **More Settings**.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-document-type-card-en-20261031.png" alt="Invoice document type card with the gear icon that opens More Settings"><figcaption><p>The gear icon on the document type card opens More Settings.</p></figcaption></figure>

3. Expand **Approval & Rejection** and switch **Approval Stamp** on. The switch sits next to **Approve before export**, **Second Approval** and **Approval History**. The setting is saved as soon as you change the switch and applies to this document type only.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-approval-stamp-panel-en-20261031.png" alt="Approval and Rejection card with the Approval Stamp switch next to the other approval options"><figcaption><p>The Approval &#x26; Rejection card. Approval Stamp is shown switched off here.</p></figcaption></figure>

The stamp is placed when a document is approved, so it only appears for documents that go through an approval step.

## What to check

* Approve a test document of this type with an authorised account, reopen it and check that the stamp shows the expected name and date.
* If your process downloads or exports the document as PDF, check that file as well, because the PDF your workflow uses decides whether the stamp is visible there.
* If the stamp is missing, check the document type, the approval status of the document and the switch.

{% hint style="info" %}
The stamp contains the name of the approving user. Consider this before you share approved documents with external parties.
{% endhint %}
