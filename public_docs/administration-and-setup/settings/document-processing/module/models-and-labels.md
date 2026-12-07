# Models & Labels

### Overview

The **Models & Labels** setting unlocks the **AI Models** area in DocBits. When it is enabled, an extra **AI Models** tab appears on the **Classify & Extract** settings page, where you can manage the custom AI models used to recognize and extract data from your documents.

A **model** here is a custom AI model that your organization uses to recognize and extract data from its own document types, in addition to the built-in models. For the other extraction settings, see [Classification and Extraction](../classification-and-extraction/README.md) and [AI Model](../classification-and-extraction/ai-model.md).

This setting is **disabled by default**.

### What Does It Do?

* **Enabled** — An **AI Models** tab is shown on the Classify & Extract page (Settings → Document Processing → Classify & Extract). From there you can view and manage your organization’s custom models.
* **Disabled** — The AI Models tab is hidden and custom model management is not available.

{% hint style="info" %}
This setting controls access to **custom AI model management**. It is meant for organizations that train or maintain their own extraction models.
{% endhint %}

### How to Use

1. Go to **Settings**.
2. Select **Document Processing**.
3. Select **Module** and open **Document Integration**.
4. Open the **Document Type** section.
5. Find **Models & Labels** and switch the toggle on.
6. The **AI Models** tab then appears on the **Classify & Extract** page (**Settings → Document Processing → Classify & Extract**), where you can manage your custom models.

Only administrators can change module settings.

### When to Use This Feature

* **Custom AI models**: When your organization uses its own trained models for classification or extraction.
* **Advanced setups**: When a team maintains and tunes models as part of document processing.
* **Leave it off** for standard setups that rely only on the built-in models.
