# E-Documents

DocBits validates incoming electronic invoices (e-invoices) against the official standards — **XRechnung**, **ZUGFeRD** and **Factur-X** — and routes any problems it finds to the right handler. These standards describe the structured data inside an invoice file, so that the invoice can be processed without manual re-entry. The **E-Documents** settings group (**Settings → Document Processing → E-Documents**) has these pages:

* [**E-Invoice Validation**](validation-rules/) — choose which e-invoice versions and profiles you accept, and set the severity of each validation rule for your organization.
* [**Validation report**](validation-rules/validation-report.md) — what a user sees when an invoice fails validation: the findings in plain language, the next step, and the option to reject the document.
* [**Validation for each document type**](validation-rules/validation-per-document-type.md) — for administrators: turn validation on and set whether it blocks, per document type, with a change log.
* [**Notification Routing**](notification-routing.md) — shown as **Actions** in the sidebar; decide which findings are passed on to which handler (an automated agent) for follow-up.
* [**Tax Code Mapping**](tax-code-mapping.md) — map e-invoice VAT categories to the tax codes of your ERP before export.

Together they let you decide **what counts as a problem** on an incoming e-invoice and **who deals with it**.

## Enable or disable e-invoice validation

The E-Documents pages only take effect once **e-invoice validation is switched on for the document type**. The master switch lives on the document type itself.

Go to **Settings → Document Processing → Document Types**, select the gear icon (**More Settings**) on the **Invoice** card and open the **E-Invoice Validation** card.

<figure><img src="../../../../.gitbook/assets/einvoice-enable-toggle.png" alt="The E-Invoice Validation toggles on the Invoice document type"><figcaption><p>Turn e-invoice validation on or off per document type, with optional supplier notification</p></figcaption></figure>

* **Validate incoming e-invoices** — the master switch. When **on**, every uploaded invoice is checked against the official XRechnung rules (the KoSIT rule set), the PDF/A-3 format requirements of the embedded invoice file, and checks of IBAN and VAT number, using the severities you set on the [Validation Rules](validation-rules/) page. Invalid invoices are blocked. When **off**, invoices skip e-invoice validation entirely and the E-Invoice Validation and Notification Routing pages have no effect.
* **Notify supplier on rejection** — appears once validation is enabled. When **on**, a rejected invoice triggers an email to the supplier listing the missing or incorrect fields so they can reissue it. Who receives and handles each finding is configured on the [Notification Routing](notification-routing.md) page.

> The switch described here is available for the **Invoice** document type. The table [Validation for each document type](validation-rules/validation-per-document-type.md) on the E-Invoice Validation page shows the validation status per document type and lets administrators also decide whether a failed check blocks the document.

You can also jump straight here with **Global Quick Search**: press <kbd>Cmd</kbd> + <kbd>K</kbd> (<kbd>Ctrl</kbd> + <kbd>K</kbd> on Windows and Linux) anywhere in DocBits and type _e-invoice_.

<figure><img src="../../../../.gitbook/assets/einvoice-quicksearch.png" alt="Global Quick Search jumping to E-Invoice Validation"><figcaption><p>Type "e-invoice" in Quick Search to jump straight to the toggle.</p></figcaption></figure>

For ERP tax conversion, see [Map e-invoice VAT categories to ERP tax codes](tax-code-mapping.md).
