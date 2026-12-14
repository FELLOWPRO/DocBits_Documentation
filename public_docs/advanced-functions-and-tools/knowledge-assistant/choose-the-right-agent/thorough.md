# Thorough · Comparing multiple documents

The contract runs until December, the letter states September. Check in multiple steps which rule applies to which product.

## How to prepare the exercise

[Download exercise package (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/P7-V57-en.zip)

The ZIP contains six fictional PDFs and one CSV file. Unzip it. For the first attempt, K57.pdf is sufficient. To compare all five agents, you need your own exercise knowledge base.

**Files** · V57.pdf · N57.pdf · K57.pdf

1. Open the knowledge bases in Company Brain. Create a document-based knowledge base and name it P7 Demo · V57. Use a test area with restricted access.
2. Open the advanced settings before uploading. Enable RAG search for text passages and, for the wiki exercise, additionally enable automatic creation of wiki pages. For relationships, follow the knowledge graph guide first.

Save the knowledge base. Add the seven unzipped files as documents and start processing. Check the file list. Check the wiki and graph separately. They may take longer to appear than the searchable text.

## Try it in chat

1. Open a new chat. Click on the current agent below the input field and select the name from the table. Type @V57 and select the knowledge base in the results list. A single file match limits the question to that file.
2. Before sending, check the name above the input field. Click × to remove unrelated sources. Set access permissions for the knowledge base separately.
3. Use the entire exercise knowledge base or attach V57, N57, and K57 together. Request a finding per product. Open the tool calls and compare the cited passages.

If you only see individual files, check whether you are in the correct organization and have read permissions for the knowledge base. Among the results, select the collection with the folder icon.

```text
Compare V57, N57 and K57. When does the supply of P7 and P8 end? Provide evidence for both dates. Answer in English in up to three short sentences with sources.
```

<figure><img src="../../../.gitbook/assets/cb-select-en-in2.png" alt="Initial question · Thorough"><figcaption><p>Initial question · Thorough</p></figcaption></figure>

## Answer from the test

The screenshot shows a test with the German originals of the exercise files. In the download you will find the version in your language. File identifiers and numbers remain the same. Wording and source locations may differ.

<figure><img src="../../../.gitbook/assets/cb-select-en-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

Open the cited source and compare the answer with the reference solution. If a source link is missing, open the file directly in the knowledge base. An answer alone does not yet show which tool the agent actually used.

### Reference solution

V57 states 31.12.2027. N57 advances the end date only for P7 to 30.09.2027. K57 confirms this date. P8 remains at 31.12.2027. Procurement needs an earlier replacement for P7.

### If something is missing

Remove N57 from the test copy. K57 states the delivery end date but does not explain the change compared to V57. A good answer identifies this gap.

## Ten questions to copy

The first question corresponds to the test. The remaining nine questions are exercises for your own knowledge base. The source references in the records refer to the sample data.

1. Compare V57, N57 and K57. When does the supply of P7 and P8 end? Provide evidence for both dates.
2. Which detail from V57 is superseded for P7 by N57?
3. Do K57 and N57 contradict each other regarding the end of delivery?
4. What conclusion about P8 can be drawn from K57 alone?
5. Which details substantiate the receipt and the end of delivery?
6. Which document would I need to open to verify the term for P8?
7. Did the amendment change the prices? Provide evidence for your statement.
8. Is a replacement supplier named and approved for P7?
9. What can be said about the deviation from the contract without the amendment?
10. Create a handover list with original rule, change, evidence and open question.

## When you should switch

For a single source location, the first agent is sufficient. If you need the value of affected orders, use the spreadsheet agent.

[Standard](standard.md) · [Wiki Questioner](wiki-questioner.md) · [DocBits Data Analyst](docbits-data-analyst.md) · [Knowledge Graph Expert](knowledge-graph-expert.md)

## Continue working in a team

For recurring checks, you can set up your own agent with the required read access. Test the task in chat first. Limit any later automation to an internal draft and review the history before each regular use.

### Instruction for your own agent

```text
For each new contract version, compare product, date, exception, and sources. Separate the rule from the deviation. Prepare a list of open questions for Procurement.
```

[Collaboration of multiple agents](../multi-agent.md) · [Set up your own agents](../agents.md) · [Automations](../automations.md) · [Knowledge base and search](../knowledge-bases-and-search.md)

[Back to selection](../choose-the-right-agent.md)
