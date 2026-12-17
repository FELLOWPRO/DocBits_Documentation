# Validation setup and accepted versions

This page explains the setup wizard, the accepted XRechnung versions and the accepted ZUGFeRD / Factur-X profiles of the [E-Invoice Validation](./) page (**Settings → Document Processing → E-Documents → E-Invoice Validation**, tab **Rules and policy**). Only organisation administrators can change these settings.

If the quick profiles do not fit your process, review the [twelve custom setup questions](validation-questions.md).

## Validation Setup

The **Validation Setup** card shows your current validation profile and its status (for example **Saved** and _B2G — Public sector receiver_). Click **Edit answers** to start the setup wizard. The wizard has two steps: **Setup** and **Review**.

In the step **Setup** you choose one of five quick profiles:

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207.png" alt="Step 1 Setup of the validation wizard with the five quick profiles"><figcaption><p>Step 1 of the wizard: the five quick profiles.</p></figcaption></figure>

| Quick profile | Business situation | What it sets |
| --- | --- | --- |
| **B2G — Public sector receiver** | You receive XRechnung invoices as a public body. | XRechnung 2.2, 2.3 and 3.0, XRECHNUNG profile only. Blocking and supplier notifications are on. |
| **B2B Domestic** (default) | You receive invoices from businesses in Germany. | XRechnung 2.0 through 2.3 and 3.0, BASIC, EN 16931, EXTENDED and XRECHNUNG profiles. Blocking is off. |
| **B2B EU Cross-border** | Invoices from suppliers in other EU countries. | Stricter identification and tax checks, relaxed bank checks (non-German IBANs), does not block. |
| **Migration / Testing** | You want to review the first invoices from your suppliers. | Invoices continue through processing. Review the findings even if no document stopped. |
| **Custom** | None of the above fits. | Starts from the B2B Domestic baseline and leads you through detailed questions (document format, banking, tax, identification, behaviour). |

In the step **Review** you see what the validator will enforce after you save: the rule categories, the accepted versions and profiles, and the blocking and notification behaviour. Select **Save & apply** to activate it.

{% hint style="warning" %}
**Save & apply** also updates accepted versions and profiles, blocking and supplier notifications. The wizard keeps your manual [rule severities](validation-rule-severities.md). Existing [reports](validation-report.md) stay as they were.
{% endhint %}

If you are unsure, start with **B2B Domestic** (it blocks nothing) and switch **Blocking** on per document type later, see [Validation for each document type](validation-per-document-type.md).

## Accepted XRechnung versions

The card **Accepted XRechnung versions** lists the XRechnung versions. Each version carries a badge **current**, **deprecated** or **EOL** (end of life), its release date and a note. Tick the versions you accept and select **Save**.

* **Purpose:** keep out versions that your process or your ERP cannot handle, or that are outdated.
* An excluded version triggers `VAL-VERSION-NOT-ALLOWED`. Validation ends before the schema check.
* DocBits matches major and minor numbers. Selecting `3.0.2` also covers the `3.0` family.
* **Accept all:** accepts every version and also versions that are added later. It is saved immediately, without **Save**. This is the default if you have never configured a policy.
* **At least one entry:** you cannot save an empty selection. If you want to accept everything, use **Accept all**.
* Use **4.0 Preview** only for testing. If you see `VAL-VERSION-NO-BUNDLE`, the schema and business rule checks did not run for that version. See [finding codes](validation-findings.md).

## Accepted ZUGFeRD / Factur-X profiles

The card **Accepted ZUGFeRD / Factur-X profiles** works like the versions card. The profiles describe how much data an invoice contains, from minimal to extended:

| Profile | Meaning |
| --- | --- |
| **MINIMUM** | Only the basic header data. Badge **not EN 16931**. |
| **BASIC WL** | Header data without invoice lines. Badge **not EN 16931**. |
| **BASIC** | Header data and invoice lines. |
| **EN 16931 / COMFORT** | Full European standard. |
| **EXTENDED** | Standard plus extensions. |
| **XRECHNUNG (CIUS)** | The German public-sector variant. |

Select the profiles you need and choose **Save**, or use **Accept all**. An excluded profile triggers `VAL-PROFILE-NOT-ALLOWED`. This selection does not affect plain XRechnung UBL files.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207.png" alt="The Validation Setup card and the card Accepted XRechnung versions with the version checkboxes"><figcaption><p>Accepted XRechnung versions.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207.png" alt="The card Accepted ZUGFeRD / Factur-X profiles with the profile checkboxes"><figcaption><p>Accepted ZUGFeRD and Factur-X profiles.</p></figcaption></figure>

## Severities

Each validation rule has a **severity** that decides what happens when it fires. The same names are shown in the card **What do these severities mean?** on the page:

| Severity | Effect |
| --- | --- |
| **Fatal error** | Stops the validation immediately. No further check runs. Whether the document is blocked also depends on the **Blocking** setting of the document type. |
| **Error** | Further findings may follow. [Blocking](validation-per-document-type.md) controls whether processing stops. [Supplier notifications](../notification-routing.md) have a separate switch. |
| **Warning** | Appears in the validation report, but the document continues through the pipeline normally. |
| **Information** | Recorded for information only. It does not reject or block the document. |

Next: [Rule severities](validation-rule-severities.md) and [Validation for each document type](validation-per-document-type.md).
