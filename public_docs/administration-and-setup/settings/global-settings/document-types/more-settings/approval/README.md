# Approval & Rejection

Use approval when a document must be checked and released by a responsible person before it is exported, for example an invoice that needs sign-off by a budget owner. With approval on, a validated document waits for an approval decision instead of going straight to export. A reviewer can approve it, reject it with a reason, or, with a second approval stage, pass it on to a second independent reviewer.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/en.mp4" %}
Configure and test invoice approvals
{% endembed %}

[Watch with subtitles](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/en.html)

## Before you start

* Decide which document type needs approval. All approval settings apply to one document type at a time.
* Decide who approves. A switch alone does not assign a person: reviewers need to be in a group with the approval permission for the stage they work on, and the document must be assigned to them. See [Groups, users and permissions](../../../groups-users-and-permissions/README.md).
* Decide whether you need a second, independent review.

## Switch approval on

Open **Settings → Document Processing → Document Types**, select the gear icon on the document type card to open **More Settings**, and expand **Approval & Rejection**. Changes are saved when you change a switch; reload the page to check what was stored.

| Setting | What it does |
| --- | --- |
| Approve before export | Requires an approval decision before the document proceeds to export. |
| Approve before export V2 | Uses the newer approval screen. With V2 on, the **Ready for approval** screen shows a rebuilt approval form that can restrict fields for the approver. Leave V2 off to keep the previous approval screen. See [Document Status](../../../../../../end-user-and-partner-section/end-user-section/dashboard/document-status.md) for where a document waits for approval. |
| Second Approval | Adds a second approval stage to the configured process. |
| [Approval History](approval-history.md) | Shows who approved or rejected the document, when, and with which note, in the approval screen and in field validation. |
| [Approval Stamp](approval-stamp.md) | Places a stamp with the approver's name and the date on the document when it is approved. |

The forms that reviewers see are designed in the same card; see [Design the approval forms](#design-the-approval-forms) below.

{% hint style="warning" %}
Switching approval on changes the route of every new document of this type. Documents wait for a decision until a permitted reviewer acts, so confirm reviewers and permissions first. Approval history alone does not prove that a document reached the ERP.
{% endhint %}

<figure><img src="../../../../../../.gitbook/assets/admin-options-en-2322c0ba802b.png" alt="Saved approval settings in the Approval and Rejection card of a document type"><figcaption><p>Approval settings of a document type.</p></figcaption></figure>

## Check the process with test documents

Before using the process on live documents, run a test document through every stage:

1. Give the first and second reviewer separate groups with the permission for their stage and assign the document to them.
2. As the first reviewer, check the document, add a note and approve. The document should still wait for the second approval, and this account must not be able to perform the second stage.
3. Assign the waiting document to the second reviewer, check it and approve with a separate note.
4. Open the approval history and verify both reviewers, times and notes.
5. Reject a separate test document with a reason and verify that decision after reloading. First approval, outstanding second approval and rejection are different outcomes, and the invoice values must remain unchanged after each decision.

<figure><img src="../../../../../../.gitbook/assets/admin-second-en-2322c0ba802b.png" alt="Approval history with two different reviewers and their review notes"><figcaption><p>Two different reviewers and their saved review notes.</p></figcaption></figure>

## Design the approval forms

Every approval step shows its own form to the reviewer. Design the form before you switch the step on, so the reviewer sees the right fields in the right order.

With **Approve before export** on, the panel shows a link next to each approval step. Select the link to open the form builder for that form:

| Link in the panel | Next to | Form the reviewer sees |
| --- | --- | --- |
| **DESIGN APPROVAL FORM** | **Approve before export** | The standard approval form for a document that is waiting for approval. |
| **DESIGN APPROVAL FORM V2** | **Approve before export V2** | The approval form for the newer approval screen. |
| **DESIGN SECOND APPROVAL FORM** | **Second Approval** | The form for the second approval step. |
| **DESIGN IN REVIEW FORM** | its own row, shown while **Approve before export** is on | The form a reviewer uses while checking a document that is in review. |
| **DESIGN REJECT FORM** | its own row | The form a reviewer uses to reject a document, so they can record a reason. |

A link appears only when the matching step is switched on. The **Design In Review Form** row is shown as long as **Approve before export** is on; the **Design Reject Form** row is always available in the panel. The panel in the example above has **Approve before export** on, so it already shows the **DESIGN APPROVAL FORM** link plus the **Design In Review Form** and **Design Reject Form** rows:

<figure><img src="../../../../../../.gitbook/assets/approval-design-form-buttons-en-20261012.png" alt="English Approval and Rejection panel showing the DESIGN APPROVAL FORM link and the Design In Review Form and Design Reject Form rows"><figcaption>The approval steps and their Design links. Each link opens the form builder for that step.</figcaption></figure>

Selecting a link opens the **form builder** for that form. It is the same builder that is used for document layouts: the top bar starts with the language-origin selector (here **DEFAULT**) followed by a coloured badge that names the form you are editing — **Approval**, **Review** or **Reject**. The left panel has three tabs:

- **Settings** (gear icon) — control the behaviour of the form: **Show Tab Index** and **Auto generate tab index** for the tab order, **Disable Extraction**, and the **Validation time spent counter**.
- **Elements** — expand **GROUPS**, **FIELDS** and **FORM ELEMENTS** and drag what you need onto the canvas. **Fields** holds the document fields; **Form Elements** holds the controls you place on the form, such as **Text**, **Label**, **Check Box**, **Horizontal Separator**, **Notes** and **Button**, along with the approver controls **Document Approver** and **Second Approver**.
- **Properties** — select something on the canvas to change its label, size, colour and other settings.

The top bar also offers **Use default template** to discard your changes, **Edit JSON** to work on the form definition directly, and **Save**. Saving stores the form for that step and document type only, so the approval form, the in-review form and the reject form are kept apart and none of them changes the document layout.

See [Navigating the Layout Builder](../../layout-manager/navigating-the-layout-manager.md) for a walk-through of the panels and [Save and apply changes](../../layout-manager/save-and-apply-changes.md) for what saving does.

## Related pages

- [Groups, users and permissions](../../../groups-users-and-permissions/README.md)
- [Approval history](approval-history.md)
- [Approval stamp](approval-stamp.md)

**Who gives the second approval?** · [Approval and workflow](../../../../../../practice/50-cases.md#set-5)
