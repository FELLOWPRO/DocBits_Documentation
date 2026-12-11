# Next step and reject a document

**Reject document** changes the document status and saves your reason. This action sends no email. Before contacting the supplier, check whether validation already triggered a [supplier notification](../notification-routing.md).

## What to do next

<figure><img src="../../../../../.gitbook/assets/einvoice-report-next-step.png" alt="The assessment, the next step and the buttons at the end of the report"><figcaption><p>The assessment, the next step and the buttons at the end of the report</p></figcaption></figure>

The **Assessment** says in one sentence whether the invoice conforms. The block **Next step** tells you what to do:

| Result                 | Next step                                                                                              |
| ---------------------- | ------------------------------------------------------------------------------------------------------ |
| Business rule failure | Ask the sender for a corrected invoice. Process it as a new document. |
| Incomplete check | Look up the [finding code](validation-findings.md) before asking the supplier to make a correction. |
| Warnings only | Processing can continue. Check for skipped rules before approval. |

The buttons at the end of the report:

* **Reject document**: opens the reject dialog (see below).
* **Report (HTML)** and **Report (XML)**: download the report, for example to send it to the supplier.
* **Close** (or **Back to document**): return to the document.

## Reject a document

<figure><img src="../../../../../.gitbook/assets/einvoice-reject-dialog.png" alt="The reason is filled from the errors in the report. You can edit it."><figcaption><p>The reason is filled from the errors in the report. You can edit it.</p></figcaption></figure>

1. In the report, select **Reject document**.
2. Check the **Reason**. DocBits fills it from the errors in the report. You can edit the text.
3. Select **Reject document** to confirm. The status changes to **Rejected**. The reason is saved as a note, and the report stays with the document.

Select **Cancel** to keep the document as it is.

> Only users who are allowed to edit documents see **Reject document**. The button is hidden when the document is already rejected or completed.

## Reject from the error screen

The [error screen](validation-error-screen.md) offers the same action as **Reject** in its **Next step** box. The dialog names the file, the seller and the invoice number, and tells you that the document gets the status **Rejected** with a note in its history and that the supplier is not told. It asks for a reason and confirms with **Reject now**. If something fails, the message appears inside the dialog and you can try again. The box also offers **Download invoice XML** (the file as it was received, for example to send it back to the supplier) and **Print report**.
