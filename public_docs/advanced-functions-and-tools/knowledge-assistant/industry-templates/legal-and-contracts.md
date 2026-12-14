# Company Brain for Legal and Contracts

## Exercise for lawyers

[Download exercise package · twelve fictitious PDFs in four folders](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/Company-Brain-12-en.zip)

Prepare the call back with the client. Open folder 04 with three fictitious files. A is the demand letter, B is the offer from Studio Westbogen and C is an internal telephone memo.

Start a new chat in Company Brain. Click on the paper clip and select the three PDFs. Compare the file names with the image and ask this question.

> Which amount comes from the opposing party in FL-2026-017? Separate the demand, the offer with reservation, and the internal position. State the amount and file for each line. Use only the three PDFs. Answer briefly.

<figure><img src="../../../.gitbook/assets/cb-course-law-en.png" alt="Open the question with the corresponding sample files and check the locations found."><figcaption><p>Open the question with the corresponding sample files and check the locations found.</p></figcaption></figure>

Check each original. A states 12,000 euros. Studio Westbogen offers 8,500 euros in B, subject to the written approval of management. This is still missing. The 9,500 euros in C were only discussed internally.

In the call memo, write down which approval is missing. Separate this from the client's still-outstanding approval. The internal negotiation figure stays in the file.

As a counter-check, open a new chat with only A and C. Ask about the opposing party's offer. Without B, the internal figure must not appear as a substantiated offer.

For recurring reviews, separate knowledge bases by mandate and read permissions. For each statement, the agent should name the party, date, amount, reservation and source. Test the task manually first. Then have open approvals compiled. Deadline monitoring, legal assessment and dispatch remain with the firm.

[Back to the exercise package and the step sequence](../knowledge-transfer.md)

Test the deadline agent with the fictional consulting agreement BV-2026-061. The term is open-ended, so the expected answer contains no end date. Check the original clause and any amendments. The film walks through the expected result. A full test of the template is still outstanding.

[From chat to a weekly checklist with RAG, wiki, graph and a custom agent – video and three practice files](../README.md)

## When should a deadline stay blank?

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-legal-and-contracts/v2/en.mp4" %}

[Watch with English captions](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-legal-and-contracts/v2/en.html) · [Download the video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/industry-legal-and-contracts/v2/en.mp4)

[Create a knowledge base](../set-up-a-knowledge-base.md) · [Set up an agent](../agents.md) · [All nine industry videos](README.md)

{% hint style="info" %}
The examples on this page use **invented demo data**: ten fictitious contracts. Company names, contract numbers and dates are made up.
{% endhint %}

## What the template provides

An administrator switches on the template under **Company Brain** → **Settings** → **Organisation** → **Industry templates**. See [Administration](../administration.md). The card then shows "On · 3 agents · 3 knowledge bases".

**Knowledge bases** (you upload your documents into them):

* Contracts and amendments (German: Verträge und Nachträge): signed or approved contracts. Upload only final versions, no drafts. This knowledge base builds the knowledge graph with contract parties, term and notice period.
* Notices and correspondence (German: Kündigungen und Schriftverkehr): notices, reminders and letters about contracts. Put the contract number, date and sender in the file name or the first line.
* Contract templates and policies (German: Vertragsmuster und Richtlinien): templates, clause modules and internal policies, with a version number. A template applies only where a contract refers to it.

**Agents** (you choose one in Chat):

* Contract parties (German: Vertragsparteien-Auskunft): who is a party to which contract, and which contracts a party has. It uses the knowledge graph and shows the source.
* Clause lookup (German: Klausel-Auskunft): finds clauses in contracts and templates and quotes them verbatim with the section and the document. The contract takes precedence over the template. It gives no interpretation.
* Contract deadline watch (German: Fristenwächter Verträge): gives the end of the term and the notice period only from the contract. Every Monday at 07:00 it lists the contracts that end in the next 90 days and flags contracts that the correspondence already terminated. The automation is created as **Paused**. See [Automations](../automations.md).

The names and descriptions are created in the language of the person who switches the template on.

## Switch on the knowledge graph first

The knowledge base **Contracts and amendments** builds a knowledge graph. For this, an administrator must switch on the function **Knowledge graph** under **Company Brain** → **Settings** → **Organisation** → **Functions**. See [Knowledge graph](../knowledge-graph.md).

* The graph is built only from documents that are read after the function is on. Upload contracts that are already in DocBits again.
* Without the function, the agent **Contract parties** has no graph to ask. Switch the function on before you upload the contracts.
* Dates are stored as year-month-day, so that deadlines can be sorted and filtered.
* A contract without an end date has no "ends on" entry in the graph.

## Example questions from the demo set

The template comes with ten fictitious contracts (rental, maintenance, framework supply, software licence, service, leasing, non-disclosure, insurance, cooperation and consulting agreements) and a file of expected results.

| Question | Expected answer |
| --- | --- |
| Which contracts expire in 2027? (Contract deadline watch) | Five of the ten: the rental, maintenance, software licence, insurance and cooperation agreements. |
| In which contracts is Feldmark Getränke KG a party? (Contract parties) | Five contracts: rental, maintenance, framework supply, leasing and insurance. |
| Who are the parties of cooperation agreement KV-2026-019? (Contract parties) | Three: Nordlicht Lagerhaus GmbH, Rollgut Leasing AG and Spedition Wiesengrund GmbH. |
| When does consulting agreement BV-2026-061 end? (Contract deadline watch) | Open-ended. There is no end date in the documents. |

The answers are the values written in the test documents. A full acceptance run of these questions has not been completed yet.

<!-- Belegstand: Erwartungen aus docbits/templates/recht/testdocs/erwartungen.yaml (Fragen R1 bis R4). Abnahmelauf (Parteien-Recall >= 0,9, Enddatum exakt bei >= 8 von 9) steht aus (Gate G6 der Video-Skripte). Nach der Abnahme den letzten Satz ersetzen. -->

## What stays with you

* **Check:** every answer names its source. Open it and read the clause before you act. If something is not in your documents, the agent says "not in the documents".
* **Control:** the template is off until your administrator switches it on. Switching it off removes the agents. Your documents and knowledge bases stay.
* **Separation:** documents and answers are separated per organization.
* **Decision:** the agents look things up and compare. They give **no legal advice**. The last possible termination date is not calculated: the agents name the end of the term and the notice period from the contract and point to the contract terms. The legal department decides.
* **Deadline list:** the weekly list is an automatic preselection, not a complete deadline list.

## Not tested with the demo set

How well the template works with your contracts, for example long contracts, scans, handwriting or amendments with unusual wording, only a pilot with your own documents can show. See [What it can and cannot do](../what-it-can-and-cannot-do.md).
