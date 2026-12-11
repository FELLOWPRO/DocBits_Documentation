# E-Documents

Under **Settings → Document Processing → E-Documents**, choose how DocBits checks incoming XRechnung, ZUGFeRD and Factur-X invoices.

* [**E-Invoice Validation**](validation-rules/) — choose which e-invoice versions and profiles you accept, and set the severity of each validation rule for your organization.
* [**Validation report**](validation-rules/validation-report.md) — what a user sees when an invoice fails validation: the findings in plain language, the next step, and the option to reject the document.
* [**Validation for each document type**](validation-rules/validation-per-document-type.md) — for administrators: turn validation on and set whether it blocks, per document type, with a change log.
* [**Notification Routing**](notification-routing.md) — shown as **Actions** in the sidebar; decide which findings are passed on to which handler (an automated agent) for follow-up.
* [**Tax Code Mapping**](tax-code-mapping.md) — map e-invoice VAT categories to the tax codes of your ERP before export.

## Enable or disable e-invoice validation

Go to **Settings → Document Processing → Document Types**, select the gear icon (**More Settings**) on the **Invoice** card and open the **E-Invoice Validation** card.

<figure><img src="../../../../.gitbook/assets/einvoice-enable-toggle.png" alt="The E-Invoice Validation toggles on the Invoice document type"><figcaption><p>Turn e-invoice validation on or off per document type, with optional supplier notification</p></figcaption></figure>

* **Validate incoming e-invoices** turns on validation for this document type. Set **Blocking** separately under [Validation for each document type](validation-rules/validation-per-document-type.md).
* **Notify supplier on rejection** appears once you enable validation. Use [Notification Routing](notification-routing.md) to choose which agent handles each finding.

A PDF without embedded invoice XML follows the ordinary PDF process. See [E-Invoice Validation with KoSIT rules](validation-rules/) for the checks that apply to structured invoices.

You can also jump straight here with **Global Quick Search**: press <kbd>Cmd</kbd> + <kbd>K</kbd> (<kbd>Ctrl</kbd> + <kbd>K</kbd> on Windows and Linux) anywhere in DocBits and type _e-invoice_.

<figure><img src="../../../../.gitbook/assets/einvoice-quicksearch.png" alt="Global Quick Search jumping to E-Invoice Validation"><figcaption><p>Type "e-invoice" in Quick Search to jump straight to the toggle.</p></figcaption></figure>

For ERP tax conversion, see [Map e-invoice VAT categories to ERP tax codes](tax-code-mapping.md).
