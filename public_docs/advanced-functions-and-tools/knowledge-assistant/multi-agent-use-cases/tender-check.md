# Sales · Tender

**Which item may we not yet offer as a binding commitment?**

**Responsible** · Sales management

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Schedule of services, product data sheets, addenda

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Item and unit

**How do you recognize whether the new way of working helps?** · Open requirements before bid submission

<figure><img src="../../../.gitbook/assets/cb12-en-CB03-flow.png" alt="Process · Sales · Tender"><figcaption><p>Process · Sales · Tender</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB03-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB03-01.pdf | Schedule of Performance T1 |
| CB03-02.pdf | Product Data Sheet T2 |
| CB03-03.pdf | Addendum T3 |
| CB03-04.xlsx | Item List |
| CB03-05.docx | Participation Conditions |
| CB03-06.csv | Cost Calculation |
| CB03-07.pdf | Inquiry to Engineering |
| CB03-08.png | Checklist |
| CB03-09.md | Schedule |
| CB03-10.docx | Meeting Note |
| CB03-11.pdf | Draft Offer |
| CB03-12.pdf | Open Bidder Question |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
Which item may we not yet offer as a binding commitment? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB03-files.png" alt="Quick start in the chat · Which item may we not yet offer as a binding commitment?"><figcaption><p>Quick start in the chat · Which item may we not yet offer as a binding commitment?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB03 · Sales** · Files 01 to 10

**CB03 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB03-kb.png" alt="CB03 · Sales"><figcaption><p>CB03 · Sales</p></figcaption></figure>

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

**Knowledge Base Description** · CB03 · Sales · Tender. Which item may we not yet offer as a binding commitment? Case identifier · Item and unit.

**Wiki Extraction Focus** · Which item may we not yet offer as a binding commitment? Calculate the gap to the requirement. Show which change affects the performance limit.

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB03-wiki.png" alt="Wiki Extraction Focus · Item and unit"><figcaption><p>Wiki Extraction Focus · Item and unit</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
Which item may we not yet offer as a binding commitment?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**V5 → reaches → 55 l/min**

```text
Item 14 requires at least 60 liters per minute. The value must be substantiated for the offered equipment type.
Model V5 achieves 55 liters per minute at the required operating point. No measurement is available for higher values.
The equipment color changes from grey to blue. All other requirements from T1 remain in effect.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Item and unit.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB03-extract.png" alt="Extract your own information · Item and unit"><figcaption><p>Extract your own information · Item and unit</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB03 A · Data source

```text
CB03 A · Tender
Extract all mandatory requirements with item number and unit.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB03 · Sales
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB03-A.png" alt="CB03 A · Data source · Sales"><figcaption><p>CB03 A · Data source · Sales</p></figcaption></figure>

### CB03 B · Review rule

```text
CB03 B · Tender
Search the approved product data sheets for the documented value and the unit.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB03 · Sales
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB03-B.png" alt="CB03 B · Review rule · Sales"><figcaption><p>CB03 B · Review rule · Sales</p></figcaption></figure>

### CB03 C · Cross-check

```text
CB03 C · Tender
Calculate the gap to the requirement. Show which change affects the performance limit. Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB03 · Sales   @CB03 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB03-C.png" alt="CB03 C · Cross-check · Sales"><figcaption><p>CB03 C · Cross-check · Sales</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
Which item may we not yet offer as a binding commitment?
Start two subagents in parallel with spawn_agent. Use only this test data.
Item 14 requires at least 60 liters per minute according to T1. Data sheet T2 documents 55 liters per minute. Addendum T3 changes only the color.
Agent A · Extract all mandatory requirements with item number and unit.
Agent B · Search the approved product data sheets for the documented value and the unit.
Wait for both. Link the results via Item and unit. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-3.png" alt="In the chat before sending · Tender"><figcaption><p>In the chat before sending · Tender</p></figcaption></figure>

### CB03 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB03 D · Tender
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Item and unit. CB03 A, CB03 B, CB03 C. Which item may we not yet offer as a binding commitment?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB03 · Sales   @CB03 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB03-D.png" alt="Main agent · Item and unit"><figcaption><p>Main agent · Item and unit</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB03 D · Compare new supplementary agreements with item 14. Report gaps in the datasheet. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB03-task.png" alt="Recurring review · Sales"><figcaption><p>Recurring review · Sales</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. What minimum performance does item 14 require? | CB03-01.pdf · Item 14 requires at least 60 liters per minute. The value must be substantiated for the offered equipment type. |
| 2. What performance is substantiated for V5? | CB03-02.pdf · Model V5 achieves 55 liters per minute at the required operating point. No measurement is available for higher values. |
| 3. What does the addendum change? | CB03-03.pdf · The equipment color changes from grey to blue. All other requirements from T1 remain in effect. |
| 4. How many units does item 14 cover? | CB03-04.xlsx · Item 14 covers three pumps with individual connections. The performance must be demonstrated per unit. |
| 5. Where must deviations be listed? | CB03-05.docx · Deviations must be listed individually in the covering letter. The offer must include the data sheet. |
| 6. Which service is excluded from the price? | CB03-06.csv · 1200 EUR per unit has been calculated for V5. Assembly is not included. |
| 7. What does sales require before submission? | CB03-07.pdf · Can a second product series be offered? Sales requires a test report before submitting the offer. |
| 8. Who checks the flow rate? | CB03-08.png · Engineering checks the flow rate. Sales verifies the completeness of the offer. |
| 9. When is the internal review planned? | CB03-09.md · Internal review on 7 June. Submission of documents on 10 June. |
| 10. Which alternative is under discussion? | CB03-10.docx · An alternative unit V6 was discussed. Its suitability has not yet been reviewed. |
| 11. What is the confirmed measured value for V6? | Not substantiated in the exercise documents. |
| 12. When was the deviation approved by the client? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB03-02.pdf · Product Data Sheet T2

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB03-11.pdf · Draft Offer · V5 meets all requirements. This statement is based on an estimate and has not yet been reviewed by engineering.

**Discrepancy or missing evidence** · CB03-12.pdf · Open Bidder Question · May a different operating point be offered? An answer is still pending.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

Item 14 requires at least 60 liters per minute according to T1. Data sheet T2 documents 55 liters per minute. Addendum T3 changes only the color.

Item 14 is short by 5 liters per minute. Sales clarifies an alternative before promising the performance.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Sales management

**Case identifier** · Item and unit

**How do you recognize whether the new way of working helps?** · Open requirements before bid submission

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
