# Notification Routing

<figure><img src="../../../../.gitbook/assets/einvoice-notification-routing.png" alt="Notification routes"><figcaption><p>Mapping validation findings to agents</p></figcaption></figure>

When an incoming e-invoice fails validation, DocBits can notify the supplier about the problem. **Notification Routing** lets you decide which notification agent (an AI Workforce agent that prepares the message) handles which kind of finding, so that, for example, bank-data problems and VAT-ID problems each get a suitable message.

Open it under **Settings** → **Document Processing** → **E-Documents** → **Notification Routing**. It only takes effect when **Validate incoming e-invoices** is on in the [E-Documents settings](README.md).

Each blocking finding triggers exactly one agent: the one whose finding-code prefix matches most specifically (the longest matching prefix). For example, a finding code that starts with a German business-rule prefix is handled by the route for **German business rules**. A finding that matches no route goes to the default supplier-notification agent.

## Notification Routes

Choose who handles each kind of invoice problem. Anything not listed goes to the default agent:

| Route                          | Findings it covers                                      |
| ------------------------------ | ------------------------------------------------------- |
| **Colombian business rules**   | Colombia-specific business-rule findings.               |
| **German business rules**      | Germany-specific business-rule findings.                |
| **IBAN / bank-account checks** | Payment-data findings (IBAN checksum, length, country). |
| **VAT-ID checks**              | VAT/tax-ID format findings.                             |
| **Everything else**            | The default fallback for anything not matched above.    |

For each route, pick the handling agent from the dropdown. **Advanced (custom code rules)** lets you route by an exact finding code when you need finer control than the routes above.

{% hint style="warning" %}
Check the assignment before you change it: if a route points to the wrong agent, suppliers receive a message that does not fit the problem.
{% endhint %}

## Available Agents

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents.png" alt="Available agents registry"><figcaption><p>Read-only registry of AI Workforce agents</p></figcaption></figure>

The **Available Agents** section is a read-only registry of the AI Workforce agents shipped with your deployment, for example:

| Agent                             | Purpose                                                                                 |
| --------------------------------- | --------------------------------------------------------------------------------------- |
| **Default supplier notification** | Generic supplier-notification email; the catch-all when no more specific agent matches. |
| **Banking Bot**                   | Specialised template for payment-data findings (IBAN/BIC corrections).                  |
| **Tax Bot**                       | VAT/tax-ID specific supplier notification.                                              |
| **Compliance Bot**                | Notification agent for compliance-related findings.                                     |

Each agent also shows the finding-code prefixes it handles by default.
