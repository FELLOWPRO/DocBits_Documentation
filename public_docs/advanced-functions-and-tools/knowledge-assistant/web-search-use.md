# Use web search in the assistant

> Under Settings, Organization, Features you see the status. On means the organization allows the feature. For Off, check the prerequisites. Not yet available means you cannot turn on the feature here at this time. In our test environment, custom models and MCP services were enabled. Web search, external data sources, code environment and channels were not yet available. A visible toggle alone does not prove a usable connection. [Administration](administration.md)

With web search Company Brain can look up **public information on the internet** in addition to your own documents, for example the current address of a company or the current base interest rate. An administrator switches it on per organization. It is **off by default**. This page is for **users**; administrators find the settings under [Switch on and control web search](web-search-admin.md).

{% hint style="warning" %}
Web search is a **best-effort** function. Results are links with a short text snippet from public websites. They are not verified and do not replace a lookup in an official register. Check every value on the page the result points to.
{% endhint %}

{% hint style="info" %}
The examples on this page are generic. We measured the behavior described here on our DocBits Local test installation on 28 November 2026. How reliably web search works with your questions and in your environment is not covered by this page.
{% endhint %}

## What a search looks like

1. You ask a question in **Chat** that needs public information, for example: "What is the registered address of this supplier?"
2. The assistant proposes a search text. Unless your administrator has switched on **Web search without confirmation**, you see the text with the question "This search text will be sent to the web search:" and choose **Send** or **Don't send**. Nothing leaves DocBits until you confirm.
3. The assistant receives the results and answers with the sources it used. Web results are links to public pages.

The screen notes that web search runs in the mode Smart Reasoning and is off in Quick Answer. See [Choose the right agent](choose-the-right-agent.md).

If your administrator has switched on **Web search without confirmation**, a search text that comes from your question is sent without asking. According to the notice on the screen, search texts that the assistant formulated itself are still always confirmed.

## What you can ask

* **Check a supplier:** company name and address of a supplier whom you want to compare with the data on an invoice.
* **Current reference rates:** for example the current base interest rate when you check a default interest clause from your contract.

In both cases the web result is a **hint**. Compare it with the original source before you use it.

## Sources

A result consists of a **link and a short text snippet**, not the text of the page. The assistant names the source it used. Values such as an interest rate or an exchange rate are therefore not always part of the snippet. If a value is missing, the assistant says so; open the linked page and read the value there.

Web results are **unverified web content**. Whether you trust a source is your decision.

## Best-effort limits

* The search goes through DocBits **without a key** and is marked **Best effort**: with automated queries it can be blocked or inaccurate, and then a search returns no result or a poor one.
* A search can return no result, an old result or a wrong one. Pages can block automated queries.
* **At most 3 searches per question.** Rejected searches (**Don't send**) do not count toward the 3, up to 10 rejections.

## What does not work

* Web search is **not a register lookup**. For commercial register, tax number or VAT ID checks, use the official register.
* Web search gives **no legal advice** and makes no approval or payment decision.
* The assistant does not read whole websites; it works with links and short snippets.
* **No long numbers in the search text.** The assistant may not write longer number sequences, such as invoice numbers, account numbers or IBANs, into a search text. Ask without the number, for example only with the company name.

## Messages you may see

| Message | What it means | What to do |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | The switch is off. | Ask your administrator. |
| The search text contains characters or numbers that are not sent for data protection reasons. | The search text contained a long number sequence or other characters. | Ask without the number, for example only with the company name. |
| The web search was not sent because it was not confirmed. | You chose **Don't send** or did not confirm. | Ask again and confirm the search text. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | The search service did not answer or returned nothing. This can happen with best-effort search. | Try again later or look the value up directly on the website. |
| Too many web searches in a short time. | The number of searches is limited. | Wait a moment. |
| Web search is not allowed for this account. | Your account may not use it. | Ask your administrator. |

See also: [Switch on and control web search](web-search-admin.md), [Tasks and where to find them](tasks-and-where-to-find-them.md), [Choose the right agent](choose-the-right-agent.md) and [What it can and cannot do](what-it-can-and-cannot-do.md).
