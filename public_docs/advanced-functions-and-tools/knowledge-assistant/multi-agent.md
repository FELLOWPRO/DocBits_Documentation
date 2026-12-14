# How to work with multiple agents

[Which agent suits my question?](choose-the-right-agent.md)

[12 business cases for multiple agents](multi-agent-use-cases.md)

## Which documents do we still need for May?

Purchasing holds a certificate with an expiry date. Quality assurance holds a material certificate without a date. Anyone who only looks for expired documents misses the second follow-up question. Review both certificates separately and give the team a single shared list for the supplier conversation.

[Learning path and sample documents](knowledge-transfer.md)

## How two agents work on the same question

1. Download the exercise package in the learning path. Open folder 02. Read P7, Z17 and Z18. Check the data sheet to see whether both certificates are required.
2. Set up the personal agent P7 Check in thorough mode as described in the learning path. Limit its knowledge base to the three exercise files. Open a new chat and select P7 Check.
3. Copy this prompt into the chat. The two roles apply only to this prompt. You do not need two additional user accounts for it.

> Start two subagents in parallel with spawn_agent. Give both only the exercise data from this prompt. Purchasing checks Z17, Quality checks Z18. P7 requires both certificates. Z17 is valid until 30 April 2027. Z18 contains no date. The reference date is 1 May 2027. Wait for both results. For each certificate show source, finding and follow-up question. Read only. No approval and no sending. If delegation is missing, state that explicitly.

<figure><img src="../../.gitbook/assets/cb-team-work-en.png" alt="The task in the chat before you send it"><figcaption><p>The task in the chat before you send it</p></figcaption></figure>

Open the tool calls. In the test, two tasks ran at the same time. Check whether both are complete. Two headings in the answer alone do not prove delegation.

If no subtasks appear, check the mode and availability for your agent. You can also start two separate chats and combine the two findings with sources yourself.

## What should the team ask the supplier?

Z17 was valid through 30 April. By 1 May it had expired. Purchasing requests a current certificate. Z18 is missing the date. Quality assurance asks for which period the certificate applies. The agent has prepared the questions. Sending and the decision stay with the team.

In the second German test, we gave the agent only the review date and the document names. P7 Check found the expiry date in Z17.pdf and left the validity of Z18 open.

Check the source locations yourself. The data was also in the prompt. For a second attempt, leave out the date and the finding in the prompt. Does the agent deliver the same results from the PDFs? Then remove Z18 from a separate exercise copy. Now the answer must distinguish between a missing document and a missing date.

## When is splitting worth it?

For a single deadline, the chat is usually enough. Split a task when the parties involved evaluate different documents. In the pilot, check how many open points a person had to add and how long the review took including source verification.

## More cases for your team

### Tender

Sales reads the bill of quantities. Engineering checks the required values against the data sheets. For each item, have it name the requirement, the documented value and the gap. Which follow-up question must go out before the bid is submitted?

### Shift handover

Maintenance searches the fault log for the serial number. The spare parts store compares the bill of materials and the modification note. If a new seal type is listed there, the early shift gets both part numbers and the place where the change is documented.

### Law firm

One task captures claims and reservations from the opposing party's letter, the second compares the internal memo. Use folder 04. Keep the offer and the internal negotiation limit separate. Only the responsible person decides what the law firm communicates externally.

### Branch network

One agent reads the maintenance contracts for the locations, the other the service reports. Link both lists by location and asset number. Where was a travel charge billed that the contract already includes in the price?

### Succession in customer service

Have an experienced colleague describe a difficult case. One agent collects old product names from the verified handover protocol. A second searches the contract for exceptions. Give the documents from folder 01 to a deputy. Can she figure out without help why she has to ask for the serial number first?

## What should Company Brain remember?

For every review you want a short table. This preference belongs in your personal memory. The validity of Z17 belongs in the approved knowledge base. That way a deputy can check the certificate without relying on your profile.

1. Open Settings, then My Settings and My Memory. Check whether memory is active for the organization, the workspace and you personally. An individual agent can also have memory turned off.
2. Try a simple preference. Type “Remember to show me a table of open questions first when I review documents.” Check the saved entry. Confirm a suggestion only if it is accurate.
3. Open a new chat with the same account. Ask about the open points for P7. Check the presentation. Then edit or delete the test entry under My Memory. Check the entry itself to see whether it was saved.

Active profile details and preferences can influence every answer. Facts and ongoing tasks are retrieved when questions match. An archived entry can still appear in the list. With outdated answers, also check the sources and start a new chat.

Administration determines whether only explicit details are stored or conversations are condensed automatically. With semantic search enabled, a differently worded question can also match. Depending on the setting, memories already influence the search and the order of results.

<figure><img src="../../.gitbook/assets/cb-team-memo-en.png" alt="Managing memory in the test workspace. Changes to the workspace affect all members."><figcaption><p>Managing memory in the test workspace. Changes to the workspace affect all members.</p></figcaption></figure>

## Which source fits the task?

### One-off review

Attach the current file in the chat. For a scan, open the original page and compare figures and units. For an image without readable text, check whether image processing is available. The chat file picker offered PDF, DOCX, XLSX, PPTX, CSV, TXT, Markdown, HTML, JSON, XML, JPG, PNG and XMind, among others. Try one file before a bulk import. For a mind map, ask for a branch and its parent topic. Compare both with the original.

### Shared knowledge

Store approved versions as PDF or Word in a knowledge base. Keep the original and the addendum separate. Use an FAQ for recurring, editorially reviewed answers.

### Tables

For Excel or CSV, describe rows, keys, units and empty cells. Example for the maintenance list: one row per asset. The location number keeps leading zeros. An empty inspection date means unknown.

### External sources

Check the status of data sources under Settings, Organization, Functions. An enabled URL import takes over individual web pages. It does not imply continuous synchronization.

If your environment offers the respective connection, Confluence suits shared work instructions, GitLab technical documentation, Notion project notes and RSS change notifications. In our test environment, external data sources were not yet available.

Start with a shared test folder and read permissions. Change one sentence in the source. After the sync, check whether the new sentence is found and the old version is recognizable. Also test with an account without access. If the sync does not happen, use a dated export and name a responsible person.

## What is enabled in your environment?

Under Settings, Organization, Functions you see the status of every function. It applies to your organization and can differ from our test environment.

* **On:** the organization allows the function. For example, models you added yourself can be used only while **Own models** is **On**.
* **Off:** the function is offered but switched off. Check the prerequisites; an administrator can then switch it on.
* **Not available yet:** the function is not offered in your environment at this time, and you cannot switch it on.

In our test environment (checked on 14 December 2026), custom models and MCP services were on. Web search, external data sources, code environment and channels showed Not available yet. This is an example, not a promise: we do not commit to these functions, or to a specific channel or connector, for your environment. What is shown under Settings, Organization, Functions decides. A visible toggle alone does not prove a usable connection.

A channel determines where someone asks a question. A data source provides the material for the answer. Via an MCP service, an agent can call an external tool. That does not automatically mean external programs can access Company Brain.

[Administration](administration.md)
