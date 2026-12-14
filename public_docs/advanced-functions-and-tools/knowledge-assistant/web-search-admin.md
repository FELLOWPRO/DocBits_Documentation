# Switch on and control web search

> Under Settings, Organization, Features you see the status. On means the organization allows the feature. For Off, check the prerequisites. Not yet available means you cannot turn on the feature here at this time. In our test environment, custom models and MCP services were enabled. Web search, external data sources, code environment and channels were not yet available. A visible toggle alone does not prove a usable connection. [Administration](administration.md)

With web search Company Brain can look up **public information on the internet**. You switch it on **per organization** as an administrator. It is **off by default**. Your users find how to ask and read results under [Use web search in the assistant](web-search-use.md).

{% hint style="warning" %}
Web search is a **best-effort** function. Results are links with a short text snippet from public websites. They are not verified and do not replace a lookup in an official register.
{% endhint %}

{% hint style="info" %}
We measured the behavior described here on our DocBits Local test installation on 28 November 2026. How reliably web search works in your environment is not covered by this page.
{% endhint %}

## Switch on web search

1. Open **Company Brain** → **Settings** and choose the **Organisation** tab. Only administrators see this tab.
2. Scroll to **Functions**.
3. Switch on **Web search**.

The setting applies to the whole organization. If web search is off, the assistant tells the user that an administrator can switch it on under **Functions**.

The notice on the screen says: "The assistant may search the internet. Search queries leave DocBits." Only switch web search on if this is allowed in your company.

## Search without confirmation

Under **Functions** there is a second switch, **Web search without confirmation**. It needs web search to be on and is off by default.

* **Off (default):** before every search the assistant shows the user the search text and asks for confirmation (**Send** or **Don't send**). Nothing leaves DocBits until the user confirms.
* **On:** a search text that comes from the user's question is sent without asking. According to the notice on the screen, search texts that the assistant formulated itself are still always confirmed.

## Data protection

* **No long numbers in the search text.** The assistant may not write longer number sequences, such as invoice numbers, account numbers or IBANs, into a search text. The search text is checked before it is sent. If it contains characters or numbers that are not sent for data protection reasons, the search is not sent and the user sees a message.
* **Search texts are not logged.**
* **Web results are unverified web content** with a source. The assistant names the source; the user decides whether to trust it.

## Provider and best effort

By default, web search runs **through DocBits**. You do not need a key or an account with a search provider.

* The search goes through DocBits **without a key**. It is marked **Best effort**: with automated queries it can be blocked or inaccurate, and then a search returns no result or a poor one.
* A result consists of a **link and a short text snippet**, not the text of the page.
* The provider cannot be changed on screen. The use of your own search provider with your own key is **planned**, but **not yet available** in the interface.

## Limits

* **At most 3 searches per question.** Rejected searches (**Don't send**) do not count toward the 3, up to 10 rejections.
* Web search runs in the mode Smart Reasoning and is off in Quick Answer. See [Choose the right agent](choose-the-right-agent.md).
* Web search is **not a register lookup** and gives **no legal advice**.

## Messages your users may see

| Message | What it means | What you can do |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | The switch is off. | Switch on **Web search** under **Functions**, if your company allows it. |
| The search text contains characters or numbers that are not sent for data protection reasons. | The search text contained a long number sequence or other characters. | The user should ask without the number. |
| The web search was not sent because it was not confirmed. | The user chose **Don't send** or did not confirm. | Nothing; the user asks again. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | The search service did not answer or returned nothing. This can happen with best-effort search. | The user tries again later. |
| Too many web searches in a short time. | The number of searches is limited. | The user waits a moment. |
| Web search is not allowed for this account. | The account may not use it. | Check the account's permissions. |

See also: [Use web search in the assistant](web-search-use.md), [Tasks and where to find them](tasks-and-where-to-find-them.md) and [What it can and cannot do](what-it-can-and-cannot-do.md).
