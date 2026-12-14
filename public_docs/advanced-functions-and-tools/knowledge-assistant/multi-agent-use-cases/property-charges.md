# Real estate · Check operating costs

**Which service was charged twice?**

**Responsible** · Property management

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Maintenance contract, caretaker reports, invoices

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Property, period, and service

**How do you recognize whether the new way of working helps?** · Items recorded twice for follow-up review

<figure><img src="../../../.gitbook/assets/cb12-en-CB06-flow.png" alt="Process · Real estate · Check operating costs"><figcaption><p>Process · Real estate · Check operating costs</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB06-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB06-01.pdf | Maintenance contract V1 |
| CB06-02.pdf | Service report V2 |
| CB06-03.pdf | Invoice V3 |
| CB06-04.xlsx | Property register |
| CB06-05.docx | Price list |
| CB06-06.csv | Service description |
| CB06-07.pdf | Caretaker report |
| CB06-08.png | Monthly list |
| CB06-09.md | Supplement |
| CB06-10.docx | Handover note |
| CB06-11.pdf | Test draft |
| CB06-12.pdf | Query to the service provider |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
Which service was charged twice? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB06-files.png" alt="Quick start in the chat · Which service was charged twice?"><figcaption><p>Quick start in the chat · Which service was charged twice?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB06 · Real estate** · Files 01 to 10

**CB06 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB06-kb.png" alt="CB06 · Real estate"><figcaption><p>CB06 · Real estate</p></figcaption></figure>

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

**Knowledge Base Description** · CB06 · Real estate · Check operating costs. Which service was charged twice? Case identifier · Property, period, and service.

**Wiki Extraction Focus** · Which service was charged twice? Check whether a second visit is documented. Separate the irregularity from a confirmed double calculation.

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB06-wiki.png" alt="Wiki Extraction Focus · Property, period, and service"><figcaption><p>Wiki Extraction Focus · Property, period, and service</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
Which service was charged twice?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**W4 → concerns → Building B**

```text
Building B. The flat rate for maintenance W4 includes one trip to the site in March. Further visits require a separate assignment.
The technician documented a visit to Building B in March for maintenance W4. A second trip is not listed.
Building B, March. In addition to the flat rate, a trip of 85 EUR is charged for W4.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Property, period, and service.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB06-extract.png" alt="Extract your own information · Property, period, and service"><figcaption><p>Extract your own information · Property, period, and service</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB06 A · Data source

```text
CB06 A · Check operating costs
Determine the services included in the flat rate for each property.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB06 · Real estate
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB06-A.png" alt="CB06 A · Data source · Real estate"><figcaption><p>CB06 A · Data source · Real estate</p></figcaption></figure>

### CB06 B · Review rule

```text
CB06 B · Check operating costs
Match invoiced extra services to the service reports.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB06 · Real estate
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB06-B.png" alt="CB06 B · Review rule · Real estate"><figcaption><p>CB06 B · Review rule · Real estate</p></figcaption></figure>

### CB06 C · Cross-check

```text
CB06 C · Check operating costs
Check whether a second visit is documented. Separate the irregularity from a confirmed double calculation. Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB06 · Real estate   @CB06 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB06-C.png" alt="CB06 C · Cross-check · Real estate"><figcaption><p>CB06 C · Cross-check · Real estate</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
Which service was charged twice?
Start two subagents in parallel with spawn_agent. Use only this test data.
Building B in March. Contract V1 includes the travel charge for maintenance W4. Report V2 confirms W4. Invoice V3 additionally charges 85 EUR for travel.
Agent A · Determine the services included in the flat rate for each property.
Agent B · Match invoiced extra services to the service reports.
Wait for both. Link the results via Property, period, and service. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-6.png" alt="In the chat before sending · Check operating costs"><figcaption><p>In the chat before sending · Check operating costs</p></figcaption></figure>

### CB06 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB06 D · Check operating costs
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Property, period, and service. CB06 A, CB06 B, CB06 C. Which service was charged twice?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB06 · Real estate   @CB06 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB06-D.png" alt="Main agent · Property, period, and service"><figcaption><p>Main agent · Property, period, and service</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB06 D · Check per property and month which site visit is already included in the flat rate. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB06-task.png" alt="Recurring review · Real estate"><figcaption><p>Recurring review · Real estate</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. Which trip is included in the flat rate? | CB06-01.pdf · Building B. The flat rate for maintenance W4 includes one trip to the site in March. Further visits require a separate assignment. |
| 2. How many trips does the report document? | CB06-02.pdf · The technician documented a visit to Building B in March for maintenance W4. A second trip is not listed. |
| 3. What amount is charged additionally? | CB06-03.pdf · Building B, March. In addition to the flat rate, a trip of 85 EUR is charged for W4. |
| 4. What identifier does Building B carry? | CB06-04.xlsx · Building B belongs to the Lindenhof property. The property identifier is B04. |
| 5. What does a separately commissioned trip cost? | CB06-05.docx · A separately commissioned additional trip costs 85 EUR. The order must state the reason. |
| 6. How are spare parts billed? | CB06-06.csv · Maintenance W4 includes the visual inspection and an entry in the equipment log. Spare parts are listed separately. |
| 7. Which activity is recorded in the caretaker report? | CB06-07.pdf · The caretaker opened the technical room for the maintenance service. The visit was recorded under W4. |
| 8. Which activity belongs to Building C? | CB06-08.png · W4 at Building B and W5 at Building C are recorded for March. The activities belong to different properties. |
| 9. From which month does the change apply? | CB06-09.md · A new flat rate applies from April. For March, the previous agreement remains valid. |
| 10. Which three attributes must be cross-checked? | CB06-10.docx · Before a follow-up query, check property, month and maintenance number together. Trip prices alone are not proof of double billing. |
| 11. Who commissioned a second trip? | Not substantiated in the exercise documents. |
| 12. When was a credit note received? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB06-01.pdf · Maintenance contract V1

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB06-11.pdf · Test draft · In the draft, the trip for W4 was marked as an additional trip. No separate order is attached to the draft.

**Discrepancy or missing evidence** · CB06-12.pdf · Query to the service provider · Please assign the trip item to a visit. No reply has been recorded so far.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

Building B in March. Contract V1 includes the travel charge for maintenance W4. Report V2 confirms W4. Invoice V3 additionally charges 85 EUR for travel.

The management clarifies the 85 EUR with the service provider. The link to W4 justifies a query, not yet a deduction.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Property management

**Case identifier** · Property, period, and service

**How do you recognize whether the new way of working helps?** · Items recorded twice for follow-up review

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
