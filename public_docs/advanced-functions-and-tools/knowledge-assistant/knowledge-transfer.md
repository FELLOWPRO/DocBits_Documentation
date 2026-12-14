# Learning Path · Passing On Knowledge

## When the Most Experienced Colleague Leaves

On Friday, the service manager retires. On Monday, a customer asks when they can expect a reply about the "Blue Seven". The new colleague knows neither the nickname nor the exception in the service contract.

Receipt capture, for example, can take the invoice number, the price, and the article number from an invoice. For the reply to the customer, you need three more pieces of information from three other documents. What is the machine officially called? Which addendum affects it? What detail is missing from the report? That is exactly what you practise here.

Experience that exists only in one person's head cannot be searched. Before the handover, document a real exception case. Ask: How did you recognise the problem? Which rule does not apply here? Who did you ask? Where is the evidence? Have the specialist review the protocol before filing it.

[Download exercise package · twelve fictitious PDFs in four folders](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/Company-Brain-12-en.zip)

Open the download folder. On Windows, right-click the ZIP and choose "Extract All"; on a Mac, double-click it. For the first attempt, the three PDFs in folder 01 are enough. Do not use real customer records for the exercise.

The following screenshots show the test environment. The documents and names are fictitious. Always verify the details against the original.

## Your first answer in five steps

1. Open Company Brain, then the Chat. Start a new conversation.
2. Click on the paperclip. Select H1, H2, and H3 from folder 01. Check the three file names.
3. Copy the question below into the input field and click the arrow to send.

> On 8 December 2026, the customer reports a failure of the "Blue Seven" without a serial number. Which product is meant? What response time do the contract and the addendum state? What must I clarify before making a commitment? Substantiate every statement with the file name.

<figure><img src="../../.gitbook/assets/cb-course-first-en.png" alt="Open the question with the corresponding sample files and check the locations found."><figcaption><p>Open the question with the corresponding sample files and check the locations found.</p></figcaption></figure>

**4.** Open the originals. H1 assigns "Blue Seven" to product P7. H2 states five working days. H3 shortens the response time for P7 to two working days from 1 November 2026, provided the serial number was sent along.

**5.** The report contains no serial number. Ask for it first. Do not promise a repair date. The addendum only states the time until the reply. Without H3, the exception cannot be substantiated.

The handover test is passed if a substitute can name the product, the document, the exception, and the next step without help. Note the time required and any open questions. Complete the protocol wherever the substitute still had to guess.

## From a Single Chat to the Knowledge of Multiple Teams

A knowledge base is a curated collection of documents. Define the boundaries according to reading permissions and responsibilities. In the example, service and purchasing need access to different documents. Only someone allowed to view both can carry out the joint review.

1. Under Knowledge bases, create a document-based collection "Service P7" for H1. Include the terms P7 and SV-41 in the description. The service management is responsible.
2. Create a second collection "SV-41" for H2 and H3. Keep the original and the addendum separate. Add the contract number, version date, and approval for each file. Purchasing reviews new versions.
3. Only after choosing the indexing, upload the files into the respective collection. Wait until processing is complete. Open a new chat. Using @, select only Service P7 first and ask the question again. A substantiated contractual deadline is still missing.
4. Open another chat and select both collections using @. Compare the passages found in H1, H2, and H3. If a source is missing, check the selection, reading permissions, processing, and the spelling of P7. A shared search scope does not automatically merge the collections into a single graph.
5. After the personnel change, the new service manager takes over maintenance. With every addendum, purchasing reviews the same sample question again. Mark superseded versions and record from which date the new rule applies.

## Setting Up the First Knowledge Base

**Knowledge Base Type**

Choose the document-based type for contracts, reports, and data sheets. For editorially maintained question-answer pairs, such as frequently asked questions about onboarding, the FAQ type is suitable. The type determines what you store. The search strategy determines how you work with it later.

**RAG Search**

RAG searches for text passages matching the question and passes them to the language model. Use it for figures and exact wording. Ask, for example, which condition Addendum 2 states. Read the entire clause with the exception in the original.

**Wiki Search**

The wiki generates linked topic pages. Someone unfamiliar with P7 can navigate from the product to the supplier and to the certificates. A wiki page bundles knowledge. To make a commitment, open the linked source.

Under Advanced, you can choose both methods for a new document-based collection. Also enable automatic page creation if new documents should supplement the wiki. Make the choice before the first upload. Once collections are populated, the indexing strategy is locked.

<figure><img src="../../.gitbook/assets/cb-course-index-en.png" alt="Select documents as the source for search and Wiki"><figcaption><p>Select documents as the source for search and Wiki</p></figcaption></figure>

**Extraction Granularity**

Start with Standard. Focused keeps the wiki compact and prioritises main topics. Comprehensive extraction picks up more secondary terms. Try this with a parts list that has many variants. Compare using three questions whether new pages help or only bring additional hits.

**Knowledge Base Description**

Describe the content, target audience, time period, and boundaries of the collection. The description helps with selection. It does not grant access permissions.

> P7: Datasheet and certificates from Demo Nord. For questions about documentation requirements and missing data.

**Wiki Extraction Focus**

Define which subject-specific terms should be searched for. Name concrete objects and their identifiers.

> Suppliers, part numbers, certificates, expiry dates, responsible roles, and exceptions.

**Wiki Content Instructions**

Describe here the structure of the generated page. Rules for facts and sources remain in effect.

> One page per product with a brief summary, open items, and supporting documents. Separate technical data, contractual commitments, and practical experience.

<figure><img src="../../.gitbook/assets/cb-course-focus-en.png" alt="Three separate fields for page structure, extraction focus and description"><figcaption><p>Three separate fields for page structure, extraction focus and description</p></figcaption></figure>

## Ensuring an Exception Is Found Together with Its Rule

**Document kind**

The document type is a preset for text splitting. It does not create a new DocBits evidence type or export fields. Start with Standard for mixed documents. For scanned letters, check the recognised text first. For manuals, test long reports; for price lists, tables; and for clauses, contracts. Individual values can be adjusted.

**Chunking Strategy**

Automatic selects a splitting method per document. For numbered contract chapters, test headings; for clearly structured reports, structure; and for continuous text without sections, length. Open the preview. Search for "two working days". Is the condition with the serial number still visible?

<figure><img src="../../.gitbook/assets/cb-course-chunks-en.png" alt="Document type, splitting and overlap in the editor"><figcaption><p>Document type, splitting and overlap in the editor</p></figcaption></figure>

If the sentence end is missing, try increasing the overlap or test parent and child sections. Small sections help with finding, while the larger surrounding section provides the context. Always change only one value and compare the same question before and after processing.

## When Are the Advanced Settings Worth It?

<figure><img src="../../.gitbook/assets/cb-course-advanced-en.png" alt="Options for questions, tags and the description"><figcaption><p>Options for questions, tags and the description</p></figcaption></figure>

**AI Question Generation**

The model generates possible questions for each section. Test this when customers use different words than the manual. Processing takes longer. Check with and without this option whether the question "When will service respond?" finds the clause on response time.

**Automatic Tagging**

First create tags such as contract, addendum, and service. After processing, the model selects matching existing tags. No tags are created or deleted. An additional model call is incurred. Check samples.

**Auto-generate knowledge base description**

For frequently changing holdings, the description can be updated from document profiles when files are added, removed, or re-summarised. Merging does not require a model. A small model call is only made when the overall result changes.

**Table Metadata Instructions**

For CSV or Excel files, describe the meaning of the columns, units, and empty cells. This information helps with summarisation and search. Example of a service overview:

> One row corresponds to one report. ID is the case number, SN the serial number. Response time is stated in working days. An empty completion date means open. Numbers with leading zeros are identifiers.

## Extracting Your Own Information and Connections

Start with the desired result. For SV-41, you need the product, contract version, response time, prerequisite, and source. Use the following question for a one-off list. An answer in the chat does not create permanent fields in invoice processing.

> Create one row per rule from H2 and H3 with product, valid-from date, response time, condition, and file. Distinguish the basic rule from the exception. Write "open" for missing details. Do not derive a repair deadline.

For recurring relationship queries, administration must enable the knowledge graph for the organisation. Then open the settings of the exercise knowledge base, expand the options, and open the knowledge graph. Enable entity and relationship extraction only for the selected collection.

Enter the required objects as the extraction instruction. In the example, these are supplier, product, and certificate with identifier. Enter the relationship types "supplies" and "requires" individually and select each suggestion. Insert this test text and start the extraction.

> Pump P7 from Demo Nord requires two certificates. These are test certificate Z17 and material certificate Z18.

Compare the relationship list with the text. Three rows are correct: Demo Nord supplies P7. P7 requires Z17. P7 requires Z18. Check the direction. The test shows the extraction from the example text. For existing documents, plan a rebuild of the index with the responsible person. Check the effort and scope beforehand.

The Graph tab next to the wiki shows references between wiki pages. The relationship list of the knowledge graph contains factual statements from texts. A link between two pages does not yet prove a supply obligation.

## From the data sheet to the weekly checklist

The purchasing officer knows the certificates for P7 by heart. Her deputy should be able to carry out the same check on Monday. In this exercise, three documents first produce a substantiated answer and then a reusable checklist.

Open folder 02 from the exercise package. Attach P7, Z17 and Z18 to a new chat. Ask this question and then read the two original certificates.

> Which certificates does P7 need in May 2027? Use only the three PDFs. Name in two lines one source each, the expiry date or its absence, and the next follow-up question.

Z17 is still valid on 1 April 2027. For May you need a renewed certificate. Z18 does not state a period. Have the validity confirmed. A missing value does not prove expiry.

Create a new document-based knowledge base for P7 for the review. Select RAG and Wiki together. Enable automatic page creation. Save the collection. Use the button for adding documents to add the three PDFs and confirm the processing.

Wait until the documents have been processed. The Wiki may still be in progress even though the chat is already returning hits. Open the Wiki, search for P7 and open the page with the required certificates. Check the data sheet under the sources. The names and language of the generated pages may differ from your example.

<figure><img src="../../.gitbook/assets/cb-course-wiki-en.png" alt="From the topic page to the P7 data sheet"><figcaption><p>From the topic page to the P7 data sheet</p></figcaption></figure>

Switch to the graph next to the Wiki. Hover over Demo Nord. Which pages are connected? Open the page for P7 and check the linked source before drawing a conclusion.

<figure><img src="../../.gitbook/assets/cb-course-map-en.png" alt="Links between the pages of the exercise Wiki"><figcaption><p>Links between the pages of the exercise Wiki</p></figcaption></figure>

## Handing the check over to an agent

Open Agents and create your own agent. Select the mode for thorough research and the hybrid type with Wiki and RAG. Name it P7 Check. Add this review task to the instructions provided.

> Check in the selected knowledge base which certificates the P7 datasheet requires. State the source, validity, and next step for each certificate. Distinguish missing data from expired certificates. Read only.

Switch to the knowledge base in the agent. Select only the exercise collection for P7. Check the read tools and save. This review requires neither write access nor external services.

<figure><img src="../../.gitbook/assets/cb-course-agent-en.png" alt="Only the exercise knowledge base is selected"><figcaption><p>Only the exercise knowledge base is selected</p></figcaption></figure>

Open a new chat. Use the button below the input field to select P7 Check. Ask the question from the exercise without attachments. Check Z17 and Z18 against the sources. If a certificate is missing, first check the agent's access and the processing status.

## Testing a recurring task

Open Automations, create a new task and select the manual configuration. Enter a name. Name the agent directly in the task text. For the exercise, keep the month fixed so that you can compare the results.

> Create a list of open items for May 2027. Assign P7 Check. Read P7, Z17, and Z18. State the source, date, and follow-up question for each certificate. Mark a missing date as open. No approval decision, no changes, no sending.

<figure><img src="../../.gitbook/assets/cb-course-task-en.png" alt="Testing a recurring task"><figcaption><p>Testing a recurring task</p></figcaption></figure>

Under Schedule, select weekly, Monday, 09:00 and the team's time zone. Check the preview. Under Execution, select read-only access and a new conversation per run.

<figure><img src="../../.gitbook/assets/cb-course-plan-en.png" alt="Weekly schedule with a preview of the upcoming runs"><figcaption><p>Weekly schedule with a preview of the upcoming runs</p></figcaption></figure>

Save the task. A new schedule can be active immediately. Open the task and pause the schedule for the test. Use the button for immediate execution and confirm the manual run. Then open the entry in the history and read the conversation.

In the first test, the assistant should have assessed the validity in its conclusion. This run failed because of the missing date in Z18. In the second test, the task was to create a list of open questions. The run was successful. The list has now been created; the validity of Z18 remains open.

Before going live, replace the exercise month with a rolling period, for example the next 30 days. Check read permissions, notifications and who is responsible for follow-up questions. Only activate the schedule after reviewing the manual result.

## Comparing the invoice and the purchase order

Start a new chat. Attach the three PDFs from folder 03. Compare the quantity first and then the price per unit.

> Compare the three PDFs. What discrepancy exists between the agreement, the purchase order, and the invoice for D7? Show quantity, price, and net total in a short table with source.

<figure><img src="../../.gitbook/assets/cb-course-bill-en.png" alt="Open the question with the corresponding sample files and check the locations found."><figcaption><p>Open the question with the corresponding sample files and check the locations found.</p></figcaption></figure>

20 units at 48 euros cost 960 euros. The invoice states 52 euros per unit and therefore 1,040 euros. Before approving, check whether a price change of four euros per unit was authorised. None of the three files documents a change.

## Where the First Exercise Pays Off Outside of Accounting

* HR and Substitutes · Secure handover protocols, role descriptions, and anonymised exception cases. Have the substitute resolve a rare case and identify the responsible contact. Confidential personnel files remain separate.

* Maintenance · Link fault logs, service reports, and spare parts lists by serial number. Which part was actually used during the last comparable failure? Check the model variant before ordering.

* Sales · Compare the quotation, meeting notes, scope of services, and signed addendum. Which special service was only discussed? Flag open commitments before the customer meeting.

* Construction and Project Management · Compare the construction diary, plan revision, change order, and acceptance protocol. Which change affects component B7? Record the order and the executed version side by side.

* Quality · Connect inspection reports, complaints, corrective action protocols, and supplier certificates by article and batch. Which measure was agreed and where is the proof of effectiveness missing?

* IT and Support · Collect approved fault reports, release notes, and operating manuals. Ask for the last documented solution for the same version. Remove access credentials before filing.

* Law Firm · Separate files by mandate and authorisation. Compare the legal brief, the opposing party's offer, and the internal memo. What actually happened, and what was only discussed internally?

These are possible workflows. Before uploading, check format, readability, approval, and access. A conversation only becomes a usable source through a reviewed protocol. For plans and photos, you need a readable description when the decisive information is not available as text.

[Law firm and contract review](industry-templates/legal-and-contracts.md)

The four folders each contain three PDF files. The exercise with the service contract is a suggestion you can follow. The two automation runs were started manually using the German-language originals.
