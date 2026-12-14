# Purchasing · Supplier change

**Which components would we have to re-check for a changeover?**

**Responsible** · Purchasing and quality management

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Bill of materials, change notice, approval list

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Part and revision

**How do you recognize whether the new way of working helps?** · Parts without matching evidence

<figure><img src="../../../.gitbook/assets/cb12-en-CB01-flow.png" alt="Process · Purchasing · Supplier change"><figcaption><p>Process · Purchasing · Supplier change</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB01-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB01-01.pdf | Bill of Materials S1 |
| CB01-02.pdf | Change Notice S2 |
| CB01-03.pdf | Approval List S3 |
| CB01-04.xlsx | Article Master Record |
| CB01-05.docx | Framework Agreement |
| CB01-06.csv | Price Quotation |
| CB01-07.pdf | Goods Receipt |
| CB01-08.png | Inspection Instruction |
| CB01-09.md | Delivery Schedule |
| CB01-10.docx | Handover Note |
| CB01-11.pdf | Follow-up Inquiry to Südform |
| CB01-12.pdf | Unreviewed Draft |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
Which components would we have to re-check for a changeover? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB01-files.png" alt="Quick start in the chat · Which components would we have to re-check for a changeover?"><figcaption><p>Quick start in the chat · Which components would we have to re-check for a changeover?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB01 · Purchasing** · Files 01 to 10

**CB01 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB01-kb.png" alt="CB01 · Purchasing"><figcaption><p>CB01 · Purchasing</p></figcaption></figure>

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

**Knowledge Base Description** · CB01 · Purchasing · Supplier change. Which components would we have to re-check for a changeover? Case identifier · Part and revision.

**Wiki Extraction Focus** · Which components would we have to re-check for a changeover? Search for an approval with exactly the same revision and the same supplier. Is the old approval sufficient?

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB01-wiki.png" alt="Wiki Extraction Focus · Part and revision"><figcaption><p>Wiki Extraction Focus · Part and revision</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
Which components would we have to re-check for a changeover?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**D7/B → replaces → D7/A**

```text
Assembly group G4 contains seal D7/A. One piece is allocated per assembly.
From lot 41 onward, D7/B replaces the previous seal D7/A in G4. The drawing remains unchanged.
Only article D7 in revision A has been reviewed and approved. The approval applies to the previous supplier Nordwerk.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Part and revision.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB01-extract.png" alt="Extract your own information · Part and revision"><figcaption><p>Extract your own information · Part and revision</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB01 A · Data source

```text
CB01 A · Supplier change
Match old and new part numbers to each other. Flag unresolved matches.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB01 · Purchasing
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB01-A.png" alt="CB01 A · Data source · Purchasing"><figcaption><p>CB01 A · Data source · Purchasing</p></figcaption></figure>

### CB01 B · Review rule

```text
CB01 B · Supplier change
Determine which part number and revision each approval refers to.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB01 · Purchasing
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB01-B.png" alt="CB01 B · Review rule · Purchasing"><figcaption><p>CB01 B · Review rule · Purchasing</p></figcaption></figure>

### CB01 C · Cross-check

```text
CB01 C · Supplier change
Search for an approval with exactly the same revision and the same supplier. Is the old approval sufficient? Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB01 · Purchasing   @CB01 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB01-C.png" alt="CB01 C · Cross-check · Purchasing"><figcaption><p>CB01 C · Cross-check · Purchasing</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
Which components would we have to re-check for a changeover?
Start two subagents in parallel with spawn_agent. Use only this test data.
Bill of materials S1 lists D7/A. Change S2 replaces D7/A with D7/B. Approval S3 names only D7/A.
Agent A · Match old and new part numbers to each other. Flag unresolved matches.
Agent B · Determine which part number and revision each approval refers to.
Wait for both. Link the results via Part and revision. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-1.png" alt="In the chat before sending · Supplier change"><figcaption><p>In the chat before sending · Supplier change</p></figcaption></figure>

### CB01 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB01 D · Supplier change
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Part and revision. CB01 A, CB01 B, CB01 C. Which components would we have to re-check for a changeover?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB01 · Purchasing   @CB01 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB01-D.png" alt="Main agent · Part and revision"><figcaption><p>Main agent · Part and revision</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB01 D · Check the approval for every new revision and list unclear items. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB01-task.png" alt="Recurring review · Purchasing"><figcaption><p>Recurring review · Purchasing</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. Which revision is listed in the original bill of materials? | CB01-01.pdf · Assembly group G4 contains seal D7/A. One piece is allocated per assembly. |
| 2. From which lot is D7/B specified? | CB01-02.pdf · From lot 41 onward, D7/B replaces the previous seal D7/A in G4. The drawing remains unchanged. |
| 3. Which revision does the documented approval cover? | CB01-03.pdf · Only article D7 in revision A has been reviewed and approved. The approval applies to the previous supplier Nordwerk. |
| 4. What does the letter after the slash stand for? | CB01-04.xlsx · Seal D7 belongs to goods group 04. The letter after the slash indicates the revision. |
| 5. Who confirms the review? | CB01-05.docx · The new supplier Südform reports changes in writing before the first delivery. Quality management confirms the review for each revision. |
| 6. What minimum quantity applies to the offered price? | CB01-06.csv · Südform offers D7/B from 200 pieces at 46 EUR per piece. The delivery time is 15 working days. |
| 7. What status does the sample delivery have? | CB01-07.pdf · Five parts marked D7/B arrived with sample delivery M8. The delivery is blocked. |
| 8. What report does the laboratory procedure require? | CB01-08.png · For each new revision, the testing laboratory must prepare a material report. A dimensional comparison alone is not sufficient. |
| 9. Which line is the first changed lot intended for? | CB01-09.md · Lot 41 is scheduled for line 3. Before staging, purchasing checks the hold flag. |
| 10. What nickname does purchasing use? | CB01-10.docx · In purchasing, the article is often called Ring 7. When making inquiries to the laboratory, always state the full revision. |
| 11. When did the requested material report arrive? | Not substantiated in the exercise documents. |
| 12. Who signed off the series approval for D7/B? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB01-03.pdf · Approval List S3

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB01-11.pdf · Follow-up Inquiry to Südform · Please send the material report for D7/B. The goods receipt is waiting for written confirmation.

**Discrepancy or missing evidence** · CB01-12.pdf · Unreviewed Draft · Proposal for the monthly report. All variants of D7 are approved. This text is a draft without a signature.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

Bill of materials S1 lists D7/A. Change S2 replaces D7/A with D7/B. Approval S3 names only D7/A.

The available approval does not cover D7/B. Purchasing asks about the new revision before ordering.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Purchasing and quality management

**Case identifier** · Part and revision

**How do you recognize whether the new way of working helps?** · Parts without matching evidence

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
