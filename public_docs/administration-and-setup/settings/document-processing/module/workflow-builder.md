# Workflow Builder

### Overview

The **Workflow Builder** setting activates **DocFlow** for your organization. DocFlow is the workflow engine that automates what happens to your documents — routing, approval steps, conditions and follow-up actions. When this setting is enabled, the DocFlow workflow designer becomes available and documents start flowing through the workflows you build.

This is a **subscription-based** feature and is **disabled by default**.

### What Does It Do?

Turning the toggle on does not just flip a switch — it starts a **DocFlow subscription**. A dialog appears where you choose your DocFlow plan (DocFlow Standard, and optionally DocFlow Advanced). The setting is only activated after the subscription is confirmed.

* **Enabled** — DocFlow is activated for the organization. Documents are routed through your workflows and the Workflow Builder designer is available to create and edit them.
* **Disabled** — DocFlow is switched off and the related subscription is cancelled. Documents no longer run through workflows.

{% hint style="info" %}
**Workflow Builder is the master switch that turns DocFlow on or off for the whole organization.** Because it manages a subscription, enabling it opens a plan-selection dialog, and disabling it cancels the active DocFlow subscription.
{% endhint %}

### Standard and Advanced

DocFlow offers two workflow types, which are licensed separately (the plan dialog lists the available subscriptions):

| Plan | Workflow type | Suited for |
| --- | --- | --- |
| **DocFlow Standard** | Standard Workflow: a linear rule of **When** (trigger), **And** (conditions) and **Then** (actions). | Straightforward automations such as routing or notifying. |
| **DocFlow Advanced** | Advanced Workflow: explicit connections, so success, a false condition and an error can follow different routes. | Processes with alternative paths. |

See [Workflow](../../../workflow/README.md) for the designers. For the price and the contract terms of a plan, check the plan dialog and your subscription terms.

### How to Use

1. Go to **Settings**.
2. Select **Document Processing**.
3. Select **Module** and open **Document Integration**.
4. Open the **Document Type** section.
5. Find **Workflow Builder** and switch the toggle on.
6. In the dialog, choose your DocFlow plan (Standard, optionally Advanced) and confirm. DocFlow is activated once the subscription is created.
7. Afterwards, design your document workflows in DocFlow — see the [Workflow](../../../workflow/README.md) section for how to build them.

### Before you switch it off

Switching the toggle off cancels the DocFlow subscription and stops workflows for the whole organization. Documents that are currently waiting for a workflow step (for example an approval) are no longer handled by that workflow, so clear or reassign them first. Check which workflows are active before you switch it off, and agree on the change with the people who rely on them.

### When to Use This Feature

* **Automated document processes**: When documents need to move through defined steps such as review, approval or routing.
* **Team workflows**: When several people or roles are involved in handling a document.
* **Leave it off** if your organization does not use DocFlow / document workflows (turning it off also cancels the DocFlow subscription).
