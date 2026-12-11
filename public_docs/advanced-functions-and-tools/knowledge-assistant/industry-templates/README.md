# Industry templates

**Can we send a technician on Friday?** Two spare parts lists give different lead times. Ask once in chat and open both sources. Purchasing can check the discrepancy with the supplier before the service team promises a date.

[From chat to a weekly checklist with RAG, wiki, graph and a custom agent – video and three practice files](../README.md)

## From one question to a weekly check

1. **Choose the documents.** An administrator can switch on a template under **Company Brain → Settings → Organization → Industry templates**. Each comes with three agents and three empty knowledge bases. For a separate project, [create your own knowledge base](../set-up-a-knowledge-base.md), give it a name and choose **Document-based** under **Advanced**. Add the parts lists, maintenance plans and service reports.
2. **Choose how to find answers.** Search retrieves individual passages. A wiki organizes related topics on linked pages. A separately enabled [knowledge graph](../knowledge-graph.md) can connect a part to a machine across files. Always check the link in the source.
3. **Ask in [chat](../chat-with-sources.md).** After processing, select the knowledge base and ask “Which lead times do the lists give for part ET-2607-2048? Show both sources.” Check the part number and revision in each file.
4. **Save a recurring task.** Connect an [agent](../agents.md) to the knowledge base and give it an instruction such as “Compare lead times by part number. Cite both sources and flag missing information.” Next time, select that agent in chat and enter the new part number.
5. **Schedule a review.** For a weekly list of expiring service agreements, test the paused [automation](../automations.md) against known deadlines. Check its history before enabling the schedule.

## Choose your industry

[Watch the introduction and all nine industry videos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-series/v2/en.html)

{% hint style="info" %}
These examples use fictional documents. The legal and contracts video presents an expected result for an open-ended agreement.
{% endhint %}

<figure><img src="../../../.gitbook/assets/cb-templates-en.png" alt="Industry templates section with nine template cards showing three agents and three knowledge bases each"><figcaption><p>The nine industry templates under Company Brain, Settings, Organisation.</p></figcaption></figure>

| Industry | Typical documents | Video with captions |
| --- | --- | --- |
| [Construction, Buildings and Energy](construction.md) | Construction contracts, change orders, site diaries, energy certificates | [Two penalties for the same day?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-construction/v2/en.html) |
| [Trade and Wholesale](trade.md) | Supply contracts, article records, complaints, supplier certificates | [How can ten cartons leave you 390 units short?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-trade/v2/en.html) |
| [Food and Beverage](food.md) | Supplier certificates, specifications, CCP records, goods receipts | [Which audit score counts, 97.5% or 78.6%?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-food/v2/en.html) |
| [Transport, Customs and Aviation Parts](transport.md) | Consignment notes, customs declarations, release certificates | [Two words on a consignment note](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-transport/v2/en.html) |
| [Mechanical and Plant Engineering](mechanical-engineering.md) | Maintenance plans, spare parts lists, supplier agreements | [Three days or eighteen?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-mechanical-engineering/v2/en.html) |
| [Electrical and Industrial Goods](electrical.md) | Test certificates, warranty terms, service reports | [One heat number, two readings](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-electrical/v2/en.html) |
| [Legal and Contracts](legal-and-contracts.md) | Contracts and amendments, notices, contract templates, policies | [When should a deadline stay blank?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-legal-and-contracts/v2/en.html) |
| [Chemicals](chemicals.md) | Safety data sheets, batch certificates, inspection reports, specifications | [Same batch, almost 50% more water?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-chemicals/v2/en.html) |
| [Life Sciences](life-sciences.md) | Audit reports, quality agreements, guideline excerpts, supplier documents | [Marked valid but already expired?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-life-sciences/v2/en.html) |

## What every template has in common

* **Off until you switch it on.** Only administrators see the **Organisation** tab with **Industry templates**. Switching a template off removes the assistants; knowledge bases and documents stay, and switching it on again creates no duplicates.
* **Check the evidence.** Open the cited passages in the preview. If a source is missing, check that you have included all relevant documents before drawing a conclusion.
* **Your own documents.** Templates come with empty knowledge bases. Nothing is filled in for you.
* **Weekly overview.** One assistant per template can compile what is about to expire. It is off by default and delivers its result into the assistant's history, not by e-mail. See [Tasks and where to find them](../tasks-and-where-to-find-them.md#weekly-overview-automations).

## Plan a pilot

To find out how well a template works for you, load 30 to 50 of your own documents for one process where a missing or wrong record costs money, a deadline or an audit. Ask ten questions whose answers you know, and two about information that does not exist. Then compare how long it takes to get an answer with evidence, and how many answers you confirm after opening the source.
