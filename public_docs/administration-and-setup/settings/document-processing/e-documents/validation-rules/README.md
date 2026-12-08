# E-Invoice Validation

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/en.mp4" %}

The **E-Invoice Validation** page controls how DocBits validates incoming e-invoices, so that invoices that break the standard do not reach your booking process unnoticed. It is based on the official **KoSIT XRechnung + ZUGFeRD** rule set plus additional DocBits checks, and lets you adjust the severity of each rule for your organization. Open it under **Settings → Document Processing → E-Documents → E-Invoice Validation** (earlier called _Validation Rules_). The sidebar group **E-Documents** also contains **Actions** and **Tax Code Mapping**.

The page has two tabs: **Rules and policy** (all settings) and **Change log** (who changed what). Only organisation administrators change these settings.

> This page is for **e-invoices** (XRechnung, ZUGFeRD, Factur-X). It is not the same as **Data Validation Rules**, which check extracted document fields.

## What is on this page

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207.png" alt="E-Invoice Validation page, tab Rules and policy, with the table Validation for each document type and the Enabled and Blocking switches"><figcaption><p>Validation and blocking per document type.</p></figcaption></figure>

The tab **Rules and policy** contains, from top to bottom: the table **Validation for each document type**, the card **Validation Setup**, the cards **Accepted XRechnung versions** and **Accepted ZUGFeRD / Factur-X profiles**, the explanation **What do these severities mean?**, and the rule table with all rules.

| Topic                                                                   | What it does                                                                                                                             | Who                             |
| ----------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- |
| [Validation setup and accepted versions](validation-setup.md)           | The setup wizard, the accepted XRechnung versions, the accepted profiles and what each severity means.                                   | Organisation administrators     |
| [Rule severities](validation-rule-severities.md)                        | The rule table: change the severity of each rule for your organisation.                                                                  | Organisation administrators     |
| [Validation for each document type](validation-per-document-type.md)    | Turn validation on (**Enabled**) and decide whether a failed check stops the document (**Blocking**). Every change needs a confirmation. | Organisation administrators     |
| [Change log](validation-change-log.md)                                  | Every change of the settings: when, who, which rule, from → to.                                                                          | Organisation administrators     |
| [The error screen for a rejected e-invoice](validation-error-screen.md) | What you see when you upload a wrong XML: the explanation, the faulty line and the next step.                                            | Everyone who processes invoices |
| [Validation report](validation-report.md)                               | What a user sees when an invoice fails: the findings in plain language. It opens from the document, not from this page.                  | Everyone who processes invoices |
| [Next step and reject a document](validation-next-step-and-reject.md)   | What to do after you read the report, downloads of the report, and **Reject document**.                                                  | Everyone who processes invoices |
