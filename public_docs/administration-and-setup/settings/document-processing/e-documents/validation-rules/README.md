# E-Invoice Validation

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/en.mp4" %}

An invoice can move on even when its [validation report](validation-report.md) shows an error. Check [Validation for each document type](validation-per-document-type.md) first. With **Blocking** off, DocBits saves the finding and continues processing the invoice.

## What does DocBits check with the KoSIT rules?

For XRechnung, DocBits reads the XML file. ZUGFeRD and Factur-X invoices usually carry their XML inside a PDF. In that case DocBits also checks the PDF format and how the sender attached the XML. A scanned PDF without embedded invoice XML skips e-invoice validation.

DocBits uses XML schemas and business rules from the [KoSIT configuration for XRechnung](https://github.com/itplr-kosit/validator-configuration-xrechnung). The file format and the profile declared in the invoice determine which rules apply.

| Invoice or setting | What to look for in the report |
| --- | --- |
| XRechnung in UBL or CII | UBL and CII are two XML formats. XRechnung adds German requirements to the European EN 16931 rules. One example is `BR-DE-15` for the buyer reference. |
| ZUGFeRD or Factur-X | Check the profile in the XML. A German XRechnung rule that could stop an XRechnung may appear as a warning for **EN 16931** or **EXTENDED**. |
| Your organisation’s settings | DocBits checks values such as the IBAN and applies your rounding tolerance. The **Your organisation** column shows where you changed a rule’s severity. |

Check **Rule sets** for the version DocBits used for this invoice. If a check could not run, look up the [finding code](validation-findings.md) before approving the invoice. A version you accept in the wizard may still lack a matching rule set.

## Set up validation

Open **Settings → Document Processing → E-Documents → E-Invoice Validation**. Only organisation administrators can change these settings.

1. Enable validation for the document type you need. Leave **Blocking** off for the first test.
2. Choose a [setup profile](validation-setup.md) or answer the [twelve custom questions](validation-questions.md). Before saving, check whether the profile turns on blocking or supplier notifications.
3. In a test environment, try an invoice you know is correct and a copy with an error. Keep [supplier notifications](../notification-routing.md) off during the test. Compare the reports before turning on blocking.

## Example from a supplier invoice

The report shows `BR-CO-26`. Open the finding and select **Show in XML**. Look for the seller’s identifier, legal registration number or VAT ID. If all three are missing, ask the supplier to add one of them to the XML and resend the invoice. A number printed only on the PDF will not satisfy this rule.

If you [reject the document manually](validation-next-step-and-reject.md), DocBits saves your reason on the document. A separate setting controls whether DocBits contacts the supplier during automatic validation.

## Settings and reports



<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207.png" alt="E-Invoice Validation page, tab Rules and policy, with the table Validation for each document type and the Enabled and Blocking switches"><figcaption><p>Validation and blocking per document type.</p></figcaption></figure>

Use **Rules and policy** to change validation settings and **Change log** to trace previous changes. **Data Validation Rules** cover fields that DocBits has already extracted.

| Topic                                                                   | What it does                                                                                                                             | Who                             |
| ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| [Validation setup and accepted versions](validation-setup.md)           | The setup wizard, the accepted XRechnung versions, the accepted profiles and what each severity means.                                   | Organisation administrators     |
| [Rule severities](validation-rule-severities.md)                        | The rule table: change the severity of each rule for your organisation.                                                                  | Organisation administrators     |
| [Validation for each document type](validation-per-document-type.md)    | Turn validation on (**Enabled**) and decide whether a failed check stops the document (**Blocking**). Every change needs a confirmation. | Organisation administrators     |
| [Change log](validation-change-log.md)                                  | Every change of the settings: when, who, which rule, from → to.                                                                          | Organisation administrators     |
| [The error screen for a rejected e-invoice](validation-error-screen.md) | What you see when you upload a wrong XML: the explanation, the faulty line and the next step.                                            | Everyone who processes invoices |
| [Validation report](validation-report.md)                               | What a user sees when an invoice fails: the findings in plain language. It opens from the document, not from this page.                  | Everyone who processes invoices |
| [Next step and reject a document](validation-next-step-and-reject.md)   | What to do after you read the report, downloads of the report, and **Reject document**.                                                  | Everyone who processes invoices |
