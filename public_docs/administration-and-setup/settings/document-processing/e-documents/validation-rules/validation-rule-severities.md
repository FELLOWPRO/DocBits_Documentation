# Rule severities

Every validation rule has a severity. You can change the severity of each rule for your organisation, for example to tolerate a minor formatting issue of a good supplier. This page belongs to [E-Invoice Validation](./). Only organisation administrators can change the severities.

<figure><img src="../../../../../.gitbook/assets/einvoice-severity-legend-20261207.png" alt="The card What do these severities mean followed by the rule table with filters, the reset link and the Severity dropdown per rule"><figcaption><p>The severity explanation and the rule table with a Severity dropdown per rule.</p></figcaption></figure>

## The rule table

The rule table at the bottom of the tab **Rules and policy** lists every validation rule (more than 1,600). Narrow it down with the filters:

| Filter | Use |
| --- | --- |
| **Check level** | The group of checks a rule belongs to, for example _PDF format L0_. |
| **Profile** | The e-invoice profile the rule applies to. |
| **Version** | The standard version the rule applies to. |
| **Search code or field** | Find a rule by its code or by the invoice field it checks. |

Each row shows **Check Level**, **Code**, **Profile**, **Version**, **Field** and the **Severity**. Open the **Details** arrow at the start of the row to read what the rule checks.

## Change a severity

Select a new value in the **Severity** dropdown of the rule. The options are **Fatal error**, **Error**, **Warning** and **Information**. Below the dropdown the table shows the **Default** severity of the rule, so you always see what you would return to.

* **Purpose:** adapt the strictness of single rules to your process and suppliers.
* **Effect:** the change applies to your organisation only, to new checks. For example, lowering a rule from **Error** to **Warning** means a finding of this rule no longer stops the document; it only appears in the validation report. Already saved reports do not change.
* **Minimum level:** some rules cannot go below **Fatal error** or **Error**. The table then shows the hint "Minimum level Fatal error/Error: a lower level would let an unchecked document count as valid." These rules stop the check itself, so a lower level would let a document pass that was not checked.
* **Default:** the severities defined by the standards. Every changed rule is recorded in the [change log](validation-change-log.md).

## Reset

The red link **Reset all rule adjustments (n)** above the table returns every changed rule to its default. `n` is the number of rules you changed. Use it if the settings became confusing. Removed adjustments appear in the [change log](validation-change-log.md) with the action **Override removed**.

{% hint style="warning" %}
Lower a rule only if you are sure that the finding is harmless for your process. The rules come from the official standards. If you lower the severity of a rule, invoices that break the standard are accepted, which can matter if the invoice has to be legally valid, for example for tax purposes.
{% endhint %}

## Meaning of the severities

The meaning of **Fatal error**, **Error**, **Warning** and **Information** is explained on [Validation setup and accepted versions](validation-setup.md#severities) and in the card **What do these severities mean?** on the page. A changed severity also appears in the [validation report](validation-report.md) in the column **Your organisation**.

Note: running the setup wizard again [replaces all manual severity changes](validation-setup.md#validation-setup).
