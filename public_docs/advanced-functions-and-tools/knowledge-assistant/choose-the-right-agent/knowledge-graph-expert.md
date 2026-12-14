# Knowledge Graph Expert · Tracking dependencies

A supplier can deliver multiple products. For production planning, what matters is which lines specifically use the product whose supply is ending.

## How to prepare the exercise

[Download exercise package (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/P7-V57-en.zip)

The ZIP contains six fictional PDFs and one CSV file. Unzip it. For the first attempt, K57.pdf is sufficient. To compare all five agents, you need your own exercise knowledge base.

**Files** · R57.pdf

1. Open the knowledge bases in Company Brain. Create a document-based knowledge base and name it P7 Demo · V57. Use a test area with restricted access.
2. Open the advanced settings before uploading. Enable RAG search for text passages and, for the wiki exercise, additionally enable automatic creation of wiki pages. For relationships, follow the knowledge graph guide first.

## Enable the knowledge graph

Entry missing in chat? Check the organisation first and then the individual knowledge base. You need the appropriate admin rights. If you do not see the organisation area, contact your administration.

### 1. Enable at organisation level

Open the settings in Company Brain and switch to Organisation. Look for the knowledge graph under Functions. Check that you are in the desired organisation. The toggle applies to the entire organisation.

<figure><img src="../../../.gitbook/assets/cb-select-en-setting.png" alt="Enable at organisation level"><figcaption><p>Enable at organisation level</p></figcaption></figure>

Activate the toggle and wait for confirmation. According to the interface, the change can take up to 30 seconds. Then reopen Company Brain and check the agent selection. An already open dialog may still show the old state.

If the entry is missing after you reopen the chat, open Knowledge Bases, wait for the list and click New chat there. Check the menu again.

### 2. Enable extraction in the knowledge base

Open the settings of the exercise knowledge base. Expand Advanced, select Knowledge Graph and enable extraction of entities and relationships. Entities here are supplier, pump, plant and line.

<figure><img src="../../../.gitbook/assets/cb-select-en-graph.png" alt="Enable extraction in the knowledge base"><figcaption><p>Enable extraction in the knowledge base</p></figcaption></figure>

### 3. Select relationship types

Enter the three relationship types below one at a time. Click on the suggestion after each term. Check that three separate entries with a small cross remain. Entered text alone can disappear when you leave the field.

`supplies` · `uses` · `operates`

The three terms below describe relationships in the example. For your own files, use the designations commonly used there. Automatic search for new relationship types is not required for this exercise.

<figure><img src="../../../.gitbook/assets/cb-select-en-tags.png" alt="Select relationship types"><figcaption><p>Select relationship types</p></figcaption></figure>

### 4. Test with sample text

Copy the following paragraph from R57 into the sample text field. Start the extraction. Check the relationship list from left to right. If only a general error message appears, check the selected relationship types first.

```text
Demo Nord supplies P7. Plant North uses P7 in line L1. Plant South uses P7 in line L2. Plant West uses only P8 in line L3. The changeover affects the lines that use P7. There is no information about sub-suppliers.
```

In the test, four relationships were visible. One of them links Demo Nord to P7. The lines were mentioned in the text. Check whether the graph also contains the connection from plant to line. A missing link alone does not tell you whether extraction failed.

Save the settings and add the files. For documents that already exist, check whether relationships were created. If needed, test a reprocessing in a separate exercise copy.

In the wiki, the graph view shows references between pages. For the subject-matter question you need the relationships extracted from the documents. Ask for sources if a connection appears only in the summary.

Save the knowledge base. Add the seven unzipped files as documents and start processing. Check the file list. Check the wiki and graph separately. They may take longer to appear than the searchable text.

## Try it in chat

1. Open a new chat. Click on the current agent below the input field and select the name from the table. Type @V57 and select the knowledge base in the results list. A single file match limits the question to that file.
2. Before sending, check the name above the input field. Click × to remove unrelated sources. Set access permissions for the knowledge base separately.
3. Set up the extraction as described below. Ask about the path from the supplier through the product to the plant and to the line. Open R57 and check each connection individually.

**Knowledge Graph Expert** ↔ Wissensgraph-Experte

If you only see individual files, check whether you are in the correct organization and have read permissions for the knowledge base. Among the results, select the collection with the folder icon.

```text
Which plants and lines are connected to Demo Nord via P7? Show the relationships with sources. Answer in English in up to three short sentences with sources.
```

<figure><img src="../../../.gitbook/assets/cb-select-en-in5.png" alt="Initial question · Knowledge Graph Expert"><figcaption><p>Initial question · Knowledge Graph Expert</p></figcaption></figure>

## Answer from the test

The screenshot shows a test with the German originals of the exercise files. In the download you will find the version in your language. File identifiers and numbers remain the same. Wording and source locations may differ.

<figure><img src="../../../.gitbook/assets/cb-select-en-out5.png" alt="Knowledge Graph Expert · R57.pdf"><figcaption><p>Knowledge Graph Expert · R57.pdf</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/cb-select-en-proof.png" alt="Verify tool calls"><figcaption><p>Verify tool calls</p></figcaption></figure>

Open the cited source and compare the answer with the reference solution. If a source link is missing, open the file directly in the knowledge base. An answer alone does not yet show which tool the agent actually used.

### Reference solution

Demo Nord supplies P7. Plant North uses P7 in L1 and Plant South in L2. Plant West uses P8 in L3. The shared supplier alone does not yet make L3 an affected line.

### If something is missing

Without R57, the information about the lines is missing. A text search can produce an answer even though an edge is missing in the graph. Check tool calls and the relationship list before treating a connection as extracted.

## Ten questions to copy

The first question corresponds to the test. The remaining nine questions are exercises for your own knowledge base. The source references in the records refer to the sample data.

1. Which plants and lines are connected to Demo Nord via P7? Show the relationships with sources.
2. Which products does Demo Nord supply according to the sources?
3. Which line at Plant North uses P7?
4. Which pump is used in L2?
5. Why is L3 not part of the P7 changeover?
6. Which plants depend on the same pump type?
7. Which evidence items are linked to P7?
8. What connection exists between Demo Nord and Plant West?
9. For which connections is there no evidence of a sub-supplier?
10. Which lines should purchasing contact in the event of a P7 failure?

## When you should switch

Use the spreadsheet agent for calculating the order value. Open the Wiki for rules or responsibilities.

[Standard](standard.md) · [Thorough](thorough.md) · [Wiki Questioner](wiki-questioner.md) · [DocBits Data Analyst](docbits-data-analyst.md)

## Continue working in a team

For recurring checks, you can set up your own agent with the required read access. Test the task in chat first. Limit any later automation to an internal draft and review the history before each regular use.

### Instruction for your own agent

```text
For each supplier notification, determine the affected products, plants, and lines. State the source for each connection. Mark indirect connections and missing evidence for plant management.
```

[Collaboration of multiple agents](../multi-agent.md) · [Set up your own agents](../agents.md) · [Automations](../automations.md) · [Knowledge base and search](../knowledge-bases-and-search.md)

[Back to selection](../choose-the-right-agent.md)
