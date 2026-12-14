# Logistics · Transport damage

**At which handover point is the first deviation documented?**

**Responsible** · Claims team

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Packing list, bill of lading, goods receipt protocol, image descriptions

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Shipment number and time

**How do you recognize whether the new way of working helps?** · Time until the complete evidence file

<figure><img src="../../../.gitbook/assets/cb12-en-CB09-flow.png" alt="Process · Logistics · Transport damage"><figcaption><p>Process · Logistics · Transport damage</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB09-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB09-01.pdf | Packing List P1 |
| CB09-02.pdf | Consignment Note P2 |
| CB09-03.pdf | Goods Receipt P3 |
| CB09-04.xlsx | Shipment Register |
| CB09-05.docx | Transport Order |
| CB09-06.csv | Packing Specification |
| CB09-07.pdf | Photo Description |
| CB09-08.png | Checklist |
| CB09-09.md | Damage Report |
| CB09-10.docx | Shift Handover |
| CB09-11.pdf | Unconfirmed Message |
| CB09-12.pdf | Open Investigation |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
At which handover point is the first deviation documented? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB09-files.png" alt="Quick start in the chat · At which handover point is the first deviation documented?"><figcaption><p>Quick start in the chat · At which handover point is the first deviation documented?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB09 · Logistics** · Files 01 to 10

**CB09 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB09-kb.png" alt="CB09 · Logistics"><figcaption><p>CB09 · Logistics</p></figcaption></figure>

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

**Knowledge Base Description** · CB09 · Logistics · Transport damage. At which handover point is the first deviation documented? Case identifier · Shipment number and time.

**Wiki Extraction Focus** · At which handover point is the first deviation documented? Sort all counts by time. Check whether the exact point of loss can be derived from the last confirmed quantity.

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB09-wiki.png" alt="Wiki Extraction Focus · Shipment number and time"><figcaption><p>Wiki Extraction Focus · Shipment number and time</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
At which handover point is the first deviation documented?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**S9 → contains at departure → 12 cartons**

```text
Shipment S9 was packed at 08:00 with 12 cartons. The packing station reported no visible damage.
Shipment S9 was accepted at 09:00 with 12 cartons. No shortage was noted at handover.
At the destination, a total of 11 cartons were counted for S9 at 14:00. The goods receipt recorded the discrepancy.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Shipment number and time.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB09-extract.png" alt="Extract your own information · Shipment number and time"><figcaption><p>Extract your own information · Shipment number and time</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB09 A · Data source

```text
CB09 A · Transport damage
Create a timeline per shipment number with quantity and condition.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB09 · Logistics
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB09-A.png" alt="CB09 A · Data source · Logistics"><figcaption><p>CB09 A · Data source · Logistics</p></figcaption></figure>

### CB09 B · Review rule

```text
CB09 B · Transport damage
Check the first deviation and list all gaps in the handover chain. Do not derive liability.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB09 · Logistics
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB09-B.png" alt="CB09 B · Review rule · Logistics"><figcaption><p>CB09 B · Review rule · Logistics</p></figcaption></figure>

### CB09 C · Cross-check

```text
CB09 C · Transport damage
Sort all counts by time. Check whether the exact point of loss can be derived from the last confirmed quantity. Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB09 · Logistics   @CB09 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB09-C.png" alt="CB09 C · Cross-check · Logistics"><figcaption><p>CB09 C · Cross-check · Logistics</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
At which handover point is the first deviation documented?
Start two subagents in parallel with spawn_agent. Use only this test data.
Shipment S9. Packing list P1 names 12 cartons at 08:00. Bill of lading P2 names 12 at 09:00. Goods receipt P3 counts 11 at 14:00. An intermediate check is missing.
Agent A · Create a timeline per shipment number with quantity and condition.
Agent B · Check the first deviation and list all gaps in the handover chain. Do not derive liability.
Wait for both. Link the results via Shipment number and time. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-9.png" alt="In the chat before sending · Transport damage"><figcaption><p>In the chat before sending · Transport damage</p></figcaption></figure>

### CB09 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB09 D · Transport damage
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Shipment number and time. CB09 A, CB09 B, CB09 C. At which handover point is the first deviation documented?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB09 · Logistics   @CB09 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB09-D.png" alt="Main agent · Shipment number and time"><figcaption><p>Main agent · Shipment number and time</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB09 D · Report new quantity differences per shipment and the last complete count. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB09-task.png" alt="Recurring review · Logistics"><figcaption><p>Recurring review · Logistics</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. How many cartons does the packing station report? | CB09-01.pdf · Shipment S9 was packed at 08:00 with 12 cartons. The packing station reported no visible damage. |
| 2. When was S9 accepted by the transport service? | CB09-02.pdf · Shipment S9 was accepted at 09:00 with 12 cartons. No shortage was noted at handover. |
| 3. How many cartons were counted at the destination? | CB09-03.pdf · At the destination, a total of 11 cartons were counted for S9 at 14:00. The goods receipt recorded the discrepancy. |
| 4. Which order belongs to S9? | CB09-04.xlsx · Shipment S9 runs from the east warehouse to the west warehouse. The order reference is K21. |
| 5. Which depot is planned for the transshipment? | CB09-05.docx · A transshipment at Depot Mitte is planned for S9. The handover receipt must be assigned to the record. |
| 6. What counts as a counting unit? | CB09-06.csv · One carton equals one counting unit. Pallets are recorded separately. |
| 7. Which side of the pallet is missing in the photo? | CB09-07.pdf · The photo from the packing station shows sealed cartons. The back of the pallet is not visible. A complete count is not possible from the image. |
| 8. Which receipt is missing between departure and arrival? | CB09-08.png · Documents P1, P2 and P3 are available. The intermediate receipt from the depot is missing. |
| 9. What triggered the inspection process? | CB09-09.md · The goods receipt opened an inspection process at 14:00 due to the shortage. No damage to the contents is documented. |
| 10. Which location should logistics contact? | CB09-10.docx · Logistics should request the handover receipt from the depot. The time of discovery must be separated from the time of loss. |
| 11. At what time was the carton actually lost? | Not substantiated in the exercise documents. |
| 12. Who caused the loss? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB09-02.pdf · Consignment Note P2

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB09-11.pdf · Unconfirmed Message · A carton is allegedly missing since departure. The message contains no counting evidence.

**Discrepancy or missing evidence** · CB09-12.pdf · Open Investigation · The investigation into shipment S9 is ongoing. The documents do not contain an assignment of responsibility.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

Shipment S9. Packing list P1 names 12 cartons at 08:00. Bill of lading P2 names 12 at 09:00. Goods receipt P3 counts 11 at 14:00. An intermediate check is missing.

The first documented shortage is one carton at 14:00. Logistics requests the handover receipt. The time of the loss remains open.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Claims team

**Case identifier** · Shipment number and time

**How do you recognize whether the new way of working helps?** · Time until the complete evidence file

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
