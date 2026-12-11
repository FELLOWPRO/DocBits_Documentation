# Validation for each document type

Administrators decide for each document type whether DocBits validates incoming e-invoices and whether a failed check blocks the document. Every change is confirmed and written to the [change log](validation-change-log.md).

> Only **organisation administrators** can change these settings.

## The table

Go to **Settings → Document Processing → E-Documents → E-Invoice Validation**. The tab **Rules and policy** starts with the table **Validation for each document type**.

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207.png" alt="The table Validation for each document type with the switches Enabled and Blocking and the accepted versions and profiles of the Invoice row"><figcaption><p>The table with the switches Enabled and Blocking.</p></figcaption></figure>

The table has four columns: **Document Type**, **Enabled**, **Blocking** and **Accepted Versions And Profiles**. Document types are shown with their display names, for example Invoice or Credit Note.

| Switch       | What it does                                                                                                                                                                                                      |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Enabled**  | DocBits validates every incoming e-invoice of this document type and saves a [validation report](validation-report.md).                                                                                           |
| **Blocking** | Once validation is enabled, you can stop processing when an invoice fails a business rule. Warnings alone let the invoice continue. |

Both switches show **On** or **Off**. The column **Accepted Versions And Profiles** shows the accepted XRechnung versions and ZUGFeRD / Factur-X profiles that apply to the document type, as set on [Validation setup and accepted versions](validation-setup.md). If a document type has sub-type settings, the table shows the note "Subtype settings override this policy." next to it.

## Example with a missing buyer reference

An XRechnung has no buyer reference. In this example, `BR-DE-15` counts as an error and all other checks pass.

| Enabled | Blocking | What happens to the invoice |
| --- | --- | --- |
| Off | Off | DocBits skips e-invoice validation. |
| On | Off | The error appears in the report. Processing continues. |
| On | On | Validation stops processing. Open the [error screen](validation-error-screen.md). |

If a subtype behaves differently than expected, check its own settings first. Review the [wizard answers](validation-questions.md) too. In **Log only** mode, validation never blocks an invoice.

## Change a setting

1. Select the switch you want to change.
2. DocBits shows **Confirm validation change** with the document type and the change, for example _Invoice: Blocking → On_, and a line that tells you what happens, for example "New documents of this type are checked.".

<figure><img src="../../../../../.gitbook/assets/einvoice-confirm-dialog-20261207.png" alt="The dialog Confirm validation change for Invoice: Blocking to Off, with the buttons Cancel and Confirm change"><figcaption><p>Every change needs a confirmation</p></figcaption></figure>

3. Read the note: **Already saved reports do not change.** The change applies only to new checks, including when you restart the processing of a document.
4. Select **Confirm change**, or **Cancel** to keep the old setting.

If you do not have the permission, DocBits shows a message that an organisation administrator is required, and nothing changes.

## Related pages

* [E-Invoice Validation](./)
* [Change log](validation-change-log.md)
* [Validation setup and accepted versions](validation-setup.md)
* [Validation report](validation-report.md)
* [Enable or disable e-invoice validation](../#enable-or-disable-e-invoice-validation)
