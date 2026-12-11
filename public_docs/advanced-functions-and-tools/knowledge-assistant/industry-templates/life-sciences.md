# Company Brain for Life Sciences

Audit report AB-2606-5182 still says “valid”. Ask for the expiry date and check the original. It expired on July 3, 2025. Request a current report and ask the quality team to review the discrepancy.

[From chat to a weekly checklist with RAG, wiki, graph and a custom agent – video and three practice files](../README.md)

## Marked valid but already expired?

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-life-sciences/v2/en.mp4" %}

[Watch with English captions](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-life-sciences/v2/en.html) · [Download the video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-life-sciences/v2/en.mp4)

[Create a knowledge base](../set-up-a-knowledge-base.md) · [Set up an agent](../agents.md) · [All nine industry videos](README.md)

{% hint style="info" %}
The examples on this page use **invented demo data**: 30 fictitious documents for this industry. Company names, document numbers and values are made up.
{% endhint %}

## What the template provides

An administrator switches on the template for this industry under **Company Brain** → **Settings** → **Organisation** → **Industry templates**. See [Tasks and where to find them](../tasks-and-where-to-find-them.md#switch-on-an-industry-template-administrator). The card then shows "On · 3 agents · 3 knowledge bases".

**Knowledge bases** (you upload your documents into them):

* Controlled documents (SOP library) (German: Gelenkte Dokumente (SOP-Bibliothek))
* Regulations and guidelines (with status date) (German: Regelwerke und Leitlinien (mit Stand))
* Suppliers, quality agreements and certificates (German: Lieferanten, Qualitätsvereinbarungen und Zertifikate)

**Agents** (you choose one in Chat):

* SOP lookup (German: SOP-Auskunft)
* Regulatory researcher (German: Regulatorik-Rechercheur)
* Weekly certificate and deadline report (German: Wöchentlicher Zertifikats- und Fristenbericht)

The names and descriptions come with the template. They are created in the language of the person who switches it on; the German name is shown in brackets here. The same names appear under **Knowledge Base** and in the agent selection in Chat.

## Example questions from the demo set

| Question | Answer |
| --- | --- |
| Is audit report AB-2606-5182 still valid today (23 November 2026)? | No. It was valid until 3 July 2025, although the document itself says "Status: valid". |
| What is the currently valid audit interval in quality agreement QV-2606-2101? | 33 months according to version 2. Version 1 stated 25 months and is superseded. Both files are listed as sources. |
| Are there contradictory figures for the 0.5 µm particle limit in guideline excerpt LL-2609-9744? | Yes: 342,228 per m³ in the original and 290,560 per m³ in the copy, with both sources. |

You can ask in German, English or French. In our tests the answer followed the language of the question, whatever the language of the document.

## What stays with you

* **Check:** every answer names its source. Open it and read the passage before you act. If something is not in your documents, the assistant says "not in the documents".
* **Control:** the template is off until your administrator switches it on. Switching it off removes the assistants; your documents stay.
* **Separation:** documents and answers are separated per organization.
* **Decision:** the assistant looks things up and compares. Approving, paying and assessing stay with your specialists. It gives no legal advice.

## Not tested with the demo set

Company Brain is a lookup aid. It is **not a validated GxP system** and replaces neither your quality management system nor your deadline register. Every answer is a pointer that you check against the original. Patient data and raw study data do not belong in the knowledge bases. The demo set contains no CAPA or deviation reports, batch records or training records, so we make no statement about them.

How well the assistant works with your documents, such as long contracts, handwriting, stamps or poor copies, only a pilot with your own documents can show. See [What it can and cannot do](../what-it-can-and-cannot-do.md).
