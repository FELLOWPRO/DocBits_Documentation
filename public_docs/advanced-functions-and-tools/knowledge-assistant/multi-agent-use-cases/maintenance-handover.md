# Maintenance · Capture knowledge before retirement

**Which of the two identical-looking pumps was rebuilt?**

**Responsible** · Shift supervisor

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Handover protocol, maintenance log, spare parts list

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Serial number

**How do you recognize whether the new way of working helps?** · Follow-up questions from the deputy until the right part is selected

### Secure experiential knowledge before retirement

Ask an experienced person to talk through a difficult case aloud. Ask about nicknames, exceptions, warning signs and the last reliable source. Also record when they ask for help. Have the specialist confirm the record.

Six months before the handover, record recurring decisions. Three months before, the deputy handles a case independently. In the last month, the team closes knowledge gaps, checks the permissions and assigns a responsible person for each guide.

<figure><img src="../../../.gitbook/assets/cb12-en-CB02-flow.png" alt="Process · Maintenance · Capture knowledge before retirement"><figcaption><p>Process · Maintenance · Capture knowledge before retirement</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB02-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB02-01.pdf | Handover Record H1 |
| CB02-02.pdf | Maintenance Log H2 |
| CB02-03.pdf | Spare Parts Catalog H3 |
| CB02-04.xlsx | Asset Register |
| CB02-05.docx | Maintenance Contract |
| CB02-06.csv | Work Instruction |
| CB02-07.pdf | Stock Inventory |
| CB02-08.png | Fault Report |
| CB02-09.md | Change Record |
| CB02-10.docx | Expert Interview |
| CB02-11.pdf | Follow-up Inquiry from the Deputy |
| CB02-12.pdf | Old Stock List |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
Which of the two identical-looking pumps was rebuilt? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB02-files.png" alt="Quick start in the chat · Which of the two identical-looking pumps was rebuilt?"><figcaption><p>Quick start in the chat · Which of the two identical-looking pumps was rebuilt?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB02 · Maintenance** · Files 01 to 10

**CB02 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB02-kb.png" alt="CB02 · Maintenance"><figcaption><p>CB02 · Maintenance</p></figcaption></figure>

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

**Knowledge Base Description** · CB02 · Maintenance · Capture knowledge before retirement. Which of the two identical-looking pumps was rebuilt? Case identifier · Serial number.

**Wiki Extraction Focus** · Which of the two identical-looking pumps was rebuilt? Check whether the historical stock list still matches the retrofitted mounting. Separate the required parts from the parts actually installed.

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB02-wiki.png" alt="Wiki Extraction Focus · Serial number"><figcaption><p>Wiki Extraction Focus · Serial number</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
Which of the two identical-looking pumps was rebuilt?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**P7-13 → requires after retrofit → D8**

```text
P7-12 and P7-13 are located in Hall 2. Both are called Blue Seven in maintenance. The difference is not visible from the housing.
On 14 May, the mounting of pump P7-13 was modified. On P7-12, only the oil level was checked.
Pumps with a modified mounting require seal D8. With an unmodified mounting, D7 is specified.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Serial number.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB02-extract.png" alt="Extract your own information · Serial number"><figcaption><p>Extract your own information · Serial number</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB02 A · Data source

```text
CB02 A · Capture knowledge before retirement
Search for nicknames and their serial numbers. Name doubtful cases.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB02 · Maintenance
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB02-A.png" alt="CB02 A · Data source · Maintenance"><figcaption><p>CB02 A · Data source · Maintenance</p></figcaption></figure>

### CB02 B · Review rule

```text
CB02 B · Capture knowledge before retirement
Match each serial number to the last documented rebuild and the matching spare part.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB02 · Maintenance
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB02-B.png" alt="CB02 B · Review rule · Maintenance"><figcaption><p>CB02 B · Review rule · Maintenance</p></figcaption></figure>

### CB02 C · Cross-check

```text
CB02 C · Capture knowledge before retirement
Check whether the historical stock list still matches the retrofitted mounting. Separate the required parts from the parts actually installed. Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB02 · Maintenance   @CB02 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB02-C.png" alt="CB02 C · Cross-check · Maintenance"><figcaption><p>CB02 C · Cross-check · Maintenance</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
Which of the two identical-looking pumps was rebuilt?
Start two subagents in parallel with spawn_agent. Use only this test data.
Handover H1 names P7-12 and P7-13. Maintenance log H2 records the rebuild of P7-13. According to H3, only the rebuilt pump needs D8 instead of D7.
Agent A · Search for nicknames and their serial numbers. Name doubtful cases.
Agent B · Match each serial number to the last documented rebuild and the matching spare part.
Wait for both. Link the results via Serial number. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-2.png" alt="In the chat before sending · Capture knowledge before retirement"><figcaption><p>In the chat before sending · Capture knowledge before retirement</p></figcaption></figure>

### CB02 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB02 D · Capture knowledge before retirement
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Serial number. CB02 A, CB02 B, CB02 C. Which of the two identical-looking pumps was rebuilt?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB02 · Maintenance   @CB02 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB02-D.png" alt="Main agent · Serial number"><figcaption><p>Main agent · Serial number</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB02 D · Check new retrofits against the stock list and handover. Name missing installation records. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB02-task.png" alt="Recurring review · Maintenance"><figcaption><p>Recurring review · Maintenance</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. Which units carry the same nickname? | CB02-01.pdf · P7-12 and P7-13 are located in Hall 2. Both are called Blue Seven in maintenance. The difference is not visible from the housing. |
| 2. Which pump was modified? | CB02-02.pdf · On 14 May, the mounting of pump P7-13 was modified. On P7-12, only the oil level was checked. |
| 3. Which seal belongs to the modified mounting? | CB02-03.pdf · Pumps with a modified mounting require seal D8. With an unmodified mounting, D7 is specified. |
| 4. Where is P7-13 located? | CB02-04.xlsx · P7-12 is at location West and P7-13 at location East. The serial number is on the nameplate. |
| 5. Who selects the parts? | CB02-05.docx · For the pumps in Hall 2, the workshop team handles parts selection. Customer service confirms the appointment. |
| 6. Who helps when the nameplate is illegible? | CB02-06.csv · Before ordering, the serial number and the modification note must be compared. If the nameplate is illegible, the shift supervisor is responsible. |
| 7. How many D8 seals are in the bin? | CB02-07.pdf · Four seals D7 and two seals D8 are stored in bin B6. The stock was counted on Monday. |
| 8. At which location did the fault occur? | CB02-08.png · A leak was reported at location East after a shift change. A root cause analysis is still pending. |
| 9. What operation number does the modification have? | CB02-09.md · The modification was documented under operation U9. The workshop countersigned the entry in the maintenance log. |
| 10. Which list does not yet know about the conversion? | CB02-10.docx · Before my retirement I want to document an exception. The old stock list only knows D7. I therefore check the serial number first and then the maintenance log. |
| 11. Who completed the replacement? | Not substantiated in the exercise documents. |
| 12. How long did P7-13 run trouble-free after the last replacement? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB02-02.pdf · Maintenance Log H2

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB02-11.pdf · Follow-up Inquiry from the Deputy · Is the new seal already installed? The last handover record is missing feedback on this.

**Discrepancy or missing evidence** · CB02-12.pdf · Old Stock List · D7 is specified for all blue pumps. Status before the conversion. This list contains no serial numbers.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

Handover H1 names P7-12 and P7-13. Maintenance log H2 records the rebuild of P7-13. According to H3, only the rebuilt pump needs D8 instead of D7.

P7-13 needs D8. The deputy checks the serial number on the device before ordering the part.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Shift supervisor

**Case identifier** · Serial number

**How do you recognize whether the new way of working helps?** · Follow-up questions from the deputy until the right part is selected

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
