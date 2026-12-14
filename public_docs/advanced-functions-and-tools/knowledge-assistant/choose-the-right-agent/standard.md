# Standard · Finding a date

You are calling the plant and need the delivery end date for P7. A precise question asking for a single value is sufficient.

## How to prepare the exercise

[Download exercise package (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/P7-V57-en.zip)

The ZIP contains six fictional PDFs and one CSV file. Unzip it. For the first attempt, K57.pdf is sufficient. To compare all five agents, you need your own exercise knowledge base.

**Files** · K57.pdf

1. Open the knowledge bases in Company Brain. Create a document-based knowledge base and name it P7 Demo · V57. Use a test area with restricted access.
2. Open the advanced settings before uploading. Enable RAG search for text passages and, for the wiki exercise, additionally enable automatic creation of wiki pages. For relationships, follow the knowledge graph guide first.

Save the knowledge base. Add the seven unzipped files as documents and start processing. Check the file list. Check the wiki and graph separately. They may take longer to appear than the searchable text.

## Try it in chat

1. Open a new chat. Click on the current agent below the input field and select the name from the table. Type @V57 and select the knowledge base in the results list. A single file match limits the question to that file.
2. Before sending, check the name above the input field. Click × to remove unrelated sources. Set access permissions for the knowledge base separately.
3. Open K57.pdf via the paperclip or select the exercise knowledge base. Ask the question using the document identifier. Open the source reference next to the date.

If you only see individual files, check whether you are in the correct organization and have read permissions for the knowledge base. Among the results, select the collection with the folder icon.

```text
On what date does the delivery of P7 end according to K57? Name the source. Answer in English in up to three short sentences with sources.
```

<figure><img src="../../../.gitbook/assets/cb-select-en-in1.png" alt="Initial question · Standard"><figcaption><p>Initial question · Standard</p></figcaption></figure>

## Answer from the test

The screenshot shows a test with the German originals of the exercise files. In the download you will find the version in your language. File identifiers and numbers remain the same. Wording and source locations may differ.

<figure><img src="../../../.gitbook/assets/cb-select-en-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

Open the cited source and compare the answer with the reference solution. If a source link is missing, open the file directly in the knowledge base. An answer alone does not yet show which tool the agent actually used.

### Reference solution

K57 confirms the delivery end date for P7 on 30.09.2027. The letter arrived on 15 June 2027. This source says nothing about P8.

### If something is missing

Leave out K57 and ask about the date the letter was received. The contract only contains the rule on documentation. Do not confuse the contract term with the date the termination notice was received.

## Ten questions to copy

The first question corresponds to the test. The remaining nine questions are exercises for your own knowledge base. The source references in the records refer to the sample data.

1. On what date does the delivery of P7 end according to K57? Name the source.
2. When was letter K57 received?
3. Who sent the termination notice?
4. Which pump is named in K57?
5. According to K57, has a replacement supplier already been confirmed?
6. When does the term end in the original contract V57?
7. How long is the notice period in V57?
8. Which products does V57 list?
9. According to V57, who documents the receipt?
10. What is the inspection certificate for P7 called according to W57?

## When you should switch

Once two dates are on the table, compare the original contract and the amendment with the second agent.

[Thorough](thorough.md) · [Wiki Questioner](wiki-questioner.md) · [DocBits Data Analyst](docbits-data-analyst.md) · [Knowledge Graph Expert](knowledge-graph-expert.md)

## Continue working in a team

For recurring checks, you can set up your own agent with the required read access. Test the task in chat first. Limit any later automation to an internal draft and review the history before each regular use.

### Instruction for your own agent

```text
For each new termination notice, record the date received, the affected product, the delivery end date, and the source location. Flag unknown details and submit them to Procurement for review.
```

[Collaboration of multiple agents](../multi-agent.md) · [Set up your own agents](../agents.md) · [Automations](../automations.md) · [Knowledge base and search](../knowledge-bases-and-search.md)

[Back to selection](../choose-the-right-agent.md)
