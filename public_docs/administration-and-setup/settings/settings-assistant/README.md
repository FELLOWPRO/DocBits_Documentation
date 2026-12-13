# Settings Assistant

The **Settings Assistant** is a chat panel inside the Settings area. You ask a question in plain language, and it reads the configuration of your organisation, answers, and takes you straight to the right setting. It can also warn you when something in your setup has stopped working and, with your confirmation, change a setting for you. It also finds the matching help page on docs.docbits.com.

It helps most when you know **what** you want ("stop splitting documents on barcodes") but not **where** the setting lives, or when you wonder **why** something does not happen ("Why isn't PO matching active?").

<figure><img src="../../../.gitbook/assets/settings-assistant-panel-open.png" alt="The Settings Assistant panel on the right side of the Settings area, with a greeting for the current page, three example questions and the question field"><figcaption><p>The Settings Assistant on the Company Information page: a greeting for the current page, three example questions and the question field.</p></figcaption></figure>

What you can ask and what it can change is described on [Settings Assistant: What the Chat Can Do](settings-assistant-chat.md).

## Who can use it

* The **organisation administrator** switches the assistant on or off for the whole organisation. It is **off by default**.
* Once it is on, every administrator who can open **Settings** can show or hide the panel for themselves.
* Changes (applying a recommendation, switching off or deleting an import connection, creating a rule) are limited to **organisation administrators**. Other users get the message _Available to administrators only._

## Turn it on

1. Go to **Settings → Organization & Access → Company Information**.
2. Open the **Assistants** section.
3. Turn on **Enable the settings assistant**.

<figure><img src="../../../.gitbook/assets/settings-assistant-org-switch.png" alt="The Assistants section in Company Information with the switches for the settings assistant, the validation assistant and the explainer voice-over"><figcaption><p>The Assistants section. The settings assistant has its own switch; the validation assistant and the explainer voice-over are separate features.</p></figcaption></figure>

A short message confirms **Settings assistant enabled**. While the switch is off, the panel and its button do not appear anywhere.

{% hint style="warning" %}
The **Validation assistant** in the same section is a different feature. It explains blocking fields inside a document and cannot change any setting. Switching one of the two does not affect the other.
{% endhint %}

## Open and close the panel

On every page of the Settings area a small **genie-lamp button** next to the settings search field shows or hides the assistant.

<figure><img src="../../../.gitbook/assets/settings-assistant-in-company-settings.png" alt="The Company Information page in Settings with the settings navigation on the left, the page in the middle and the Settings Assistant panel on the right"><figcaption><p>The assistant sits on the right side of every Settings page. The button to show or hide it is the lamp icon next to <strong>Search Settings</strong> at the top of the navigation.</p></figcaption></figure>

* The panel remembers your choice per user.
* On a wide screen (1280 pixels and more) it sits next to the page, and you can drag its edge to change the width. On a narrow screen it opens as an overlay; **Esc** or a click outside closes it.
* **New chat** (the speech-bubble icon in the header) clears the conversation. The conversation survives a page reload, but not a closed browser tab.

## Ask your first question

1. Open **Settings** and go to the area you want help with. If the panel is hidden, select the lamp button.
2. Click one of the three suggested questions for the current page, or write your own question and press **Enter**. For example: "Where can I change the invoice validation rules?"
3. Read the answer. Use **Open setting** to jump to the setting, or the documentation link for the full procedure.

Mention the setting or the task you want to complete. If an answer has no useful source, make the question more specific or search [DocBits Documentation](https://docs.docbits.com) directly.

## What the assistant knows

* **Your configuration.** It reads the settings of your organisation to answer questions such as "Is email import active for us?". It does not read the contents of your uploaded invoices or other business documents. To search those, use [Fulltext Search](../document-processing/module/fulltext-search.md).
* **The public help pages.** Documentation links point to docs.docbits.com. The documentation search uses the **English** and **German** help pages; when your DocBits interface uses another language, the assistant falls back to English results, and the linked page shows its own language. A newly published page can take a short time to appear in the assistant.

## Troubleshooting

| Problem | Cause and solution |
|---|---|
| There is no lamp button in the Settings area | The organisation switch is off. An organisation administrator turns it on under **Company Information → Assistants**. |
| The section **Assistants** is missing in Company Information | Only organisation administrators see it. |
| The panel says **The assistant is being set up** | The feature is not yet available in your environment. |
| The panel is there, but answers say _Available to administrators only._ | Your account is not an organisation administrator. |

## Related pages

* [Settings Assistant: What the Chat Can Do](settings-assistant-chat.md)
* [Company Information](../global-settings/company-information/README.md)

**Why is the light bulb missing?** · [Connections and access](../../../practice/50-cases.md#set-4)
