# Company Brain for Electrical and Industrial Goods

Two certificates refer to heat SZ-2609-7050. Ask the agent to compare the tensile strength readings and open both sources. The readings are 399 and 625 N/mm². Ask the supplier to reconcile them before sending the certificate to the customer.

[From chat to a weekly checklist with RAG, wiki, graph and a custom agent – video and three practice files](../README.md)

## One heat number, two readings

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-electrical/v2/en.mp4" %}

[Watch with English captions](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-electrical/v2/en.html) · [Download the video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-electrical/v2/en.mp4)

[Create a knowledge base](../set-up-a-knowledge-base.md) · [Set up an agent](../agents.md) · [All nine industry videos](README.md)

{% hint style="info" %}
The examples on this page use **invented demo data**: 30 fictitious documents for this industry. Company names, document numbers and values are made up.
{% endhint %}

## What the template provides

An administrator switches on the template for this industry under **Company Brain** → **Settings** → **Organisation** → **Industry templates**. See [Tasks and where to find them](../tasks-and-where-to-find-them.md#switch-on-an-industry-template-administrator). The card then shows "On · 3 agents · 3 knowledge bases".

**Knowledge bases** (you upload your documents into them):

* Product documentation and conformity (German: Produktdokumentation und Konformität)
* Suppliers and certificates (German: Lieferanten und Zeugnisse)
* Service, spare parts and warranty (German: Service, Ersatzteile und Gewährleistung)

**Agents** (you choose one in Chat):

* Conformity assistant (German: Konformitäts-Assistent)
* Invoice checker for industrial goods (German: Rechnungsprüfer Industriegüter)
* Weekly report: expiring certificates, declarations and contracts (German: Wochenbericht: ablaufende Zeugnisse, Erklärungen und Verträge)

The names and descriptions come with the template. They are created in the language of the person who switches it on; the German name is shown in brackets here. The same names appear under **Knowledge Base** and in the agent selection in Chat.

## Example questions from the demo set

| Question | Answer |
| --- | --- |
| Are there contradictory figures for the tensile strength of heat SZ-2609-7050? | Yes: 399 N/mm² in the original test certificate and 625 N/mm² in the copy. Both files are named. |
| Is warranty GB-2610-4566 still valid today (23 November 2026)? | No. The terms say "valid until 07.02.2025", although the document carries the note "status: valid". |
| Which labour time currently applies to service report SB-2611-4115? | 2.6 hours from version 2. The 9.1 hours from version 1 no longer apply. |

You can ask in German, English or French. In our tests the answer followed the language of the question, whatever the language of the document.

## What stays with you

* **Check:** every answer names its source. Open it and read the passage before you act. If something is not in your documents, the assistant says "not in the documents".
* **Control:** the template is off until your administrator switches it on. Switching it off removes the assistants; your documents stay.
* **Separation:** documents and answers are separated per organization.
* **Decision:** the assistant looks things up and compares. Approving, paying and assessing stay with your specialists. It gives no legal advice.

## Not tested with the demo set

Matching an invoice against an order is not shown with the demo set. The assistant does not release conformity and does not assess standards; release and payment stay with you.

How well the assistant works with your documents, such as long contracts, handwriting, stamps or poor copies, only a pilot with your own documents can show. See [What it can and cannot do](../what-it-can-and-cannot-do.md).
