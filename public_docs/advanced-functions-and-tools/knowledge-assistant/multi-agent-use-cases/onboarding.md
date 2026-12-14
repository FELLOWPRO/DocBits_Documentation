# Human resources · Onboarding

**How does a new colleague recognize that the standard process is not enough here?**

**Responsible** · Team lead

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Verified handover, work instruction, anonymized exception cases

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Process step

**How do you recognize whether the new way of working helps?** · Exceptions correctly recognized in a blind test

<figure><img src="../../../.gitbook/assets/cb12-en-CB07-flow.png" alt="Process · Human resources · Onboarding"><figcaption><p>Process · Human resources · Onboarding</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB07-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB07-01.pdf | Work Instruction A1 |
| CB07-02.pdf | Verified Handover A2 |
| CB07-03.pdf | Exercise Case A3 |
| CB07-04.xlsx | Process Overview |
| CB07-05.docx | Onboarding Plan |
| CB07-06.csv | Role Description |
| CB07-07.pdf | Comparison Case |
| CB07-08.png | Processing Log |
| CB07-09.md | Change Note |
| CB07-10.docx | Experience Report |
| CB07-11.pdf | Old Checklist |
| CB07-12.pdf | Open Follow-up |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
How does a new colleague recognize that the standard process is not enough here? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB07-files.png" alt="Quick start in the chat · How does a new colleague recognize that the standard process is not enough here?"><figcaption><p>Quick start in the chat · How does a new colleague recognize that the standard process is not enough here?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB07 · Human resources** · Files 01 to 10

**CB07 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB07-kb.png" alt="CB07 · Human resources"><figcaption><p>CB07 · Human resources</p></figcaption></figure>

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

**Knowledge Base Description** · CB07 · Human resources · Onboarding. How does a new colleague recognize that the standard process is not enough here? Case identifier · Process step.

**Wiki Extraction Focus** · How does a new colleague recognize that the standard process is not enough here? Check when the old instruction was valid and who must confirm the deviating address.

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB07-wiki.png" alt="Wiki Extraction Focus · Process step"><figcaption><p>Wiki Extraction Focus · Process step</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
How does a new colleague recognize that the standard process is not enough here?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**E5 → requires → address verification**

```text
The replacement shipment begins with checking the delivery address against the order. The shipment is then prepared for dispatch.
If the delivery address differs, consult the team lead before dispatch. This exception was added during onboarding.
A new delivery address was reported in the morning for replacement order E5. The order still contains the previous address.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Process step.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB07-extract.png" alt="Extract your own information · Process step"><figcaption><p>Extract your own information · Process step</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB07 A · Data source

```text
CB07 A · Onboarding
Create the normal steps from the valid work instruction.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB07 · Human resources
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB07-A.png" alt="CB07 A · Data source · Human resources"><figcaption><p>CB07 A · Data source · Human resources</p></figcaption></figure>

### CB07 B · Review rule

```text
CB07 B · Onboarding
Find in the case logs the characteristics that triggered a query.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB07 · Human resources
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB07-B.png" alt="CB07 B · Review rule · Human resources"><figcaption><p>CB07 B · Review rule · Human resources</p></figcaption></figure>

### CB07 C · Cross-check

```text
CB07 C · Onboarding
Check when the old instruction was valid and who must confirm the deviating address. Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB07 · Human resources   @CB07 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB07-C.png" alt="CB07 C · Cross-check · Human resources"><figcaption><p>CB07 C · Cross-check · Human resources</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
How does a new colleague recognize that the standard process is not enough here?
Start two subagents in parallel with spawn_agent. Use only this test data.
Work instruction A1 allows reshipping after address check. Handover A2 requires a call-back for a deviating delivery address. Case A3 names a new delivery address.
Agent A · Create the normal steps from the valid work instruction.
Agent B · Find in the case logs the characteristics that triggered a query.
Wait for both. Link the results via Process step. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-7.png" alt="In the chat before sending · Onboarding"><figcaption><p>In the chat before sending · Onboarding</p></figcaption></figure>

### CB07 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB07 D · Onboarding
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Process step. CB07 A, CB07 B, CB07 C. How does a new colleague recognize that the standard process is not enough here?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB07 · Human resources   @CB07 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB07-D.png" alt="Main agent · Process step"><figcaption><p>Main agent · Process step</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB07 D · Check substitute orders for address changes and missing confirmations. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB07-task.png" alt="Recurring review · Human resources"><figcaption><p>Recurring review · Human resources</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. Which step comes before preparing the shipment? | CB07-01.pdf · The replacement shipment begins with checking the delivery address against the order. The shipment is then prepared for dispatch. |
| 2. When must the team lead be involved? | CB07-02.pdf · If the delivery address differs, consult the team lead before dispatch. This exception was added during onboarding. |
| 3. What distinguishes this case from the standard process? | CB07-03.pdf · A new delivery address was reported in the morning for replacement order E5. The order still contains the previous address. |
| 4. Who receives the request? | CB07-04.xlsx · Customer service receives the request. The shipping team processes the handover to the courier service. |
| 5. When is the exception practised? | CB07-05.docx · On the second working day, the deputy first practises a standard order and then an exception case. |
| 6. Who reviews deviations? | CB07-06.csv · The team lead reviews deviations. The deputy may only prepare the delivery after the documented confirmation. |
| 7. For which order did the addresses match? | CB07-07.pdf · For replacement order E4, both addresses matched. The team was able to prepare the shipment as normal. |
| 8. Which list contains E5? | CB07-08.png · E5 was moved to the waiting list for address clarification. No shipping label was generated. |
| 9. Under which heading is the delivery address listed? | CB07-09.md · In the new form, the address appears under Delivery. The billing address is displayed separately. |
| 10. What does the colleague check before printing? | CB07-10.docx · Especially with urgent requests, the exception is easily overlooked. The experienced colleague compares both addresses before every printout. |
| 11. Who approved the new address for E5? | Not substantiated in the exercise documents. |
| 12. Which shipment number was assigned to E5? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB07-02.pdf · Verified Handover A2

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB07-11.pdf · Old Checklist · For urgent replacement deliveries, print the label immediately. Historical version from before the introduction of the address check.

**Discrepancy or missing evidence** · CB07-12.pdf · Open Follow-up · Confirmation for E5 was requested. No shipping notification has been received yet.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

Work instruction A1 allows reshipping after address check. Handover A2 requires a call-back for a deviating delivery address. Case A3 names a new delivery address.

The new colleague recognizes the exception and clarifies the address before shipping. The team lead updates the work instruction after review.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Team lead

**Case identifier** · Process step

**How do you recognize whether the new way of working helps?** · Exceptions correctly recognized in a blind test

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
