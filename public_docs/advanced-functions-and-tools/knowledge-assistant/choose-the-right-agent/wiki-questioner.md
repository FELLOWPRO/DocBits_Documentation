# Wiki Questioner · Understanding a process

A new colleague is taking over Procurement. She does not yet know the file names and wants to understand who prepares a change and who confirms it.

## How to prepare the exercise

[Download exercise package (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/P7-V57-en.zip)

The ZIP contains six fictional PDFs and one CSV file. Unzip it. For the first attempt, K57.pdf is sufficient. To compare all five agents, you need your own exercise knowledge base.

**Files** · W57.pdf

1. Open the knowledge bases in Company Brain. Create a document-based knowledge base and name it P7 Demo · V57. Use a test area with restricted access.
2. Open the advanced settings before uploading. Enable RAG search for text passages and, for the wiki exercise, additionally enable automatic creation of wiki pages. For relationships, follow the knowledge graph guide first.

<figure><img src="../../../.gitbook/assets/cb-select-en-index.png" alt="Knowledge base and search"><figcaption><p>Knowledge base and search</p></figcaption></figure>

Save the knowledge base. Add the seven unzipped files as documents and start processing. Check the file list. Check the wiki and graph separately. They may take longer to appear than the searchable text.

## Try it in chat

1. Open a new chat. Click on the current agent below the input field and select the name from the table. Type @V57 and select the knowledge base in the results list. A single file match limits the question to that file.
2. Before sending, check the name above the input field. Click × to remove unrelated sources. Set access permissions for the knowledge base separately.
3. Open the Wiki tab in the knowledge base. Wait for the generated pages. Start with the process question in the chat. Follow a topic link through to work instruction W57.

**Wiki Questioner** ↔ Wiki-Fragen

If you only see individual files, check whether you are in the correct organization and have read permissions for the knowledge base. Among the results, select the collection with the folder icon.

```text
How does the supplier changeover for P7 proceed? Show responsibilities and link the Wiki pages. Answer in English in up to three short sentences with sources.
```

<figure><img src="../../../.gitbook/assets/cb-select-en-in3.png" alt="Initial question · Wiki Questioner"><figcaption><p>Initial question · Wiki Questioner</p></figcaption></figure>

## Answer from the test

The screenshot shows a test with the German originals of the exercise files. In the download you will find the version in your language. File identifiers and numbers remain the same. Wording and source locations may differ.

<figure><img src="../../../.gitbook/assets/cb-select-en-out3.png" alt="Wiki Questioner · W57.pdf"><figcaption><p>Wiki Questioner · W57.pdf</p></figcaption></figure>

Open the cited source and compare the answer with the reference solution. If a source link is missing, open the file directly in the knowledge base. An answer alone does not yet show which tool the agent actually used.

### Reference solution

Procurement records the termination notice and identifies the plants. Quality Assurance reviews Z17 and Z18. If a date is missing, they request it in writing. Only after the review does plant management confirm the changeover.

### If something is missing

Check without W57 whether the responsibility for confirmation remains open. If Wiki pages are missing, check indexing, automatic creation, and processing status. For an exact quote, read W57 in the original.

## Ten questions to copy

The first question corresponds to the test. The remaining nine questions are exercises for your own knowledge base. The source references in the records refer to the sample data.

1. How does the supplier changeover for P7 proceed? Show responsibilities and link the Wiki pages.
2. What steps does the purchasing department take after receiving a termination notice?
3. Which evidence does quality assurance review?
4. Who confirms the changeover?
5. How does the team proceed when a date is missing?
6. Why is a draft insufficient for the changeover?
7. Where can I find the original work instruction for the handover?
8. Which articles should a new colleague read first?
9. What should the deputy know about P7 and P8?
10. Which onboarding topics remain open in the Wiki?

## When you should switch

Use the document search for the exact wording. If you want to know which line at the plant is affected, check the relationships in the knowledge graph.

[Standard](standard.md) · [Thorough](thorough.md) · [DocBits Data Analyst](docbits-data-analyst.md) · [Knowledge Graph Expert](knowledge-graph-expert.md)

## Continue working in a team

For recurring checks, you can set up your own agent with the required read access. Test the task in chat first. Limit any later automation to an internal draft and review the history before each regular use.

### Instruction for your own agent

```text
Create a checklist for the deputy from the approved Wiki pages. State the task, the responsible role, and the original source. Mark missing evidence and outdated instructions.
```

[Collaboration of multiple agents](../multi-agent.md) · [Set up your own agents](../agents.md) · [Automations](../automations.md) · [Knowledge base and search](../knowledge-bases-and-search.md)

[Back to selection](../choose-the-right-agent.md)
