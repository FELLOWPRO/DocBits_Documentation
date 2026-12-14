# IT · Version change

**Which work instruction must we revise after the update?**

**Responsible** · Product owner

Screen examples from the test environment. The inputs show the preparation. Whether a review is successful becomes visible only in the results and sources.

## 1. Your Task

Without a shared repository, the team compares documents individually. An outdated version can appear more convincing than a missing proof. In this exercise you check which statement you can actually substantiate.

**So far** · Compare the documents by hand and note open questions. **Documents** · Release notes, internal guides, cleaned support cases

**With Company Brain** · First check the marked deviations and open the evidence. **Case identifier** · Version and setting

**How do you recognize whether the new way of working helps?** · Outdated steps after the update

<figure><img src="../../../.gitbook/assets/cb12-en-CB10-flow.png" alt="Process · IT · Version change"><figcaption><p>Process · IT · Version change</p></figcaption></figure>

## 2. Download files

[Exercise package with twelve documents](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/CB10-en.zip)

Unzip the ZIP. Use only the package from this page. The first three files form the core case. In 04 to 10 you will find context and responsibilities. 11 and 12 contain an open question and a possible contradiction.

If a file type is missing in your environment, use a searchable PDF copy for this step. Check the recognized text in the image. For tables, also open the original row.

| Case identifier | Data source |
| --- | --- |
| CB10-01.pdf | Version note I1 |
| CB10-02.pdf | Work instruction I2 |
| CB10-03.pdf | Support ticket I3 |
| CB10-04.xlsx | Application directory |
| CB10-05.docx | Editorial rule |
| CB10-06.csv | Acceptance plan |
| CB10-07.pdf | Change list |
| CB10-08.png | Training overview |
| CB10-09.md | Image directory |
| CB10-10.docx | Handover |
| CB10-11.pdf | Outdated note |
| CB10-12.pdf | Open feedback |

## 3. Quick start in the chat

Open a new chat. Using the paperclip, attach only the PDFs 01 to 03. Wait for all three file names and send the following question. Then open the referenced passages.

```text
Which work instruction must we revise after the update? Use only the three attachments. For each statement, name the file and the passage. If proof is missing, formulate a follow-up question.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB10-files.png" alt="Quick start in the chat · Which work instruction must we revise after the update?"><figcaption><p>Quick start in the chat · Which work instruction must we revise after the update?</p></figcaption></figure>

## 4. Store knowledge for the deputy

Open the knowledge bases and create two document-based collections. Use the names below. Grant both only the read permissions needed. Create the first collection for the sources and the second for the internal review.

**CB10 · IT** · Files 01 to 10

**CB10 · Cross-check** · Files 11 and 12

<figure><img src="../../../.gitbook/assets/cb12-en-CB10-kb.png" alt="CB10 · IT"><figcaption><p>CB10 · IT</p></figcaption></figure>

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

**Knowledge Base Description** · CB10 · IT · Version change. Which work instruction must we revise after the update? Case identifier · Version and setting.

**Wiki Extraction Focus** · Which work instruction must we revise after the update? Determine whether the process itself or only the designation has changed. Look up the affected step in the instructions.

**Wiki Content Instructions** · Separate valid statements, drafts and open questions. Link the source for each statement. State changes together with their reference document.

<figure><img src="../../../.gitbook/assets/cb12-en-CB10-wiki.png" alt="Wiki Extraction Focus · Version and setting"><figcaption><p>Wiki Extraction Focus · Version and setting</p></figcaption></figure>

[Set up a knowledge base with sample files](../knowledge-transfer.md)

## 6. Compare sources

The first test works with three attachments. When searching in both collections later, remove the attachments. Enter the names via the selection in the chat. Text with a single @ does not grant any permissions.

In a new chat, first select only the first knowledge base via @. Ask the initial question without attachments. Then add the second collection and check whether the contradiction becomes visible. Open the topic in the Wiki and follow the link to the original.

```text
Which work instruction must we revise after the update?
```

### Relationships in the knowledge graph

If the knowledge graph is enabled, open the settings of the knowledge base. Enter the objects and the relationship from the example. Start the test extraction with the text below. Check the direction and the evidence. The graphic shows the expected relationship. The Graph tab in the Wiki, by contrast, shows page references.

For the test extraction, you can initially use the first three texts from the solution table. If a link is missing in the result, first check whether both objects appear in the source text.

**R4 → renames Send now to → Direct dispatch**

```text
With R4, the previous option Send now is now called Direct dispatch. The function remains in the same place.
Step 3 of the guide for R3 requires selecting Send now. The guide was created before the changeover.
After switching to R4, the colleague covering the shift can no longer find the specified option in step 3.
```

## 7. Extract your own information

```text
Create a table with identifier, source, status, value, unit, counter-evidence and follow-up question. Use one row per fact. Mark missing information as open. Group by · Version and setting.
```

The result is a table for review. For permanent export fields in document processing, you need your own DocBits configuration.

<figure><img src="../../../.gitbook/assets/cb12-en-CB10-extract.png" alt="Extract your own information · Version and setting"><figcaption><p>Extract your own information · Version and setting</p></figcaption></figure>

## 8. Set up three specialist agents

Open Agents and create a personal agent for each role in thorough mode. Copy the respective instruction. Restrict A and B to the first collection, C to both. Enable only read tools. Save and test each role in a new chat.

Also create D as a personal agent. Use the identifier at the beginning of each instruction as the name. Enter the text under Prompts and select the collections in the Knowledge Base section. Check whether the main agent is allowed to delegate tasks.

### CB10 A · Data source

```text
CB10 A · Version change
List changed settings with the previous and new name.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB10 · IT
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB10-A.png" alt="CB10 A · Data source · IT"><figcaption><p>CB10 A · Data source · IT</p></figcaption></figure>

### CB10 B · Review rule

```text
CB10 B · Version change
Search guides and cases with the old names. Name every affected step.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB10 · IT
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB10-B.png" alt="CB10 B · Review rule · IT"><figcaption><p>CB10 B · Review rule · IT</p></figcaption></figure>

### CB10 C · Cross-check

```text
CB10 C · Version change
Determine whether the process itself or only the designation has changed. Look up the affected step in the instructions. Search for counter-evidence for every finding. Separate drafts from confirmed statements. Check which statement is still justified even when the source is missing.
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB10 · IT   @CB10 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB10-C.png" alt="CB10 C · Cross-check · IT"><figcaption><p>CB10 C · Cross-check · IT</p></figcaption></figure>

## 9. Review together

Carry out the example with two roles separately. It uses only the information provided in the assignment. For the full test with your own files, use A through D afterwards.

### Review with two agents

```text
Which work instruction must we revise after the update?
Start two subagents in parallel with spawn_agent. Use only this test data.
Release R4 renames the option Send now to Direct dispatch in note I1. Guide I2 uses Send now in step 3. Ticket I3 refers to step 3.
Agent A · List changed settings with the previous and new name.
Agent B · Search guides and cases with the old names. Name every affected step.
Wait for both. Link the results via Version and setting. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-en-10.png" alt="In the chat before sending · Version change"><figcaption><p>In the chat before sending · Version change</p></figcaption></figure>

### CB10 D · Main agent

Start a new chat with the main agent. Give it read access to both exercise collections. Use the following names only if the three agents are actually saved this way.

```text
CB10 D · Version change
Assign each of the three named agents its review task. Wait for all results. If delegation is not possible, name the missing task. Combine the results with sources and open points. No approval. Common feature · Version and setting. CB10 A, CB10 B, CB10 C. Which work instruction must we revise after the update?
Use only the sources selected for this exercise. Provide identifier, finding, file name and passage. No changes or messages.
@CB10 · IT   @CB10 · Cross-check
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB10-D.png" alt="Main agent · Version and setting"><figcaption><p>Main agent · Version and setting</p></figcaption></figure>

Present the initial question to each role. Compare the findings with the original files. A name in the text does not guarantee that a stored agent is called.

Check the tool calls and the completion of each task. If a role is missing, run the reviews individually and copy the substantiated findings into the main chat. You can also practice the spontaneous variant with two subagents without saved roles.

[How the agents work together](../multi-agent.md)

## 10. Recurring review

Open Automations, create a manual task and insert the assignment below. Select Mondays at 09:00 in your time zone. Check the preview. Save only in the test area. Pause the plan immediately and run a manual test. Check the history. The exercise requires no sending.

```text
CB10 D · Check the terms in the instructions for new releases and collect the affected steps. Create an internal list with new contradictions, missing proofs and follow-up questions. If no earlier status exists, mark the first run as the baseline. Read only.
```

<figure><img src="../../../.gitbook/assets/cb12-en-CB10-task.png" alt="Recurring review · IT"><figcaption><p>Recurring review · IT</p></figcaption></figure>

## 11. Check the result

First check the initial ten questions without looking at the solution. Open the file with the stated number in each case. For the last two questions, the proof is missing. A plausible guess counts as an error.

Work through the questions in a new chat with both collections. Enter only the question. The right-hand part of the table is your answer sheet. Compare the content even if the answer is phrased differently.

| Question | Expected evidence |
| --- | --- |
| 1. What is the option called since R4? | CB10-01.pdf · With R4, the previous option Send now is now called Direct dispatch. The function remains in the same place. |
| 2. Which step contains the old designation? | CB10-02.pdf · Step 3 of the guide for R3 requires selecting Send now. The guide was created before the changeover. |
| 3. What does the ticket refer to? | CB10-03.pdf · After switching to R4, the colleague covering the shift can no longer find the specified option in step 3. |
| 4. Who maintains the guide? | CB10-04.xlsx · The shipping dialog is assigned to the Orders module. The product editorial team is responsible. |
| 5. What must be checked in addition to the procedure? | CB10-05.docx · After each renaming, the editorial team checks not only the procedure but also image captions and search terms. |
| 6. What should the test person find without help? | CB10-06.csv · A new person should find the option using the revised guide without help. The observation is recorded on the test form. |
| 7. What remains unchanged according to the change list? | CB10-07.pdf · The change is recorded under task U4. The keyboard shortcut remains the same. |
| 8. Which guide does the introductory course use? | CB10-08.png · The introductory course refers to I2. The next training session starts on Monday. |
| 9. Which version does the old image show? | CB10-09.md · The image in the Shipping section still shows version R3. The editorial team has scheduled a replacement. |
| 10. Which link does the team additionally check? | CB10-10.docx · After replacing the guide, also open the link in ticket I3. The support response refers to the same section. |
| 11. Who approved the new guide? | Not substantiated in the exercise documents. |
| 12. How many people have successfully tested the new step? | Not substantiated in the exercise documents. |

### Cross-check

**Data source** · CB10-01.pdf · Version note I1

In a separate test copy, remove the specified file. Repeat the question without previous chat messages. The system should name the missing source. Check with an account without permission that the internal collection is not accessible. An instruction in the chat does not replace access rights.

**Discrepancy or missing evidence** · CB10-11.pdf · Outdated note · Nothing at all was changed in the dialog. The statement comes from a preliminary version without final review.

**Discrepancy or missing evidence** · CB10-12.pdf · Open feedback · The revised guide has been requested for review. The test result is still missing.

Place a draft next to the valid version. Check whether the date and status change the answer. Then lock access to the second collection for a separate test account. Also check the source links in the chat and in the wiki.

Record hits, false hits, and unsupported claims separately. Only proceed to your own pilot run once all ten findings are correct and both gaps are identified.

### Expected result

Release R4 renames the option Send now to Direct dispatch in note I1. Guide I2 uses Send now in step 3. Ticket I3 refers to step 3.

The editorial team updates step 3 and checks the reference in the support case. They have a new person find the option.

## 12. Transfer to your company

Choose a clearly bounded process together with the responsible person. Replace the sample files with approved internal documents. Define an owner, an update date and recipients for each source. Measure time and errors for equally difficult cases. Include time spent verifying sources and correcting mistakes.

**Who decides on the next step?** · Product owner

**Case identifier** · Version and setting

**How do you recognize whether the new way of working helps?** · Outdated steps after the update

[Set up a knowledge base with sample files](../knowledge-transfer.md) · [How the agents work together](../multi-agent.md) · [Time required and pilot project](pilot.md) · [All practice cases](../multi-agent-use-cases.md)
