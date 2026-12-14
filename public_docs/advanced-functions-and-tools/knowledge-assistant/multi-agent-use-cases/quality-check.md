# Quality · Recurring deviation

**Was the corrective action checked on the next batch?**

**Responsible** · Quality management

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Inspection reports, action list, follow-up report

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Batch and action ID

**How do you recognize whether the new way of working helps?** · Actions without documented follow-up check

<figure><img src="../../../.gitbook/assets/cb12-en-CB11-flow.png" alt="Process · Quality · Recurring deviation"><figcaption><p>Process · Quality · Recurring deviation</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB11-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB11-01.pdf | Test report Q1 |
| CB11-02.pdf | Measures log Q2 |
| CB11-03.pdf | Follow-up report Q3 |
| CB11-04.xlsx | Batch register |
| CB11-05.docx | Test agreement |
| CB11-06.csv | Test plan |
| CB11-07.pdf | Maintenance entry |
| CB11-08.png | Sample list |
| CB11-09.md | Change note |
| CB11-10.docx | Handover |
| CB11-11.pdf | Unreviewed monthly report |
| CB11-12.pdf | Open approval |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
Was the corrective action checked on the next batch? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB11-files.png" alt="Quick start in the chat · Was the corrective action checked on the next batch?"><figcaption><p>Quick start in the chat · Was the corrective action checked on the next batch?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB11 · Quality** · Files 01 to 10

**CB11 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB11-kb.png" alt="CB11 · Quality"><figcaption><p>CB11 · Quality</p></figcaption></figure>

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

**Knowledge Base Description** · CB11 · Quality · Recurring deviation. Was the corrective action checked on the next batch? Case identifier · Batch and action ID.

**Wiki Extraction Focus** · Was the corrective action checked on the next batch? Distinguish the completion of work from proof of effectiveness. Check the field for Q9.

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB11-wiki.png" alt="Wiki Extraction Focus · Batch and action ID"><figcaption><p>Wiki Extraction Focus · Batch and action ID</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
Was the corrective action checked on the next batch?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**M2 → concerns → Q8**

```text
Batch Q8, measure M2. The filter must be replaced by 15 June. A measured value is required for the next batch.
The filter replacement for Q8 was reported as completed on 12 June. The effectiveness is being verified separately.
In the report for batch Q9, the measured value field is empty. The sample is scheduled for testing.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Batch and action ID.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB11-extract.png" alt="Extract your own information · Batch and action ID"><figcaption><p>Extract your own information · Batch and action ID</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB11 A · Data source

```text
CB11 A · Recurring deviation
Determine the agreed action and the target date for each deviation.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB11 · Quality
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB11-A.png" alt="CB11 A · Data source · Quality"><figcaption><p>CB11 A · Data source · Quality</p></figcaption></figure>

### CB11 B · Review rule

```text
CB11 B · Recurring deviation
Search the follow-up report for proof of effectiveness. A closure note alone is not enough.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB11 · Quality
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB11-B.png" alt="CB11 B · Review rule · Quality"><figcaption><p>CB11 B · Review rule · Quality</p></figcaption></figure>

### CB11 C · Cross-check

```text
CB11 C · Recurring deviation
Distinguish the completion of work from proof of effectiveness. Check the field for Q9. Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB11 · Quality   @CB11 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB11-C.png" alt="CB11 C · Cross-check · Quality"><figcaption><p>CB11 C · Cross-check · Quality</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
Was the corrective action checked on the next batch?
Start two subagents in parallel with spawn_agent. Use only this test data.
Batch Q8, action M2. Report Q1 requires a filter change by 15 June. Q2 reports it done on 12 June. For follow-up batch Q9, Q3 is missing a measured value.
Agent A · Determine the agreed action and the target date for each deviation.
Agent B · Search the follow-up report for proof of effectiveness. A closure note alone is not enough.
Wait for both. Link the results via Batch and action ID. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-11.png" alt="In the chat before sending · Recurring deviation"><figcaption><p>In the chat before sending · Recurring deviation</p></figcaption></figure>

### CB11 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB11 D · Recurring deviation
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Batch and action ID. CB11 A, CB11 B, CB11 C. Was the corrective action checked on the next batch?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB11 · Quality   @CB11 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB11-D.png" alt="Main agent · Batch and action ID"><figcaption><p>Main agent · Batch and action ID</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB11 D · Check the measured value of the follow-up lot for completed measures. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB11-task.png" alt="Recurring review · Quality"><figcaption><p>Recurring review · Quality</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. By when is the replacement scheduled? | CB11-01.pdf · Batch Q8, measure M2. The filter must be replaced by 15 June. A measured value is required for the next batch. |
| 2. When was the measure reported as completed? | CB11-02.pdf · The filter replacement for Q8 was reported as completed on 12 June. The effectiveness is being verified separately. |
| 3. Which entry is missing in the follow-up report? | CB11-03.pdf · In the report for batch Q9, the measured value field is empty. The sample is scheduled for testing. |
| 4. On which line were both batches manufactured? | CB11-04.xlsx · Q9 directly follows Q8. Both batches were manufactured on line 4. |
| 5. What must be available for completion? | CB11-05.docx · A measured value and an assessment are required to complete the effectiveness test. |
| 6. Who assesses the result? | CB11-06.csv · The laboratory performs the measurement. Quality assurance assesses the result. |
| 7. Which insert was installed? | CB11-07.pdf · Insert F8 was installed during the filter replacement. The maintenance entry documents only the execution. |
| 8. Which sample belongs to Q9? | CB11-08.png · The sample for Q9 carries the identifier L6. The list contains no laboratory value. |
| 9. Which two statuses must be maintained separately? | CB11-09.md · Since June, the measures list distinguishes between executed and effective. Both fields must be maintained separately. |
| 10. Which document must be requested for an empty measurement field? | CB11-10.docx · For empty measurement fields, the quality team requests the laboratory protocol. An empty field is not a zero value. |
| 11. Which measured value was determined for Q9? | Not substantiated in the exercise documents. |
| 12. Who finally confirmed the effectiveness? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB11-03.pdf · Follow-up report Q3

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB11-11.pdf · Unreviewed monthly report · M2 is effective. This statement was taken from the completed-status note. No measurement is attached.

**Discrepancy or missing evidence** · CB11-12.pdf · Open approval · The final assessment is awaiting the laboratory documents. A confirmation is missing.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

Batch Q8, action M2. Report Q1 requires a filter change by 15 June. Q2 reports it done on 12 June. For follow-up batch Q9, Q3 is missing a measured value.

The filter change is documented. Quality assurance requests the measured value for Q9 before confirming effectiveness.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Quality management

**Case identifier** · Batch and action ID

**How do you recognize whether the new way of working helps?** · Actions without documented follow-up check

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
