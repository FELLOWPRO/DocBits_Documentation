# Validation setup and accepted versions

This page explains the setup wizard, the accepted XRechnung versions and the accepted ZUGFeRD / Factur-X profiles of the [E-Invoice Validation](./) page (**Settings → Document Processing → E-Documents → E-Invoice Validation**, tab **Rules and policy**). Only organisation administrators can change these settings.

Use these cards to decide **which e-invoices you accept at all** and **how strictly DocBits judges them**. Doing this once, at the start, avoids both extremes: rejecting invoices from suppliers you want to keep, or letting invoices through that your process cannot handle.

## Validation Setup

The **Validation Setup** card shows your current validation profile and its status (for example **Saved** and _B2G — Public sector receiver_). Click **Edit answers** to start the setup wizard. The wizard has two steps: **Setup** and **Review**.

In the step **Setup** you choose one of five quick profiles:

<figure><img src="../../../../../.gitbook/assets/einvoice-wizard-step1-20261207.png" alt="Step 1 Setup of the validation wizard with the five quick profiles"><figcaption><p>Step 1 of the wizard: the five quick profiles.</p></figcaption></figure>

| Quick profile | Business situation | What it sets |
| --- | --- | --- |
| **B2G — Public sector receiver** | You receive XRechnung invoices as a German public-sector body. | Strictest checks, accepts XRechnung versions 2.2 and newer and the XRECHNUNG profile only, blocks invalid invoices and notifies the supplier. |
| **B2B Domestic** (default) | Normal business-to-business invoices in Germany. | Standard (KoSIT default) severities, accepts XRechnung 2.x and newer and the EN 16931-compliant profiles, does not block. |
| **B2B EU Cross-border** | Invoices from suppliers in other EU countries. | Stricter identification and tax checks, relaxed bank checks (non-German IBANs), does not block. |
| **Migration / Testing** | You are starting with e-invoices and want suppliers to adjust without losing invoices. | Every violation is only a warning, nothing is blocked. |
| **Custom** | None of the above fits. | Starts from the B2B Domestic baseline and leads you through detailed questions (document format, banking, tax, identification, behaviour). |

In the step **Review** you see what the validator will enforce after you save: the rule categories, the accepted versions and profiles, and the blocking and notification behaviour. Select **Save & apply** to activate it.

{% hint style="warning" %}
The wizard does more than set severities. It also **replaces the accepted versions and profiles, the blocking setting and the supplier notification setting**, and it **replaces every manual severity change** you made in the [rule table](validation-rule-severities.md). DocBits shows a warning before you save. Note down your manual changes first if you want to restore them. Already saved [validation reports](validation-report.md) do not change.
{% endhint %}

If you are unsure, start with **B2B Domestic** (it blocks nothing) and switch **Blocking** on per document type later, see [Validation for each document type](validation-per-document-type.md).

## Accepted XRechnung versions

The card **Accepted XRechnung versions** lists the XRechnung versions. Each version carries a badge **current**, **deprecated** or **EOL** (end of life), its release date and a note. Tick the versions you accept and select **Save**.

* **Purpose:** keep out versions that your process or your ERP cannot handle, or that are outdated.
* **Effect:** an invoice whose version is not ticked is rejected before any other check, with the finding code `VAL-VERSION-NOT-ALLOWED`. This check applies to the document type Invoice.
* **Matching:** versions are compared by major and minor number (for example 3.0). An XRechnung invoice does not state the patch number, so ticking `3.0.2` also accepts invoices of the 3.0 family.
* **Accept all:** accepts every version and also versions that are added later. It is saved immediately, without **Save**. This is the default if you never configured a policy.
* **At least one entry:** you cannot save an empty selection. If you want to accept everything, use **Accept all**.
* **Preview versions** such as 4.0 Preview are listed, but not ticked. Tick them only for tests with suppliers who already send the new version.
* **Risk:** if you remove a version that a supplier still sends, their invoices are rejected. Check your supplier base before you untick a **current** version.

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

A document that declares a profile outside your selection is rejected with `VAL-PROFILE-NOT-ALLOWED`. Plain XRechnung UBL files are not affected. Select **Accept all** or tick the profiles and select **Save**. Accept the profiles your suppliers actually send and that your process can handle. The profiles marked **not EN 16931** do not contain all the data of the European standard, so documents in these profiles may need manual completion.

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-20261207.png" alt="The Validation Setup card and the card Accepted XRechnung versions with the version checkboxes"><figcaption><p>Accepted XRechnung versions.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-20261207.png" alt="The card Accepted ZUGFeRD / Factur-X profiles with the profile checkboxes"><figcaption><p>Accepted ZUGFeRD and Factur-X profiles.</p></figcaption></figure>

## Severities

Each validation rule has a **severity** that decides what happens when it fires. The same names are shown in the card **What do these severities mean?** on the page:

| Severity | Effect |
| --- | --- |
| **Fatal error** | Stops the validation immediately. No further check runs. Whether the document is blocked also depends on the **Blocking** setting of the document type. |
| **Error** | The document is rejected. Other findings of the same document are still shown, and the supplier is notified if that is switched on. With **Blocking** off for the document type, the document is not stopped. |
| **Warning** | Appears in the validation report, but the document continues through the pipeline normally. |
| **Information** | Recorded for information only. It does not reject or block the document. |

Next: [Rule severities](validation-rule-severities.md) and [Validation for each document type](validation-per-document-type.md).
