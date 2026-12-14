# Customer care · Contract renewal

**Which promises from the last conversation are still open?**

**Responsible** · Account manager

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Meeting minutes, contract, addendum, service report

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Customer ID and service

**How do you recognize whether the new way of working helps?** · Promises with unclear status

<figure><img src="../../../.gitbook/assets/cb12-en-CB12-flow.png" alt="Process · Customer care · Contract renewal"><figcaption><p>Process · Customer care · Contract renewal</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB12-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB12-01.pdf | Meeting record K1 |
| CB12-02.pdf | Addendum K2 |
| CB12-03.pdf | Proof of service K3 |
| CB12-04.xlsx | Customer register |
| CB12-05.docx | Framework agreement |
| CB12-06.csv | Service description |
| CB12-07.pdf | Shipping list |
| CB12-08.png | Meeting preparation |
| CB12-09.md | Internal change |
| CB12-10.docx | Handover note |
| CB12-11.pdf | Unreviewed sales draft |
| CB12-12.pdf | Open request |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
Which promises from the last conversation are still open? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB12-files.png" alt="Quick start in the chat · Which promises from the last conversation are still open?"><figcaption><p>Quick start in the chat · Which promises from the last conversation are still open?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB12 · Customer care** · Files 01 to 10

**CB12 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB12-kb.png" alt="CB12 · Customer care"><figcaption><p>CB12 · Customer care</p></figcaption></figure>

Before the first upload, select RAG Search and Wiki Search. Enable automatic page creation if available. Apply the following settings. Save both collections and upload the files separately. Wait until processing is complete.

## 5. Search and chunking

| Search and chunking | Review rule |
| --- | --- |
| Knowledge Base Type, RAG Search and Wiki Search | Use documents as the source. RAG searches for text passages for your question. The Wiki summarizes topics on linked pages. Check in the original which statement applies. |
| Extraction Granularity and Document kind | Start with Standard for the mixed documents. Test a more comprehensive Wiki extraction if variants are missing. For tables, check the columns; for scans, check the recognized text. |
| Chunking Strategy | Start with automatic splitting. Check in the preview whether identifier and condition stay together. If the connection is missing, test splitting by headings and more overlap. |
| AI Question Generation | Start without this option. Test it when search terms deviate, using the same questions. It extends processing time. |
| Automatic Tagging | Create the required tags first. The automatic option selects from existing tags and requires an additional model call. Check the selection on a draft. |
| Auto-generate knowledge base description | Leave the option off for the test. Use the description to define what belongs in this collection. While changes are ongoing, you can compare the automatic description with the document profiles. |
| Table Metadata Instructions | One row denotes one transaction. Identifiers are text. Empty values are unknown. Compare only when the reference is identical and the unit is the same. |

**Knowledge Base Description** · CB12 · Customer care · Contract renewal. Which promises from the last conversation are still open? Case identifier · Customer ID and service.

**Wiki Extraction Focus** · Which promises from the last conversation are still open? Separate the customer's request, the signed commitment and the actual delivery. Which reports are missing as evidence?

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB12-wiki.png" alt="Wiki Extraction Focus · Customer ID and service"><figcaption><p>Wiki Extraction Focus · Customer ID and service</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
Which promises from the last conversation are still open?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**K4 → receives per supplementary agreement → weekly reports**

```text
Customer K4 requests daily support. The account manager has taken up the request for review.
Weekly reports for K4 have been confirmed in writing. This addendum contains no commitment regarding daily support.
A monthly report is available for the last month. Individual weekly reports are not attached.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Customer ID and service.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB12-extract.png" alt="Extract your own information · Customer ID and service"><figcaption><p>Extract your own information · Customer ID and service</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB12 A · Data source

```text
CB12 A · Contract renewal
Distinguish customer wish, verbal statement, and written confirmed promise.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB12 · Customer care
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB12-A.png" alt="CB12 A · Data source · Customer care"><figcaption><p>CB12 A · Data source · Customer care</p></figcaption></figure>

### CB12 B · Review rule

```text
CB12 B · Contract renewal
Check which written promises have proof of delivery.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB12 · Customer care
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB12-B.png" alt="CB12 B · Review rule · Customer care"><figcaption><p>CB12 B · Review rule · Customer care</p></figcaption></figure>

### CB12 C · Cross-check

```text
CB12 C · Contract renewal
Separate the customer's request, the signed commitment and the actual delivery. Which reports are missing as evidence? Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB12 · Customer care   @CB12 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB12-C.png" alt="CB12 C · Cross-check · Customer care"><figcaption><p>CB12 C · Cross-check · Customer care</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
Which promises from the last conversation are still open?
Start two subagents in parallel with spawn_agent. Use only this test data.
Customer K4. Minutes K1 name the wish for daily support. Addendum K2 confirms weekly reports. Proof of delivery K3 contains only the monthly report.
Agent A · Distinguish customer wish, verbal statement, and written confirmed promise.
Agent B · Check which written promises have proof of delivery.
Wait for both. Link the results via Customer ID and service. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-12.png" alt="In the chat before sending · Contract renewal"><figcaption><p>In the chat before sending · Contract renewal</p></figcaption></figure>

### CB12 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB12 D · Contract renewal
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Customer ID and service. CB12 A, CB12 B, CB12 C. Which promises from the last conversation are still open?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB12 · Customer care   @CB12 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB12-D.png" alt="Main agent · Customer ID and service"><figcaption><p>Main agent · Customer ID and service</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB12 D · Compare the due reports with the available performance records per contract amendment. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB12-task.png" alt="Recurring review · Customer care"><figcaption><p>Recurring review · Customer care</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. What request did the customer make? | CB12-01.pdf · Customer K4 requests daily support. The account manager has taken up the request for review. |
| 2. Which service was confirmed in writing? | CB12-02.pdf · Weekly reports for K4 have been confirmed in writing. This addendum contains no commitment regarding daily support. |
| 3. Which type of report is available as proof? | CB12-03.pdf · A monthly report is available for the last month. Individual weekly reports are not attached. |
| 4. When is the next meeting planned? | CB12-04.xlsx · K4 is served by the North team. The next contract review takes place in July. |
| 5. Which documents supplement the scope of services? | CB12-05.docx · The scope of services is supplemented by confirmed addenda. The contact person is the customer care team. |
| 6. What does the weekly report contain? | CB12-06.csv · The weekly report contains the open requests and the processing status. The monthly overview summarizes the figures. |
| 7. Which channel is listed for the monthly report? | CB12-07.pdf · A monthly report for K4 is listed. The shipping channel is the customer portal. |
| 8. What is discussed separately? | CB12-08.png · The customer care team collects evidence for the agreed services. New requests are discussed separately. |
| 9. When does the colleague covering the shift take over? | CB12-09.md · From July, a cover agent will serve the customer. The cover agent receives the approved contract documents. |
| 10. What must the colleague covering the shift check before making a commitment? | CB12-10.docx · Daily support was discussed as a possibility during the meeting. Before making a commitment, check the confirmed scope. |
| 11. When was daily support confirmed in writing? | Not substantiated in the exercise documents. |
| 12. When did the last weekly report reach the customer? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB12-02.pdf · Addendum K2

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB12-11.pdf · Unreviewed sales draft · Daily support is already agreed. The draft relies exclusively on the meeting K1.

**Discrepancy or missing evidence** · CB12-12.pdf · Open request · Please provide the individual weekly reports and shipping confirmations. The documents are not yet available.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

Customer K4. Minutes K1 name the wish for daily support. Addendum K2 confirms weekly reports. Proof of delivery K3 contains only the monthly report.

The account manager asks about the weekly reports. For daily support, there is only a wish here.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Account manager

**Case identifier** · Customer ID and service

**How do you recognize whether the new way of working helps?** · Promises with unclear status

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
