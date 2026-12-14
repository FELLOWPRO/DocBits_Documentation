# Service · Complaint

**Does the new fault have the same cause as the last one?**

**Responsible** · Service management

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Fault tickets, release notes, field reports

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Product series and version

**How do you recognize whether the new way of working helps?** · Cases with a proven solution in the first conversation

<figure><img src="../../../.gitbook/assets/cb12-en-CB04-flow.png" alt="Process · Service · Complaint"><figcaption><p>Process · Service · Complaint</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB04-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB04-01.pdf | Fault ticket F1 |
| CB04-02.pdf | Service report F2 |
| CB04-03.pdf | Test plan F3 |
| CB04-04.xlsx | Device register |
| CB04-05.docx | Service agreement |
| CB04-06.csv | Version note |
| CB04-07.pdf | Support history |
| CB04-08.png | Diagnostic form |
| CB04-09.md | Maintenance note |
| CB04-10.docx | Handover |
| CB04-11.pdf | Unverified note |
| CB04-12.pdf | Open follow-up |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
Does the new fault have the same cause as the last one? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB04-files.png" alt="Quick start in the chat · Does the new fault have the same cause as the last one?"><figcaption><p>Quick start in the chat · Does the new fault have the same cause as the last one?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB04 · Service** · Files 01 to 10

**CB04 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB04-kb.png" alt="CB04 · Service"><figcaption><p>CB04 · Service</p></figcaption></figure>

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

**Knowledge Base Description** · CB04 · Service · Complaint. Does the new fault have the same cause as the last one? Case identifier · Product series and version.

**Wiki Extraction Focus** · Does the new fault have the same cause as the last one? Check the suspected cable break against the respective version. Name the missing test.

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB04-wiki.png" alt="Wiki Extraction Focus · Product series and version"><figcaption><p>Wiki Extraction Focus · Product series and version</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
Does the new fault have the same cause as the last one?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**M4 → reports → E7**

```text
Device M4 reports E7 after startup. Version 3.2 is installed. A restart did not clear the message.
On the predecessor device M4 with version 3.1, E7 occurred after a cable break. After the replacement, the message did not reappear.
A separate test is planned for M4 with version 3.2. The test station is reserved. No test report is available yet.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Product series and version.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB04-extract.png" alt="Extract your own information · Product series and version"><figcaption><p>Extract your own information · Product series and version</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB04 A · Data source

```text
CB04 A · Complaint
Compare symptoms, product series, and software version. Treat similarities as hints.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB04 · Service
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB04-A.png" alt="CB04 A · Data source · Service"><figcaption><p>CB04 A · Data source · Service</p></figcaption></figure>

### CB04 B · Review rule

```text
CB04 B · Complaint
Check which actions were documented for exactly this version and whether the fault recurred.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB04 · Service
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB04-B.png" alt="CB04 B · Review rule · Service"><figcaption><p>CB04 B · Review rule · Service</p></figcaption></figure>

### CB04 C · Cross-check

```text
CB04 C · Complaint
Check the suspected cable break against the respective version. Name the missing test. Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB04 · Service   @CB04 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB04-C.png" alt="CB04 C · Cross-check · Service"><figcaption><p>CB04 C · Cross-check · Service</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
Does the new fault have the same cause as the last one?
Start two subagents in parallel with spawn_agent. Use only this test data.
Ticket F1 reports E7 on model M4 with version 3.2. Report F2 describes E7 on M4 with version 3.1 after a cable break. A test for 3.2 is missing.
Agent A · Compare symptoms, product series, and software version. Treat similarities as hints.
Agent B · Check which actions were documented for exactly this version and whether the fault recurred.
Wait for both. Link the results via Product series and version. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-4.png" alt="In the chat before sending · Complaint"><figcaption><p>In the chat before sending · Complaint</p></figcaption></figure>

### CB04 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB04 D · Complaint
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Product series and version. CB04 A, CB04 B, CB04 C. Does the new fault have the same cause as the last one?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB04 · Service   @CB04 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB04-D.png" alt="Main agent · Product series and version"><figcaption><p>Main agent · Product series and version</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB04 D · Sort new E7 reports by version. List unverified causes separately. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB04-task.png" alt="Recurring review · Service"><figcaption><p>Recurring review · Service</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. Which version does the new fault occur on? | CB04-01.pdf · Device M4 reports E7 after startup. Version 3.2 is installed. A restart did not clear the message. |
| 2. What cause was found on the predecessor device? | CB04-02.pdf · On the predecessor device M4 with version 3.1, E7 occurred after a cable break. After the replacement, the message did not reappear. |
| 3. Which evidence is still outstanding for the new version? | CB04-03.pdf · A separate test is planned for M4 with version 3.2. The test station is reserved. No test report is available yet. |
| 4. What serial number does the current device have? | CB04-04.xlsx · M4 at the East site carries serial number 430. The predecessor device carried number 419. |
| 5. What information does the technical management receive? | CB04-05.docx · In the case of repeated faults, the technical management receives the case numbers and version levels of both devices. |
| 6. What changed during startup? | CB04-06.csv · Since version 3.2, the self-test is triggered earlier during startup. The description of E7 remains unchanged. |
| 7. How often did the message occur in one shift? | CB04-07.pdf · The customer reported the fault at 10 o'clock. The message occurred three times within one shift. |
| 8. What is missing besides the known version level? | CB04-08.png · The startup log and the version level are required for the analysis. The version level has already been recorded. |
| 9. Which component was replaced in April? | CB04-09.md · Device 430 received a new control panel in April. No cable replacement is recorded. |
| 10. What does customer service ask first with E7? | CB04-10.docx · Always ask for the version number with E7. The same fault codes had different causes in the past. |
| 11. What cause was confirmed on the current device? | Not substantiated in the exercise documents. |
| 12. On which day was the current fault finally resolved? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB04-02.pdf · Service report F2

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB04-11.pdf · Unverified note · Assumption from the on-call service. Probably another cable break. The device has not yet been inspected.

**Discrepancy or missing evidence** · CB04-12.pdf · Open follow-up · Please add the next test result to the ticket. After that, a decision on further processing can be made.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

Ticket F1 reports E7 on model M4 with version 3.2. Report F2 describes E7 on M4 with version 3.1 after a cable break. A test for 3.2 is missing.

The fault code matches. For the newer version, the cause is still unknown. Service requests the test report.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Service management

**Case identifier** · Product series and version

**How do you recognize whether the new way of working helps?** · Cases with a proven solution in the first conversation

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
