---
description: >-
  See why documents were not exported, solve the cause once and send the
  documents again without sending one twice.
---

# Rescue Failed Exports

When an export target changes or is unavailable, many documents fail for the same reason. The Settings Assistant joins them by cause, so that you solve the cause once. Then you send one document as a test, and only after that the others.

## Before you start

* You are an administrator of your organisation.
* You can look up documents in your ERP. For some causes, only the ERP can tell whether a document has arrived.

## Open the export rescue

Open the Settings Assistant and type `/export`, or ask, for example, "Why did my exports fail last night?" and click **Rescue failed exports** below the answer.

## Example: the address of the target is wrong

At a demo company, 12 invoices were not exported to the target _ERP invoices_.

### 1. Look at the causes

The assistant shows the failed exports **since last night**. You can switch to the last 24 hours or the last 7 days. In the example, all 12 invoices have one cause: **The target was not found**. Below it you see the message of the target.

<figure><img src="../../../.gitbook/assets/flow-rescue-causes-20261224.png" alt="Export rescue with 12 documents that were not exported and one cause, The target was not found"><figcaption><p>Twelve documents, one cause.</p></figcaption></figure>

### 2. Solve the cause

Click **Look at this cause**. The assistant tells you what to check. Here it is the address of the target: click **Open the export settings**, correct the address and save.

<figure><img src="../../../.gitbook/assets/flow-rescue-cause-20261224.png" alt="Details of the cause with the advice to check the address, the button Open the export settings and the list of documents"><figcaption><p>The advice depends on the cause.</p></figcaption></figure>

### 3. Send one document as a test

Click **Prepare the list**, then **Send one document as a test**. The other documents wait. If the test document fails, nothing else has been sent.

<figure><img src="../../../.gitbook/assets/flow-rescue-test-20261224.png" alt="List after the test: one document is sent, the others are waiting"><figcaption><p>One document was sent, the others are waiting.</p></figcaption></figure>

### 4. Send the others

Click **Send the remaining …**. You see the result for each document and can pause at any time. After three failures in a row the assistant stops by itself. When all documents have been sent, you read **Finished. Nothing is waiting any more.**

## Why some documents need a look into the ERP

If the target clearly refused a document, nothing arrived and the document can be sent again. In all other cases, a part or the whole document may already be in the ERP. Sending it again could book it twice.

The assistant holds these documents back. Look each one up in the ERP and tick **… is not in the ERP** only if it is really missing.

{% hint style="warning" %}
Never tick a document you have not looked up. DocBits knows what it has sent, but not what the ERP has booked.
{% endhint %}

## The causes

| Cause | What to do |
|---|---|
| **The target rejected the data** | Read the message and correct the mapping or the field in the document. |
| **Sign-in to the target failed** | Renew the credentials in the export settings. |
| **The target was not found** | Check the address or folder in the export settings. |
| **The document may already be in the ERP** | Look for it in the ERP. If it is there, do not send it again. |
| **The target did not answer** | The document may have arrived. Look into the ERP first. |
| **The ERP reported an error** | A part may have been booked. Look into the ERP first. |

## Good to know

* One list takes up to 200 documents. Load the causes again afterwards for the others.
* A prepared list is valid for two hours.
* A document that was exported or changed in the meantime is skipped.

## Related pages

* [Settings Assistant: What the Chat Can Do](settings-assistant-chat.md)
* [Go Live Step by Step](go-live-step-by-step.md)
