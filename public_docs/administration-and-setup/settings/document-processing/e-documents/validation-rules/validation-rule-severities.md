# Rule severities

Every validation rule has a severity. You can change the severity of each rule for your organisation. This page belongs to [E-Invoice Validation](./). Only organisation administrators can change the severities.

<figure><img src="../../../../../.gitbook/assets/einvoice-rule-table.png" alt="The full rule table with per-rule severity override"><figcaption><p>The full rule table with per-rule severity override</p></figcaption></figure>

The rule table lists every validation rule. Filter by **Layer** (the check group a rule belongs to), **Profile** (the e-invoice profile) or **Version**, or search by code or field. For each rule you can override the **Severity** from the dropdown to match your organization's policy. For example, downgrading a rule from `ERROR` to `WARNING` means that a finding of this rule no longer stops the document; it only appears in the validation report.

The meaning of **FATAL**, **ERROR**, **WARNING** and **INFO** is explained on [Validation setup and accepted versions](validation-setup.md#accepted-profiles-and-severity-model). A changed severity also appears in the [validation report](validation-report.md) in the column **Your organisation**.

{% hint style="warning" %}
Downgrade a rule only if you are sure that the finding is harmless for your process. The rules come from the official standards. If you lower the severity of a rule, invoices that break the standard are accepted, which can matter if the invoice has to be legally valid, for example for tax purposes.
{% endhint %}

The severities that the standards define are the defaults. The overrides you set apply to your organization only, and every change is recorded in the [change log](validation-change-log.md).
