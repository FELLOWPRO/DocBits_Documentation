# Construction · Check variation order

**Which service changed compared to the ordered scope?**

**Responsible** · Project management

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Schedule of services, change order, construction diary

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Order and item

**How do you recognize whether the new way of working helps?** · Changes without an assigned order

<figure><img src="../../../.gitbook/assets/cb12-en-CB08-flow.png" alt="Process · Construction · Check variation order"><figcaption><p>Process · Construction · Check variation order</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB08-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB08-01.pdf | Schedule of Rates B1 |
| CB08-02.pdf | Variation Order B2 |
| CB08-03.pdf | Site Diary B3 |
| CB08-04.xlsx | Item Master Data |
| CB08-05.docx | Construction Contract |
| CB08-06.csv | Unit Price List |
| CB08-07.pdf | Measurement Sheet |
| CB08-08.png | Site Meeting |
| CB08-09.md | Design Revision |
| CB08-10.docx | Handover |
| CB08-11.pdf | Unverified Invoice |
| CB08-12.pdf | Clarification Request |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
Which service changed compared to the ordered scope? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB08-files.png" alt="Quick start in the chat · Which service changed compared to the ordered scope?"><figcaption><p>Quick start in the chat · Which service changed compared to the ordered scope?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB08 · Construction** · Files 01 to 10

**CB08 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB08-kb.png" alt="CB08 · Construction"><figcaption><p>CB08 · Construction</p></figcaption></figure>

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

**Knowledge Base Description** · CB08 · Construction · Check variation order. Which service changed compared to the ordered scope? Case identifier · Order and item.

**Wiki Extraction Focus** · Which service changed compared to the ordered scope? Calculate the difference to the last order. Separate the documented quantity from the accepted billing.

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB08-wiki.png" alt="Wiki Extraction Focus · Order and item"><figcaption><p>Wiki Extraction Focus · Order and item</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
Which service changed compared to the ordered scope?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**B8 → covers → item 6**

```text
Order B8, item 6. Originally 40 m of piping were ordered. Billing is based on measured quantities.
Order B8, item 6. The agreed length increases to a total of 45 m. This version supersedes the quantity stated in B1.
On 14 May, a total of 48 m of installed piping was recorded for B8, item 6.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Order and item.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB08-extract.png" alt="Extract your own information · Order and item"><figcaption><p>Extract your own information · Order and item</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB08 A · Data source

```text
CB08 A · Check variation order
List the originally ordered quantities and the changed items separately.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB08 · Construction
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB08-A.png" alt="CB08 A · Data source · Construction"><figcaption><p>CB08 A · Data source · Construction</p></figcaption></figure>

### CB08 B · Review rule

```text
CB08 B · Check variation order
Search for the actually documented execution with date. Flag missing evidence.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB08 · Construction
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB08-B.png" alt="CB08 B · Review rule · Construction"><figcaption><p>CB08 B · Review rule · Construction</p></figcaption></figure>

### CB08 C · Cross-check

```text
CB08 C · Check variation order
Calculate the difference to the last order. Separate the documented quantity from the accepted billing. Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB08 · Construction   @CB08 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB08-C.png" alt="CB08 C · Cross-check · Construction"><figcaption><p>CB08 C · Cross-check · Construction</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
Which service changed compared to the ordered scope?
Start two subagents in parallel with spawn_agent. Use only this test data.
Order B8, item 6. Schedule B1 names 40 m. Change order B2 raises it to 45 m. Construction diary B3 documents 48 m on 14 May.
Agent A · List the originally ordered quantities and the changed items separately.
Agent B · Search for the actually documented execution with date. Flag missing evidence.
Wait for both. Link the results via Order and item. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-8.png" alt="In the chat before sending · Check variation order"><figcaption><p>In the chat before sending · Check variation order</p></figcaption></figure>

### CB08 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB08 D · Check variation order
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Order and item. CB08 A, CB08 B, CB08 C. Which service changed compared to the ordered scope?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB08 · Construction   @CB08 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB08-D.png" alt="Main agent · Order and item"><figcaption><p>Main agent · Order and item</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB08 D · Compare the new measured quantities per item with the last change order. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB08-task.png" alt="Recurring review · Construction"><figcaption><p>Recurring review · Construction</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. How many metres were originally ordered? | CB08-01.pdf · Order B8, item 6. Originally 40 m of piping were ordered. Billing is based on measured quantities. |
| 2. Which quantity applies after the variation? | CB08-02.pdf · Order B8, item 6. The agreed length increases to a total of 45 m. This version supersedes the quantity stated in B1. |
| 3. What length is documented on 14 May? | CB08-03.pdf · On 14 May, a total of 48 m of installed piping was recorded for B8, item 6. |
| 4. Which building section belongs to item 6? | CB08-04.xlsx · Item 6 belongs to the east wing. The piping in the west wing belongs to item 7. |
| 5. What does a quantity change refer to? | CB08-05.docx · A quantity change receives its own order number and a reference to the original item. |
| 6. What unit price is listed? | CB08-06.csv · For item 6, the agreed price is 22 EUR per metre. Additional measurements must be reviewed separately. |
| 7. How long is the second section? | CB08-07.pdf · For the east wing, two sections of 20 m and 28 m were measured. The measurement was carried over into B3. |
| 8. Who is to investigate the deviation? | CB08-08.png · The site manager is to clarify the deviation in the east wing. The item in the west wing remains unchanged. |
| 9. Which drawing revision accounts for the change? | CB08-09.md · Drawing revision C accounts for the revised routing of the piping. The order for the quantity is stated in B2. |
| 10. What is compared with the measured quantities? | CB08-10.docx · Always compare the last issued order with the measured quantities. File draft quotations separately. |
| 11. Which order number confirms the additional 3 m? | Not substantiated in the exercise documents. |
| 12. When was payment for the remaining quantity approved? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB08-02.pdf · Variation Order B2

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB08-11.pdf · Unverified Invoice · The draft invoice reports 8 m of additional quantity compared to the original order. B2 has not yet been taken into account.

**Discrepancy or missing evidence** · CB08-12.pdf · Clarification Request · The site manager requests documentation for the additional length. The decision on payment is still pending.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

Order B8, item 6. Schedule B1 names 40 m. Change order B2 raises it to 45 m. Construction diary B3 documents 48 m on 14 May.

The site management looks for the order for the additional 3 m. The originally ordered 40 m are the wrong basis for this difference.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Project management

**Case identifier** · Order and item

**How do you recognize whether the new way of working helps?** · Changes without an assigned order

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
