# Choose the right agent

## Which agent suits my question?

Supplier Demo Nord is terminating the supply of P7. Purchasing must clarify three things today. When does the delivery end? How much has been ordered? Which plants need a substitute? Select the agent based on the question you want to answer right now.

These five entries are built-in agents. The selection of the language model is a separate setting. You can configure your own agents separately for fixed tasks and data sources.

<figure><img src="../../.gitbook/assets/cb-select-en-choice.png" alt="Which agent suits my question?"><figcaption><p>Which agent suits my question?</p></figcaption></figure>

| Your question | Agent in chat | What you check |
| --- | --- | --- |
| Finding a date | [Standard](choose-the-right-agent/standard.md) | Date received and delivery end date |
| Comparing multiple documents | [Thorough](choose-the-right-agent/thorough.md) | Rule and exception |
| Understanding a process | [Wiki Questioner](choose-the-right-agent/wiki-questioner.md) | Responsibilities and review steps |
| Calculating with tables | [DocBits Data Analyst](choose-the-right-agent/docbits-data-analyst.md) | Amount and excluded rows |
| Tracking dependencies | [Knowledge Graph Expert](choose-the-right-agent/knowledge-graph-expert.md) | Connection and original evidence |

<figure><img src="../../.gitbook/assets/cb-select-en-menu.png" alt="Entry in the selection menu"><figcaption><p>Entry in the selection menu</p></figcaption></figure>

In older versions, the first two entries may still be called Quick Answer and Smart Reasoning. The order and the visible agents depend on the enabled features.

Some labels appear in German in the screenshots. Use this key to match them to the menu. **Wiki Questioner** ↔ Wiki-Fragen · **DocBits Data Analyst** ↔ DocBits Datenanalyst · **Knowledge Graph Expert** ↔ Wissensgraph-Experte

## How to prepare the exercise

[Download exercise package (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/P7-V57-en.zip)

The ZIP contains six fictional PDFs and one CSV file. Unzip it. For the first attempt, K57.pdf is sufficient. To compare all five agents, you need your own exercise knowledge base.

### Quick start with a single file

For the quick question, you can upload K57.pdf directly into a new chat. For the wiki and graph exercises, an attachment alone is not sufficient.

### Files

1. Open the knowledge bases in Company Brain. Create a document-based knowledge base and name it P7 Demo · V57. Use a test area with restricted access.
2. Open the advanced settings before uploading. Enable RAG search for text passages and, for the wiki exercise, additionally enable automatic creation of wiki pages. For relationships, follow the knowledge graph guide first.
3. Save the knowledge base. Add the seven unzipped files as documents and start processing. Check the file list. Check the wiki and graph separately. They may take longer to appear than the searchable text.

[Enable the knowledge graph](choose-the-right-agent/knowledge-graph-expert.md)

<figure><img src="../../.gitbook/assets/cb-select-en-index.png" alt="Knowledge base and search"><figcaption><p>Knowledge base and search</p></figcaption></figure>

Open a new chat. Click on the current agent below the input field and select the name from the table. Type @V57 and select the knowledge base in the results list. A single file match limits the question to that file.

Before sending, check the name above the input field. Click × to remove unrelated sources. Set access permissions for the knowledge base separately.

If you only see individual files, check whether you are in the correct organization and have read permissions for the knowledge base. Among the results, select the collection with the folder icon.

## One case, five perspectives

The screenshot shows a test with the German originals of the exercise files. In the download you will find the version in your language. File identifiers and numbers remain the same. Wording and source locations may differ.

### 1 · [Standard](choose-the-right-agent/standard.md)

On what date does the delivery of P7 end according to K57? Name the source.

<figure><img src="../../.gitbook/assets/cb-select-en-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

K57 confirms the delivery end date for P7 on 30.09.2027. The letter arrived on 15 June 2027. This source says nothing about P8.

### 2 · [Thorough](choose-the-right-agent/thorough.md)

Compare V57, N57 and K57. When does the supply of P7 and P8 end? Provide evidence for both dates.

<figure><img src="../../.gitbook/assets/cb-select-en-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

V57 states 31.12.2027. N57 advances the end date only for P7 to 30.09.2027. K57 confirms this date. P8 remains at 31.12.2027. Procurement needs an earlier replacement for P7.

### 3 · [Wiki Questioner](choose-the-right-agent/wiki-questioner.md)

How does the supplier changeover for P7 proceed? Show responsibilities and link the Wiki pages.

<figure><img src="../../.gitbook/assets/cb-select-en-out3.png" alt="Wiki Questioner · W57.pdf"><figcaption><p>Wiki Questioner · W57.pdf</p></figcaption></figure>

Procurement records the termination notice and identifies the plants. Quality Assurance reviews Z17 and Z18. If a date is missing, they request it in writing. Only after the review does plant management confirm the changeover.

### 4 · [DocBits Data Analyst](choose-the-right-agent/docbits-data-analyst.md)

What is the confirmed net value for P7 per plant and in total? Multiply quantity by unit price and exclude cancellations.

<figure><img src="../../.gitbook/assets/cb-select-en-out4.png" alt="DocBits Data Analyst · B57.csv · B57.pdf"><figcaption><p>DocBits Data Analyst · B57.csv · B57.pdf</p></figcaption></figure>

For P7, B01 and B02 at Plant North total 1900 EUR. B03 at Plant South totals 1200 EUR. The confirmed net value is 3100 EUR. B04 is cancelled and B05 belongs to P8. The amount is an order value, not a forecast for additional costs.

### 5 · [Knowledge Graph Expert](choose-the-right-agent/knowledge-graph-expert.md)

Which plants and lines are connected to Demo Nord via P7? Show the relationships with sources.

<figure><img src="../../.gitbook/assets/cb-select-en-out5.png" alt="Knowledge Graph Expert · R57.pdf"><figcaption><p>Knowledge Graph Expert · R57.pdf</p></figcaption></figure>

Demo Nord supplies P7. Plant North uses P7 in L1 and Plant South in L2. Plant West uses P8 in L3. The shared supplier alone does not yet make L3 an affected line.

## Five results for the handover

Collect the five verified results in a table with source, finding, open question and responsible person. Switching in the selection menu does not hand over a task automatically. When delegating, check the tool calls and the completion of each task. If the function is missing, transfer the results manually.

```text
Summarise only the verified findings on the supplier change. Separate end dates, confirmed order value, affected lines, missing evidence and responsibilities. State the source for each statement. Mark gaps. Do not place orders, request approvals or send messages.
```

### Test two subtasks in the same chat

For this exercise, select the second agent in the list. Start a new chat. The task contains the already verified data. This lets you test delegation. For searching in original documents, use the individual exercises.

```text
Start two subagents in parallel with spawn_agent. Use only these verified exercise data. A checks the dates from V57 and N57. B checks the scope from R57 and B57. V57 ends on 31.12.2027, N57 changes the end date for P7 to 30.09.2027. R57 lists P7 in L1 and L2, P8 in L3. Confirmed P7 value per B57 is 3100 EUR. Wait for both and summarize the results for procurement in a maximum of three sentences. No dispatch, no approval. Explicitly report any missing delegation. Answer in English in up to three short sentences with sources.
```

Open the tool calls and look for two completed tasks. Two paragraphs in the response are not sufficient as proof. The roles A and B apply to this task. The five entries in the menu are not automatically executed together as a result. In this run, check_dates and check_scope both show Completed. The final sentence refers to evidence in the files. Use the activity log to check which tasks actually ran.

<figure><img src="../../.gitbook/assets/cb-select-en-joint.png" alt="Verify tool calls"><figcaption><p>Verify tool calls</p></figcaption></figure>

[Collaboration of multiple agents](multi-agent.md) · [Set up your own agents](agents.md) · [Automations](automations.md) · [Knowledge base and search](knowledge-bases-and-search.md)

## Try it yourself now

For your first attempt, choose a case with a known result. Then replace the exercise files with approved internal documents. First check a case with complete documents and then a case with a gap.

[Collaboration of multiple agents · 12](multi-agent-use-cases.md)

## Assistants of the industry templates

The **Custom Agents** in the list are the assistants of your industry templates (see [Industry templates](industry-templates/README.md)). They are ready for the documents of one industry: each has fixed instructions and works with the knowledge bases of its template. All of them work in several steps and use search, reading documents and listing documents; some can also ask you a question. <!-- docbits/templates/*/agents.yaml: 27 agents, all mode smart-reasoning, tools search_knowledge, read_document, list_documents, 17 with ask_user, 2 with query_knowledge_graph -->

When you choose one, its knowledge bases appear as chips above the input field. For questions on the documents of your industry, choose the matching assistant instead of a built-in agent.

## Choose the knowledge bases

The built-in agents are set up to search all knowledge bases you may read. <!-- builtin_agents.yaml: kb_selection_mode "all" for the five agents (lines 40, 80, 121, 164, 209) --> The chips above the input field show which knowledge bases are used; you can remove one with its **×** to narrow the search. Fewer, matching knowledge bases give more precise answers.

## Wiki and knowledge graph: what to expect

The two specialist agents only help on knowledge bases that have the matching index. Eight of the nine industry templates use the standard document search ("RAG Search") and have neither a Wiki nor a knowledge graph. The template **Legal and contracts** builds a knowledge graph in its knowledge base **Contracts and amendments** (see [Legal and contracts](industry-templates/legal-and-contracts.md)). The Wiki option and the knowledge graph setting are offered in the knowledge base settings, and both agents appear in the agent list. We tested Wiki and knowledge graph on separate demo knowledge bases, not end to end on the industry templates. <!-- docbitsEmbed.ts 187-243: wiki not hidden; graph shown only when the backend reports the graph capability -->
## What is enabled in your environment?

Under Settings, Organization, Functions you see the status of every function. It applies to your organization and can differ from our test environment.

* **On:** the organization allows the function. For example, models you added yourself can be used only while **Own models** is **On**.
* **Off:** the function is offered but switched off. Check the prerequisites; an administrator can then switch it on.
* **Not available yet:** the function is not offered in your environment at this time, and you cannot switch it on.

In our test environment (checked on 14 December 2026), custom models and MCP services were on. Web search, external data sources, code environment and channels showed Not available yet. This is an example, not a promise: we do not commit to these functions, or to a specific channel or connector, for your environment. What is shown under Settings, Organization, Functions decides. A visible toggle alone does not prove a usable connection.

[Administration](administration.md) · [How to work with multiple agents](multi-agent.md)

See also: [Tasks and where to find them](tasks-and-where-to-find-them.md#ask-a-question-and-open-the-source) and [What it can and cannot do](what-it-can-and-cannot-do.md).
