# Validation setup and accepted versions

This page explains the setup wizard, the accepted XRechnung versions and the accepted profiles of the [E-Invoice Validation](./) page. Only organisation administrators can change these settings.

## Validation Setup

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-en-20261104.png" alt="Accepted XRechnung versions"><figcaption><p>Accepted XRechnung versions.</p></figcaption></figure>

The **Validation Setup** card shows your current validation profile: the result of the setup wizard, for example _B2G — Public Sector Receiver_ (invoices from suppliers to public authorities). Click **Edit answers** to run the wizard again. The wizard asks about your situation, for example whether you receive invoices as a public-sector or a business customer, and from the answers it sets the standard that your invoices are validated against.

## Accepted XRechnung versions

The **Accepted XRechnung versions** list shows every XRechnung version. Tick the versions you accept. An invoice whose version is not ticked is rejected before any other check, with the finding code `VAL-VERSION-NOT-ALLOWED`. If no version is ticked, the filter is off and every version is accepted. Each version is tagged **current**, **deprecated** or **EOL** together with its release date.

## Accepted profiles

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-en-20261104.png" alt="Accepted ZUGFeRD and Factur-X profiles"><figcaption><p>Accepted ZUGFeRD and Factur-X profiles.</p></figcaption></figure>

Choose which **profiles** you accept (BASIC WL, BASIC, EN 16931 / COMFORT, EXTENDED, XRECHNUNG (CIUS)) using **Accept all** / **Clear**, then **Save**.

Profiles describe how much data an e-invoice contains, from minimal (BASIC WL) to extended (EXTENDED). Accept the profiles that your suppliers actually send and that your process can handle, and clear the others.

## Severities

Each validation rule has a **severity** that decides what happens when it fires:

| Severity    | Effect                                                                                                                          |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------- |
| **FATAL** | The error is so serious that further checks are not possible, so DocBits stops the current validation stage. Whether validation blocks document processing also depends on the document type’s **Blocking** setting. |
| **ERROR** | A validation error. With **Blocking** enabled, the document receives status **Error**. This is separate from manually selecting **Reject document**. |
| **WARNING** | Surfaces in the validation report, but the document proceeds through the pipeline normally.                                     |
| **INFO** | An information message in the validation report. It does not block the document. |

### What the wizard changes

The **Validation Setup** card opens the same wizard with **Edit answers**. The wizard **replaces the whole set of rule severity changes** of your organization, including every override you made on the [rule table](validation-rule-severities.md). DocBits warns you before you save. Check the **Review and apply** step carefully, and note your overrides first if you want to restore them.

Next: [Rule severities](validation-rule-severities.md) and [Validation for each document type](validation-per-document-type.md).
