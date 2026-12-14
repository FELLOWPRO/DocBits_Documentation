# 12 business cases for multiple agents

Which task costs your team time every week? Pick a case and try it first with the made-up details in the brief. You do not need your own files for this.

## Which task would you like to solve?

Select your area below. The short cases work directly in the chat. On the linked exercise pages you will find files, roles and control questions for working with your own knowledge bases.

| Practice Workshop | Question | Metric |
| --- | --- | --- |
| [Purchasing](multi-agent-use-cases/supplier-change.md) | Which components would we have to re-check for a changeover? | Parts without matching evidence |
| [Maintenance](multi-agent-use-cases/maintenance-handover.md) | Which of the two identical-looking pumps was rebuilt? | Follow-up questions from the deputy until the right part is selected |
| [Sales](multi-agent-use-cases/tender-check.md) | Which item may we not yet offer as a binding commitment? | Open requirements before bid submission |
| [Service](multi-agent-use-cases/service-diagnosis.md) | Does the new fault have the same cause as the last one? | Cases with a proven solution in the first conversation |
| [Law firm](multi-agent-use-cases/legal-offers.md) | Which amounts were actually offered? | Drafts wrongly classified as an offer |
| [Real estate](multi-agent-use-cases/property-charges.md) | Which service was charged twice? | Items recorded twice for follow-up review |
| [Human resources](multi-agent-use-cases/onboarding.md) | How does a new colleague recognize that the standard process is not enough here? | Exceptions correctly recognized in a blind test |
| [Construction](multi-agent-use-cases/construction-changes.md) | Which service changed compared to the ordered scope? | Changes without an assigned order |
| [Logistics](multi-agent-use-cases/freight-handover.md) | At which handover point is the first deviation documented? | Time until the complete evidence file |
| [IT](multi-agent-use-cases/it-instructions.md) | Which work instruction must we revise after the update? | Outdated steps after the update |
| [Quality](multi-agent-use-cases/quality-check.md) | Was the corrective action checked on the next batch? | Actions without documented follow-up check |
| [Customer care](multi-agent-use-cases/customer-promises.md) | Which promises from the last conversation are still open? | Promises with unclear status |

[All twelve exercise packages (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/main/public_docs/.gitbook/assets/Company-Brain-en-144.zip) · [Time required and pilot project](multi-agent-use-cases/pilot.md)

## Start with two agents

1. Open a new chat in Company Brain. Under the input field, select the agent for thorough research. Copy the entire brief of one example into the input field and send it.
2. Open the tool calls and check whether both subtasks are complete. Two paragraphs alone do not prove delegation. If the function is missing, run the two checks in separate chats and compare the results yourself.

The screenshots show all or part of the task. Copy the full text from the code block. The supplier change example also shows a real response from the test environment. Compare your findings with the expected results. Your team decides what to approve.

[How the agents work together](multi-agent.md) · [Set up a knowledge base with sample files](knowledge-transfer.md)

## 1. Purchasing · Supplier change

Which components would we have to re-check for a changeover?

**Documents for the hands-on test** · Bill of materials, change notice, approval list

**Copy this prompt**

```text
Which components would we have to re-check for a changeover?
Start two subagents in parallel with spawn_agent. Use only this test data.
Bill of materials S1 lists D7/A. Change S2 replaces D7/A with D7/B. Approval S3 names only D7/A.
Agent A · Match old and new part numbers to each other. Flag unresolved matches.
Agent B · Determine which part number and revision each approval refers to.
Wait for both. Link the results via Part and revision. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-1.png" alt="Supplier change · In the chat before sending"><figcaption><p>Supplier change · In the chat before sending</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-workshop-en-13.png" alt="Actual response from the supplier change test. The approval lists only D7/A."><figcaption><p>Actual response from the supplier change test. The approval lists only D7/A.</p></figcaption></figure>

**Expected result** · The available approval does not cover D7/B. Purchasing asks about the new revision before ordering.

* Responsible · Purchasing and quality management
* Metric · Parts without matching evidence

## 2. Maintenance · Capture knowledge before retirement

Which of the two identical-looking pumps was rebuilt?

**Documents for the hands-on test** · Handover protocol, maintenance log, spare parts list

**Copy this prompt**

```text
Which of the two identical-looking pumps was rebuilt?
Start two subagents in parallel with spawn_agent. Use only this test data.
Handover H1 names P7-12 and P7-13. Maintenance log H2 records the rebuild of P7-13. According to H3, only the rebuilt pump needs D8 instead of D7.
Agent A · Search for nicknames and their serial numbers. Name doubtful cases.
Agent B · Match each serial number to the last documented rebuild and the matching spare part.
Wait for both. Link the results via Serial number. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-2.png" alt="Capture knowledge before retirement · In the chat before sending"><figcaption><p>Capture knowledge before retirement · In the chat before sending</p></figcaption></figure>

**Expected result** · P7-13 needs D8. The deputy checks the serial number on the device before ordering the part.

* Responsible · Shift supervisor
* Metric · Follow-up questions from the deputy until the right part is selected

## 3. Sales · Tender

Which item may we not yet offer as a binding commitment?

**Documents for the hands-on test** · Schedule of services, product data sheets, addenda

**Copy this prompt**

```text
Which item may we not yet offer as a binding commitment?
Start two subagents in parallel with spawn_agent. Use only this test data.
Item 14 requires at least 60 liters per minute according to T1. Data sheet T2 documents 55 liters per minute. Addendum T3 changes only the color.
Agent A · Extract all mandatory requirements with item number and unit.
Agent B · Search the approved product data sheets for the documented value and the unit.
Wait for both. Link the results via Item and unit. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-3.png" alt="Tender · In the chat before sending"><figcaption><p>Tender · In the chat before sending</p></figcaption></figure>

**Expected result** · Item 14 is short by 5 liters per minute. Sales clarifies an alternative before promising the performance.

* Responsible · Sales management
* Metric · Open requirements before bid submission

## 4. Service · Complaint

Does the new fault have the same cause as the last one?

**Documents for the hands-on test** · Fault tickets, release notes, field reports

**Copy this prompt**

```text
Does the new fault have the same cause as the last one?
Start two subagents in parallel with spawn_agent. Use only this test data.
Ticket F1 reports E7 on model M4 with version 3.2. Report F2 describes E7 on M4 with version 3.1 after a cable break. A test for 3.2 is missing.
Agent A · Compare symptoms, product series, and software version. Treat similarities as hints.
Agent B · Check which actions were documented for exactly this version and whether the fault recurred.
Wait for both. Link the results via Product series and version. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-4.png" alt="Complaint · In the chat before sending"><figcaption><p>Complaint · In the chat before sending</p></figcaption></figure>

**Expected result** · The fault code matches. For the newer version, the cause is still unknown. Service requests the test report.

* Responsible · Service management
* Metric · Cases with a proven solution in the first conversation

## 5. Law firm · Prepare for settlement talks

Which amounts were actually offered?

**Documents for the hands-on test** · Lawyer's letter, draft, internal memo from one client matter

**Copy this prompt**

```text
Which amounts were actually offered?
Start two subagents in parallel with spawn_agent. Use only this test data.
File L7 from 12 May. Letter L1 offers 8200 EUR subject to approval. Draft L2 names 9000 EUR. Internal memo L3 names 9500 EUR.
Agent A · List only statements from the opposing side with amount, reservation, date, and source location.
Agent B · Assign each amount to a source. Separate internal limits, draft, and received letter.
Wait for both. Link the results via Case reference and document status. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-5.png" alt="Prepare for settlement talks · In the chat before sending"><figcaption><p>Prepare for settlement talks · In the chat before sending</p></figcaption></figure>

**Expected result** · Only 8200 EUR comes from the opposing side's letter. The firm checks the condition attached to the offer and keeps the internal limit out of the reply.

* Responsible · Responsible lawyer
* Metric · Drafts wrongly classified as an offer

## 6. Real estate · Check operating costs

Which service was charged twice?

**Documents for the hands-on test** · Maintenance contract, caretaker reports, invoices

**Copy this prompt**

```text
Which service was charged twice?
Start two subagents in parallel with spawn_agent. Use only this test data.
Building B in March. Contract V1 includes the travel charge for maintenance W4. Report V2 confirms W4. Invoice V3 additionally charges 85 EUR for travel.
Agent A · Determine the services included in the flat rate for each property.
Agent B · Match invoiced extra services to the service reports.
Wait for both. Link the results via Property, period, and service. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-6.png" alt="Check operating costs · In the chat before sending"><figcaption><p>Check operating costs · In the chat before sending</p></figcaption></figure>

**Expected result** · The management clarifies the 85 EUR with the service provider. The link to W4 justifies a query, not yet a deduction.

* Responsible · Property management
* Metric · Items recorded twice for follow-up review

## 7. Human resources · Onboarding

How does a new colleague recognize that the standard process is not enough here?

**Documents for the hands-on test** · Verified handover, work instruction, anonymized exception cases

**Copy this prompt**

```text
How does a new colleague recognize that the standard process is not enough here?
Start two subagents in parallel with spawn_agent. Use only this test data.
Work instruction A1 allows reshipping after address check. Handover A2 requires a call-back for a deviating delivery address. Case A3 names a new delivery address.
Agent A · Create the normal steps from the valid work instruction.
Agent B · Find in the case logs the characteristics that triggered a query.
Wait for both. Link the results via Process step. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-7.png" alt="Onboarding · In the chat before sending"><figcaption><p>Onboarding · In the chat before sending</p></figcaption></figure>

**Expected result** · The new colleague recognizes the exception and clarifies the address before shipping. The team lead updates the work instruction after review.

* Responsible · Team lead
* Metric · Exceptions correctly recognized in a blind test

## 8. Construction · Check variation order

Which service changed compared to the ordered scope?

**Documents for the hands-on test** · Schedule of services, change order, construction diary

**Copy this prompt**

```text
Which service changed compared to the ordered scope?
Start two subagents in parallel with spawn_agent. Use only this test data.
Order B8, item 6. Schedule B1 names 40 m. Change order B2 raises it to 45 m. Construction diary B3 documents 48 m on 14 May.
Agent A · List the originally ordered quantities and the changed items separately.
Agent B · Search for the actually documented execution with date. Flag missing evidence.
Wait for both. Link the results via Order and item. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-8.png" alt="Check variation order · In the chat before sending"><figcaption><p>Check variation order · In the chat before sending</p></figcaption></figure>

**Expected result** · The site management looks for the order for the additional 3 m. The originally ordered 40 m are the wrong basis for this difference.

* Responsible · Project management
* Metric · Changes without an assigned order

## 9. Logistics · Transport damage

At which handover point is the first deviation documented?

**Documents for the hands-on test** · Packing list, bill of lading, goods receipt protocol, image descriptions

**Copy this prompt**

```text
At which handover point is the first deviation documented?
Start two subagents in parallel with spawn_agent. Use only this test data.
Shipment S9. Packing list P1 names 12 cartons at 08:00. Bill of lading P2 names 12 at 09:00. Goods receipt P3 counts 11 at 14:00. An intermediate check is missing.
Agent A · Create a timeline per shipment number with quantity and condition.
Agent B · Check the first deviation and list all gaps in the handover chain. Do not derive liability.
Wait for both. Link the results via Shipment number and time. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-9.png" alt="Transport damage · In the chat before sending"><figcaption><p>Transport damage · In the chat before sending</p></figcaption></figure>

**Expected result** · The first documented shortage is one carton at 14:00. Logistics requests the handover receipt. The time of the loss remains open.

* Responsible · Claims team
* Metric · Time until the complete evidence file

## 10. IT · Version change

Which work instruction must we revise after the update?

**Documents for the hands-on test** · Release notes, internal guides, cleaned support cases

**Copy this prompt**

```text
Which work instruction must we revise after the update?
Start two subagents in parallel with spawn_agent. Use only this test data.
Release R4 renames the option Send now to Direct dispatch in note I1. Guide I2 uses Send now in step 3. Ticket I3 refers to step 3.
Agent A · List changed settings with the previous and new name.
Agent B · Search guides and cases with the old names. Name every affected step.
Wait for both. Link the results via Version and setting. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-10.png" alt="Version change · In the chat before sending"><figcaption><p>Version change · In the chat before sending</p></figcaption></figure>

**Expected result** · The editorial team updates step 3 and checks the reference in the support case. They have a new person find the option.

* Responsible · Product owner
* Metric · Outdated steps after the update

## 11. Quality · Recurring deviation

Was the corrective action checked on the next batch?

**Documents for the hands-on test** · Inspection reports, action list, follow-up report

**Copy this prompt**

```text
Was the corrective action checked on the next batch?
Start two subagents in parallel with spawn_agent. Use only this test data.
Batch Q8, action M2. Report Q1 requires a filter change by 15 June. Q2 reports it done on 12 June. For follow-up batch Q9, Q3 is missing a measured value.
Agent A · Determine the agreed action and the target date for each deviation.
Agent B · Search the follow-up report for proof of effectiveness. A closure note alone is not enough.
Wait for both. Link the results via Batch and action ID. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-11.png" alt="Recurring deviation · In the chat before sending"><figcaption><p>Recurring deviation · In the chat before sending</p></figcaption></figure>

**Expected result** · The filter change is documented. Quality assurance requests the measured value for Q9 before confirming effectiveness.

* Responsible · Quality management
* Metric · Actions without documented follow-up check

## 12. Customer care · Contract renewal

Which promises from the last conversation are still open?

**Documents for the hands-on test** · Meeting minutes, contract, addendum, service report

**Copy this prompt**

```text
Which promises from the last conversation are still open?
Start two subagents in parallel with spawn_agent. Use only this test data.
Customer K4. Minutes K1 name the wish for daily support. Addendum K2 confirms weekly reports. Proof of delivery K3 contains only the monthly report.
Agent A · Distinguish customer wish, verbal statement, and written confirmed promise.
Agent B · Check which written promises have proof of delivery.
Wait for both. Link the results via Customer ID and service. Name evidence and open questions. Read only. If delegation is not possible, say so.
```

<figure><img src="../../.gitbook/assets/cb-workshop-en-12.png" alt="Contract renewal · In the chat before sending"><figcaption><p>Contract renewal · In the chat before sending</p></figcaption></figure>

**Expected result** · The account manager asks about the weekly reports. For daily support, there is only a wish here.

* Responsible · Account manager
* Metric · Promises with unclear status

## From the example to your own pilot run

Create your own knowledge base for the test. Include only approved documents. In the brief, replace the made-up details with a reference to this collection. Have it cite the file and passage for every result.

Remove one piece of evidence in a test copy. Is the gap detected? Also compare a case with conflicting details. Have a second person check the statements against the originals.

Measure the minutes per case before and after the test, including source checking and rework. At 24 cases per month and 15 instead of 20 minutes per case, the team saves 120 minutes. This is a calculation example. Also note missed exceptions and false alarms.

[How the agents work together](multi-agent.md) · [Set up a knowledge base with sample files](knowledge-transfer.md)
