# Company Brain for Transport, Customs and Aviation Parts

The carrier asks when someone noticed the damage. Ask for the remark on shipment CMR-2602-1062. Open the consignment note and find “pallet tipped”. The entry documents the damage. Responsibility is still open.

[From chat to a weekly checklist with RAG, wiki, graph and a custom agent – video and three practice files](../README.md)

## Two words on a consignment note

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-transport/v2/en.mp4" %}

[Watch with English captions](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-transport/v2/en.html) · [Download the video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-transport/v2/en.mp4)

[Create a knowledge base](../set-up-a-knowledge-base.md) · [Set up an agent](../agents.md) · [All nine industry videos](README.md)

## More examples from the demo documents

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4" %}

_Demo with invented data · English · 1:32 min · Full HD_

[Video with subtitles](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.html) · [Download video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/transport/v2/en.mp4)

{% hint style="info" %}
The examples on this page use **invented demo data**: 30 fictitious documents for this industry. Company names, document numbers and values are made up.
{% endhint %}

## What the template provides

An administrator switches on the template for this industry under **Company Brain** → **Settings** → **Organisation** → **Industry templates**. See [Tasks and where to find them](../tasks-and-where-to-find-them.md#switch-on-an-industry-template-administrator). The card then shows "On · 3 agents · 3 knowledge bases".

**Knowledge bases** (you upload your documents into them):

* Freight contracts and damage claims (German: Frachtverträge und Schadensfälle)
* Customs and dangerous goods (German: Zoll und Gefahrgut)
* Aviation: parts and releases (German: Luftfahrt: Teile und Freigaben)

**Agents** (you choose one in Chat):

* Freight damage assistant CMR (German: Frachtschaden-Assistent CMR)
* Evidence watch (German: Nachweis-Wächter)
* Parts provenance checker (German: Teile-Herkunftsprüfer)

The names and descriptions come with the template. They are created in the language of the person who switches it on; the German name is shown in brackets here. The same names appear under **Knowledge Base** and in the agent selection in Chat.

## Example questions from the demo set

| Question | Answer |
| --- | --- |
| Which vehicle plate and damage remark are recorded for shipment CMR-2602-1062? | Vehicle plate XX-NR 4471, damage remark "pallet tipped", with the consignment note as source. |
| Are there contradictory statements on the gross mass of customs declaration ZA-2609-9833? | Yes: 17,478 kg in the original and 8,194 kg in the copy. The assistant names both files and says that they contradict each other. |
| Is release certificate PN-2607-5726 still valid today (23 November 2026)? | The document says valid until 8 June 2025. The assistant states the date, points out the conflict with the status and leaves the decision to you. |

You can ask in German, English or French. In our tests the answer followed the language of the question, whatever the language of the document.

## What stays with you

* **Check:** every answer names its source. Open it and read the passage before you act. If something is not in your documents, the assistant says "not in the documents".
* **Control:** the template is off until your administrator switches it on. Switching it off removes the assistants; your documents stay.
* **Separation:** documents and answers are separated per organization.
* **Decision:** the assistant looks things up and compares. Approving, paying and assessing stay with your specialists. It gives no legal advice.

## Not tested with the demo set

Drafting a damage claim letter and the comparison of order, delivery note and release certificate for parts were not tested with the demo set. The assistant gives no legal advice, accepts no liability and releases no part.

How well the assistant works with your documents, such as long contracts, handwriting, stamps or poor copies, only a pilot with your own documents can show. See [What it can and cannot do](../what-it-can-and-cannot-do.md).
