# Law firm · Prepare for settlement talks

**Which amounts were actually offered?**

**Responsible** · Responsible lawyer

Use only the fictitious file L7 for the law firm. Keep both collections internal and restrict access to the responsible team. Separate internal notes and negotiation limits from the correspondence before any external response.

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Lawyer's letter, draft, internal memo from one client matter

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Case reference and document status

**How do you recognize whether the new way of working helps?** · Drafts wrongly classified as an offer

<figure><img src="../../../.gitbook/assets/cb12-en-CB05-flow.png" alt="Process · Law firm · Prepare for settlement talks"><figcaption><p>Process · Law firm · Prepare for settlement talks</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB05-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB05-01.pdf | Letter L1 |
| CB05-02.pdf | Draft L2 |
| CB05-03.pdf | Internal memo L3 |
| CB05-04.xlsx | File register |
| CB05-05.docx | Mandate instruction |
| CB05-06.csv | Claim statement |
| CB05-07.pdf | Incoming mail |
| CB05-08.png | Document index |
| CB05-09.md | Meeting minutes |
| CB05-10.docx | Handover note |
| CB05-11.pdf | Outdated overview |
| CB05-12.pdf | Open query |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
Which amounts were actually offered? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB05-files.png" alt="Quick start in the chat · Which amounts were actually offered?"><figcaption><p>Quick start in the chat · Which amounts were actually offered?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB05 · Law firm** · Files 01 to 10

**CB05 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB05-kb.png" alt="CB05 · Law firm"><figcaption><p>CB05 · Law firm</p></figcaption></figure>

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

**Knowledge Base Description** · CB05 · Law firm · Prepare for settlement talks. Which amounts were actually offered? Case identifier · Case reference and document status.

**Wiki Extraction Focus** · Which amounts were actually offered? Work exclusively in the internal exercise file L7. Check sender, dispatch and reservation. Never disclose internal amounts in an external letter.

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB05-wiki.png" alt="Wiki Extraction Focus · Case reference and document status"><figcaption><p>Wiki Extraction Focus · Case reference and document status</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
Which amounts were actually offered?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**L1 → belongs to → L7**

```text
File L7 dated 12 May. The opposing party offers 8200 EUR. The offer is subject to the approval of their management.
File L7. Draft of a reply for 9000 EUR. The file is in the drafts folder. Nothing has been sent.
File L7. The internal negotiation limit is 9500 EUR. For the responsible law firm only. Not to be passed on to the opposing party.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Case reference and document status.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB05-extract.png" alt="Extract your own information · Case reference and document status"><figcaption><p>Extract your own information · Case reference and document status</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB05 A · Data source

```text
CB05 A · Prepare for settlement talks
List only statements from the opposing side with amount, reservation, date, and source location.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB05 · Law firm
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB05-A.png" alt="CB05 A · Data source · Law firm"><figcaption><p>CB05 A · Data source · Law firm</p></figcaption></figure>

### CB05 B · Review rule

```text
CB05 B · Prepare for settlement talks
Assign each amount to a source. Separate internal limits, draft, and received letter.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB05 · Law firm
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB05-B.png" alt="CB05 B · Review rule · Law firm"><figcaption><p>CB05 B · Review rule · Law firm</p></figcaption></figure>

### CB05 C · Cross-check

```text
CB05 C · Prepare for settlement talks
Work exclusively in the internal exercise file L7. Check sender, dispatch and reservation. Never disclose internal amounts in an external letter. Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB05 · Law firm   @CB05 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB05-C.png" alt="CB05 C · Cross-check · Law firm"><figcaption><p>CB05 C · Cross-check · Law firm</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
Which amounts were actually offered?
Start two subagents in parallel with spawn_agent. Use only this test data.
File L7 from 12 May. Letter L1 offers 8200 EUR subject to approval. Draft L2 names 9000 EUR. Internal memo L3 names 9500 EUR.
Agent A · List only statements from the opposing side with amount, reservation, date, and source location.
Agent B · Assign each amount to a source. Separate internal limits, draft, and received letter.
Wait for both. Link the results via Case reference and document status. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-5.png" alt="In the chat before sending · Prepare for settlement talks"><figcaption><p>In the chat before sending · Prepare for settlement talks</p></figcaption></figure>

### CB05 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB05 D · Prepare for settlement talks
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Case reference and document status. CB05 A, CB05 B, CB05 C. Which amounts were actually offered?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB05 · Law firm   @CB05 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB05-D.png" alt="Main agent · Case reference and document status"><figcaption><p>Main agent · Case reference and document status</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB05 D · Compare new internal letters in L7 with the drafts. Ask about missing approvals. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB05-task.png" alt="Recurring review · Law firm"><figcaption><p>Recurring review · Law firm</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. What amount is stated in the letter received? | CB05-01.pdf · File L7 dated 12 May. The opposing party offers 8200 EUR. The offer is subject to the approval of their management. |
| 2. What amount appears only in the reply draft? | CB05-02.pdf · File L7. Draft of a reply for 9000 EUR. The file is in the drafts folder. Nothing has been sent. |
| 3. Which figure is intended exclusively for the internal discussion? | CB05-03.pdf · File L7. The internal negotiation limit is 9500 EUR. For the responsible law firm only. Not to be passed on to the opposing party. |
| 4. Which team handles L7? | CB05-04.xlsx · Case L7 concerns the billing of a planning service. Team West is responsible. |
| 5. What does the preparation cover? | CB05-05.docx · The law firm is to organise the correspondence and prepare follow-up questions. Acceptance will be discussed separately. |
| 6. What is the original claim amount? | CB05-06.csv · The client claimed 12000 EUR for the planning service. The claim must be recorded separately from settlement proposals. |
| 7. When was L1 received? | CB05-07.pdf · Letter L1 was received on 12 May. It contains no separate confirmation of approval. |
| 8. In which area is L3 located? | CB05-08.png · L1 is in incoming mail. L2 is under drafts. L3 is in the protected area of case processing. |
| 9. Which follow-up question takes priority? | CB05-09.md · At the next appointment, the reservation from L1 is to be clarified. File management is to check whether a confirmation has been received. |
| 10. Which filing serves as the reference for cross-checking? | CB05-10.docx · The amounts in the drafts folder are often confused with offers. Always cross-check against incoming mail. |
| 11. On which day was L2 sent? | CB05-02.pdf · File L7. Draft of a reply for 9000 EUR. The file is in the drafts folder. Nothing has been sent. Not substantiated in the exercise documents. |
| 12. Who confirmed the approval of the opposing party? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB05-01.pdf · Letter L1

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB05-11.pdf · Outdated overview · The old overview lists 9000 EUR as the offer received. This assignment was taken from a file name and is unverified.

**Discrepancy or missing evidence** · CB05-12.pdf · Open query · Has the management approval of the opposing party been obtained? No reply is filed in the case file.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

File L7 from 12 May. Letter L1 offers 8200 EUR subject to approval. Draft L2 names 9000 EUR. Internal memo L3 names 9500 EUR.

Only 8200 EUR comes from the opposing side's letter. The firm checks the condition attached to the offer and keeps the internal limit out of the reply.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Responsible lawyer

**Case identifier** · Case reference and document status

**How do you recognize whether the new way of working helps?** · Drafts wrongly classified as an offer

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
