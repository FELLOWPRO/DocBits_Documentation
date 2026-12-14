# Administration

Under Settings, Organization, Functions you see the status of each function. **On:** the organization allows the function. **Off:** the function is offered but switched off; check the prerequisites, then an administrator can switch it on. **Not available yet:** the function is not offered in your environment at this time and cannot be switched on. [How to work with multiple agents](multi-agent.md)

This page is for administrators. It lists everything you set up for Company Brain and where to find it. Members without administrator rights use Chat, the knowledge bases and the agents that you provide.

## Switch on Company Brain

1. Open **Settings** → **Module** → **Document Integration**.
2. Find the card **Company Brain** and switch it on.

The **Company Brain** entry then appears in the left menu. The card also tells you where the functions are: "The functions of Company Brain (web search, skills, memory, knowledge graph and more) are set in the Company Brain settings, under Functions." A button opens those settings.

## The Organisation tab

Everything else you set for the whole organization is in **Company Brain** → **Settings** → **Organisation**. Only administrators see this tab. **My settings** next to it holds your personal settings. See [Approvals and access levels](approvals.md).

The tab has three parts: **Model Settings**, **Industry templates** and **Functions**.

### Model Settings

The list shows the models of your organization by type: **Chat**, **Embedding**, **ReRank** and **Vision**. The standard models of DocBits are **DocBits Fast**, **DocBits Vision**, **DocBits Embedding** and **DocBits Reranker**. You can add your own model with **Add Model**. An own model counts for the whole organization, including all sub-organizations. Every member can use it, and nobody can read the key. Questions and document content go to the provider of that model.

### Industry templates

Nine cards, one per industry. **Switch on** creates three knowledge bases and three agents for your whole organization. **Switch off** removes the agents again. Knowledge bases and documents stay. See [Industry templates](industry-templates/README.md).

<figure><img src="../../.gitbook/assets/cb-templates-en.png" alt="Section Industry templates with the cards Construction, Chemicals, Electrical, Trade, Food, Life sciences, Mechanical engineering, Legal and contracts and Transport, each with the note 3 agents and 3 knowledge bases and a Switch on button"><figcaption><p>The nine industry templates. The cards of switched-off templates offer Switch on.</p></figcaption></figure>

### Functions

Some functions send data out of DocBits or run outside your organization. Each one is off until you switch it on, and the setting applies to the whole organization, including all sub-organizations. The functions are set only here, not in the module settings.

<figure><img src="../../.gitbook/assets/cb-functions-en.png" alt="Section Functions with switches for Web search, Web search without confirmation, Import from web addresses, Data sources and further functions"><figcaption><p>The functions of Company Brain. Each switch applies to the whole organization.</p></figcaption></figure>

| Function | What it does |
| --- | --- |
| **Web search** | The assistant may search the internet. Search queries leave DocBits. See [Switch on and control web search](web-search-admin.md). |
| **Web search without confirmation** | A search text that comes from the question itself is sent without asking. Needs web search to be on. |
| **Import from web addresses** | Pages from web addresses can be added to knowledge bases. DocBits fetches these addresses from the internet. |
| **Data sources** | Connect outside services as a source of documents. Data is exchanged with these services. |
| **Code sandbox** | The assistant runs program code in a sealed-off environment and can create files with it. |
| **Skills** | Install and run extra abilities for the assistant. They come from outside sources. Needs the code sandbox. |
| **Local browser** | The assistant may control a browser on a connected computer and open web pages there. |
| **Memory** | The assistant remembers details about people across conversations and stores them. |
| **Voice input** | Spoken input is sent to a speech service and turned into text. |
| **Own models** | Use your own AI models with your own key. |
| **Channels** | Make the assistant reachable from outside, for example through chat services. |
| **MCP services** | Outside tool services that the assistant may call. Questions and data are sent to these services. |
| **Images and documents with pictures** | Images from questions and documents are sent to the AI service of the platform to be described. Photos can show people. |
| **Knowledge graph** | Entities and relations are extracted from documents with the AI model and stored with the knowledge base. Needed for contract parties and graph questions. See [Knowledge graph](knowledge-graph.md). |
| **Automatic import of DocBits documents** | Documents of the chosen types are copied into a knowledge base when they reach the chosen status. Deleting a document in DocBits removes the copy. |
| **Invoice processing times** | The assistant can look up where the days of one invoice went. See [Set up invoice processing times](invoice-processing-times-setup.md). |
| **Unit of measure reconciliation** | The assistant compares invoice, purchase order, goods receipt and bill of lading line by line. Read only. See [Set up unit of measure reconcile](uom-reconcile-setup.md). |
| **Supply chain investigations** | Five investigation tools for purchase order changes, goods receipt, due dates, reconciliation and supplier quality. Investigation only, no postings. |

Some switches show **Not available yet.** in your environment. That function is not offered there. Models you added yourself can be used only while **Own models** is **On**. We do not promise Web search, Channels, Code sandbox, Data sources or a specific channel or connector for your environment; the Functions screen shows what your organization can use. In our development environment, **Own models** most recently showed **On**, while **Web search**, **Channels**, **Code sandbox** and **Data sources** showed **Not available yet.**

<!-- Beleg: Oberfläche dev (Company Brain, Settings, Organisation, Functions), Stand 14.12.2026 (Ticket CORE-7990). Eigene Modelle An; Websuche, Kanäle, Code-Umgebung und Datenquellen Noch nicht verfügbar. Nicht als Zusage für andere Umgebungen formuliert. -->

## Sub-organizations

A knowledge base belongs to a sub-organization. This keeps documents and answers apart between the units of one organization.

* In the parent organization you can read and you can assign, but nothing can be created or uploaded there. Create knowledge bases and upload documents in a sub-organization.
* Knowledge bases without a sub-organization are marked **Organisation-wide** and are read-only in the sub-organization view. The banner "organisation-wide knowledge bases without a sub-organisation, read-only in this view" has the button **Assign**. A card offers **Assign to sub-organisation**.
* Agents and automations follow the same assignment. A member sees the knowledge bases, agents and automations of the sub-organization they work in.
* Functions and templates apply to the whole organization, including every sub-organization.

## Roles

* **Administrator:** switches the module, industry templates and functions on and off, and sets the ceiling of the access level.
* **Contributor (default role for members):** uploads, edits and deletes their own knowledge bases and creates new ones.
* **Viewer:** reads and asks. Uploading, editing, deleting, creating and downloading are blocked.

## Checklist for a start

1. Switch on **Company Brain** under **Settings** → **Module** → **Document Integration**.
2. Open **Company Brain** → **Settings** → **Organisation** and switch on the template of your industry.
3. Decide which functions you need. Leave the rest off.
4. Check the **Highest access level** under **My settings** → **Assistant**.
5. Create or choose a sub-organization and upload the first documents.
6. Ask three questions whose answers you know, and one about something that is not in the documents.
