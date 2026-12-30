---
description: >-
  Take a document type live: check the set-up, follow one test document through
  DocBits and confirm that it has arrived in the ERP.
---

# Go Live Step by Step

Before a document type goes live, one question counts: does a document really arrive in the ERP? The Settings Assistant checks your set-up, follows one test document through DocBits and lets you confirm the arrival.

## Before you start

* You are an administrator of your organisation.
* The document type is active.
* You have a test document that you can delete in the ERP afterwards.

{% hint style="warning" %}
The test document is really exported to the active targets of the document type.
{% endhint %}

## Open the go-live

Open the Settings Assistant and type `/golive`, or ask, for example, "What is missing before we can go live?" and click **Go live step by step**.

The assistant shows six steps. You can stop at any time. All administrators of the organisation see the same state.

## Example: take invoices live

### 1. Check the set-up

Choose the document type **Invoice**. The assistant checks the first four steps by itself:

| Step | What is checked |
|---|---|
| **Document type with fields** | The document type is active and has fields. |
| **Import channel** | A mailbox or an FTP connection works. This step is optional, because you can also upload documents. |
| **ERP connection** | The last test of the Infor connection. The step is not needed if no export uses it. |
| **Export** | At least one export is active and has the files it needs. |

If something is missing, click **Open settings** in that step.

### 2. Follow a test document

Upload a test document or choose one of the latest documents. The assistant shows where it is: being read, waiting for a person, on its way to the target, or exported. Click **Check again** to see the current state.

If the document is waiting for a person, click **Open document**, check the values and release it.

<figure><img src="../../../.gitbook/assets/flow-golive-document-20261224.png" alt="Go-live with the six steps for the document type Invoice, the test document is waiting for a person"><figcaption><p>The set-up is checked, the test document is waiting for a person.</p></figcaption></figure>

If the document stops, the assistant names the reason, for example an empty required field or an export that was not successful. For failed exports, see [Rescue Failed Exports](rescue-failed-exports.md).

### 3. Confirm the arrival in the ERP

DocBits knows what it has sent, but not what the ERP has booked. Look for the document in the ERP, enter its number if you like and click **Yes, it is in the ERP**.

<figure><img src="../../../.gitbook/assets/flow-golive-finished-20261224.png" alt="All steps are done, the first invoice has arrived in the ERP with the number 4500012345"><figcaption><p>The first invoice has arrived. Invoices are ready to go live.</p></figcaption></figure>

If the document is not in the ERP, correct the cause there or in the export settings. Then upload or choose another test document in step 5.

If you confirmed the wrong document, click **Take the confirmation back**.

## If the document does not move on

| What you see | What to do |
|---|---|
| Nothing has happened for more than 15 minutes | Open the document or start it again from the dashboard. |
| DocBits assigned another document type | Choose a document of the right type. |
| No active export target was found for this document | Check whether the export of the document type is active. |

## Related pages

* [Rescue Failed Exports](rescue-failed-exports.md)
* [Settings Assistant: What the Chat Can Do](settings-assistant-chat.md)
