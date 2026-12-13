# Approval History

Approval History shows how a document passed through the [approval workflow](README.md): who approved or rejected it, when, and with which note. It answers the audit question "who released this document?" directly in the document, without searching logs.

## What users see

With the option on, the approval screen and field validation offer the approval history of the document. It is a timeline with one entry per decision:

* the reviewer's name, with the group the document was assigned to,
* the date and time of the decision,
* an **Approved** or **Rejected** label (rejections are shown in red),
* the note the reviewer entered, if any.

For a workflow with more than one approver, the entries show the sequence of decisions. A document without any decision shows **No approval history available**.

## Switch the history on

1. Open **Settings → Document Processing → Document Types**.
2. On the card of the document type, for example **Invoice**, select the **gear icon** to open **More Settings**.

   <figure><img src="../../../../../../.gitbook/assets/dbdc163-document-types-en.png" alt="Document Types page with an Invoice card and the gear icon for More Settings"><figcaption><p>Open More Settings on the document type whose approval workflow you want to inspect.</p></figcaption></figure>

3. Expand **Approval & Rejection** and switch **Approval History** on. The switch is separate from **Approve before export**, **Second Approval** and **Approval Stamp**, so you can show the history without a stamp and the other way round.

   <figure><img src="../../../../../../.gitbook/assets/dbdc222-approval-history-en.png" alt="Approval and Rejection card with the Approval History switch next to the other approval options"><figcaption><p>The Approval History switch in the Approval &#x26; Rejection card (switched off here).</p></figcaption></figure>

The setting applies to one document type. Decide who may see the decisions before you switch it on, because the history is visible to users who can open the approval view of the document.

## Check the result

Approve or reject a test document of this type, open its approval view and compare the history with what you did: reviewer, time and note. If no history is visible, check the document type, the state of the workflow, the switch and the viewing permissions.

**Who has already decided?** · [Approval and workflow](../../../../../../practice/50-cases.md#set-5)
