# The error screen for a rejected e-invoice

Open the invoice on the dashboard and read the code on the right. It helps you decide whether the supplier needs to correct the invoice or DocBits was unable to finish a check.


An invoice that fails business rules can have its own e-invoice rejection status. Hover over the status badge on the dashboard for the reason. The [document type settings](validation-per-document-type.md) determine whether validation stops processing.

## Example 1: the XML file is damaged

A supplier sends an XML file in which a closing tag does not match its opening tag. The file cannot be read, so DocBits stops at the first check, **L1 · Well-formedness**.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-xml-malformed.png" alt="The error screen for a damaged XML file. The faulty line is marked in the XML."><figcaption><p>The error screen for a damaged XML file. The faulty line is marked in the XML.</p></figcaption></figure>

The screen has two sides:

* **Left: the XML file.** DocBits shows the file with line numbers. The line with the problem is marked in red. Use the buttons above the file to copy the XML or open it in a new tab.
* **On the right**, look for `XML-PARSE` and the affected check. DocBits could not read the XML, so the business rules could not run.

Select **View validation details** to open the full [validation report](validation-report.md).

<figure><img src="../../../../../.gitbook/assets/einvoice-report-xml-malformed.png" alt="The report of the damaged file: one error at level 1 Syntax, with the technical message and the position"><figcaption><p>The report of the damaged file: one error at level 1 Syntax, with the technical message and the position</p></figcaption></figure>

The report names the exact position (here line 5, column 4081) and gives the technical message of the XML parser. Select **Show in XML** to jump to that line. The hint **How to fix** tells you to ask the sender for a corrected file.

## Example 2: the invoice breaks a business rule

The XML is fine, but a required field is missing. For example, the seller cannot be identified because the invoice contains no seller identifier, no registration identifier and no VAT number (rule `BR-CO-26`). The fix is to ask the supplier for an invoice that includes at least one of them.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-view.png" alt="The error screen for a business-rule error: the layer L3 · Business Rules, the rule code and a next step"><figcaption><p>The error screen for a business-rule error: the layer L3 · Business Rules, the rule code and a next step</p></figcaption></figure>

Here the card names the layer **L3 · Business Rules** and the code `BR-CO-26`. The report lists all findings of the invoice, see [Validation report](validation-report.md).

## When DocBits could not check the document

Not every error is a rejection. If the validator cannot read the file at all, the message starts with _could not check this document_ and names the check that stopped it, for example `XML-PARSE` for a damaged XML file or `PDF-UNREADABLE` for a PDF that cannot be opened. DocBits shows the same explanation card as for a rejected invoice, with the check name, the code and the technical message.

A technical failure leaves the business checks incomplete.

* If an XML tag is broken, ask the sender for a corrected file. Restarting cannot repair the contents.
* If you can open the file and suspect a temporary issue, select **Restart Processing**. If the error returns, give your administrator the [finding code](validation-findings.md) and the time of the check.

## The next step box and the buttons

For an invalid e-invoice the page leads with a **Next step** box with the action that helps in this case. **Reject**, the downloads and the printout are described on [Next step and reject a document](validation-next-step-and-reject.md).

Below the box are these buttons:

| Button | What it does |
| --- | --- |
| **Restart Processing** | Runs the processing of the document again, for example after you changed a setting; the check uses the current settings. A restart of an unchanged file fails in the same way. |
| **View DocFlow** | Shows the workflow of the document. |
| **Copy Details** | Copies the error details, for example for a message to your administrator. |
| **Create ticket** | Opens a support ticket with the error details. |

Select **Show technical details** on the card for the raw technical information.

## What to do next

* For a business rule failure, request a corrected invoice or [reject the document](validation-next-step-and-reject.md).
* Warnings alone let the invoice continue. Before approval, check whether a warning indicates a missing rule set.

## Related pages

* [Validation report](validation-report.md): all findings, level by level.
* [Next step and reject a document](validation-next-step-and-reject.md)
* [Validation for each document type](validation-per-document-type.md): turn validation on and set blocking.
