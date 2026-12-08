# Notification Routing

<figure><img src="../../../../.gitbook/assets/edoc-notification-routing-20261207.png" alt="Notification Routing page with the five notification routes, the collapsed Advanced section and the Available Agents cards"><figcaption><p>Notification Routing: routes, the Advanced section and the available agents.</p></figcaption></figure>

When an incoming e-invoice fails validation, DocBits can notify the supplier about the problem. **Notification Routing** lets you decide which notification agent (an AI Workforce agent that prepares the message) handles which kind of finding, so that, for example, bank-data problems and VAT-ID problems each get a suitable message.

Open it under **Settings** → **Document Processing** → **E-Documents** → **Actions** (the page title is **Notification Routing**). It only takes effect when **Validate incoming e-invoices** is on and **Notify supplier on rejection** is on in the [E-Documents settings](README.md).

Each blocking finding (severity error or fatal) triggers exactly one agent: the one whose finding-code prefix matches most specifically (the longest matching prefix). For example, a finding with the code `BR-DE-15` is handled by the route for **German business rules** (prefix `BR-DE-`). A finding that matches no route goes to the default supplier-notification agent, so organizations that configure nothing keep the standard supplier email.

## Notification Routes

Choose who handles each kind of invoice problem. Anything not listed goes to the default agent:

| Route                          | Code prefix | Findings it covers                                            |
| ------------------------------ | ----------- | ------------------------------------------------------------- |
| **Colombian business rules**   | `BR-CO-`    | Business-rule findings with the prefix `BR-CO-`.              |
| **German business rules**      | `BR-DE-`    | German XRechnung business-rule findings.                      |
| **IBAN / bank-account checks** | `VAL-IBAN-` | Payment-data findings (IBAN checksum, length, country).       |
| **VAT-ID checks**              | `VAL-VAT-`  | VAT/tax-ID format findings.                                   |
| **Everything else**            | `*`         | The default fallback for anything not matched above.          |

For each route, pick the handling agent from the dropdown.

* **Purpose:** the dropdown decides which message the supplier receives for that kind of problem.
* **When to change it:** when a finding family needs a more specific message than the generic one, for example a request for a corrected bank account for IBAN findings.
* **Saving:** a change is saved immediately when you select an agent, and a confirmation message appears. There is no separate Save button.
* **Default:** every route uses the default supplier notification. Choosing **Standard (default agent)** removes the route, so the findings fall back to the default agent.
* **Risk:** if a route points to the wrong agent, suppliers receive a message that does not fit the problem.

## Advanced (custom code rules)

The **Advanced (custom code rules)** section is collapsed by default. Use it when the routes above are too coarse, for example to send one single rule to a specific agent.

1. Expand **Advanced (custom code rules)**.
2. Click **Add custom route**.
3. Under **Apply to which findings?**, choose a rule family or a single rule. Only if you need a code prefix that is not in the list, switch on **Enter a custom prefix (expert)** and type the prefix.
4. Choose the **Agent**.
5. Keep **Enabled** on for the route to take effect. Switch it off to keep the route without using it.
6. Click **Save**.

<figure><img src="../../../../.gitbook/assets/edoc-notification-add-route-20261207.png" alt="The Add route dialog with Apply to which findings, the custom prefix switch, Agent and Enabled"><figcaption><p>The Add route dialog opened from Advanced (custom code rules).</p></figcaption></figure>

A custom route applies to every finding whose code starts with the chosen value. When several routes match, the longest prefix wins, so a single-rule route beats a family route. A trailing `*` is ignored, and the prefix `*` alone matches every finding. Without custom routes the section shows "No custom routes." Custom routes can be deleted again from the list.

{% hint style="warning" %}
Check the assignment before you change it: if a route points to the wrong agent, suppliers receive a message that does not fit the problem.
{% endhint %}

## Available Agents


<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents.png" alt="Available agents registry"><figcaption><p>Read-only registry of AI Workforce agents</p></figcaption></figure>

The **Available Agents** section is a read-only registry of the AI Workforce agents shipped with your deployment. Each card shows the agent description, the technical task name and the finding-code prefixes the agent handles by default:

| Agent                                    | Purpose                                                                                                      | Default prefixes     |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------------------ | -------------------- |
| **Default supplier notification**        | Generic supplier-notification email with rule code, field name and a short rationale; the catch-all agent.   | `*`                  |
| **Banking Bot - IBAN/BIC corrections**   | Template for payment-data findings; asks the supplier for a corrected bank account before the invoice can be paid. | `VAL-IBAN-`    |
| **Tax Bot - VAT/tax-ID corrections**     | Explains the country-specific VAT-ID format and asks the supplier for a fix.                                 | `VAL-VAT-`           |
| **Compliance Bot - KoSIT / B2G**         | Compliance-focused email for KoSIT XRechnung and EN 16931 Schematron rejections; references the specific rule. | `BR-DE-`, `BR-CO-` |
