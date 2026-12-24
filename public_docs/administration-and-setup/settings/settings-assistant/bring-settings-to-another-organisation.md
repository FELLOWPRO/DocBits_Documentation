---
description: >-
  Transfer document types, field settings and rules from a test organisation to
  another one, with a comparison, a dry run and a report.
---

# Bring Settings to Another Organisation

You have set up and tested everything in a test organisation. The Settings Assistant takes these settings along in a file, compares them with the target organisation and transfers only what you select.

## Before you start

* You are an administrator in both organisations.

## What is transferred

| Transferred | Not transferred |
|---|---|
| Document types | Credentials and export targets |
| Settings of existing fields and table columns | New fields and new table columns |
| Rules, and whether rules are on or off | Users, groups and single sign-on |
| | Documents and layout templates |
| | Lookup settings and settings for single suppliers |
| | Deletions: what is missing in the source stays in the target |

## Example: from the test organisation to the live organisation

### 1. Download the file

In the test organisation, open the Settings Assistant, type `/transport` and click **Download file**. The first line shows where you are.

<figure><img src="../../../.gitbook/assets/flow-transport-source-20261224.png" alt="Transport page in Muster GmbH Test with the button Download file"><figcaption><p>The source organisation.</p></figcaption></figure>

### 2. Check the direction

Change to the target organisation, open the same page and click **Choose transport file**. The assistant shows source and target. Click **Yes, compare** if the direction is right.

<figure><img src="../../../.gitbook/assets/flow-transport-direction-20261224.png" alt="Question Is this the right direction, from Muster GmbH Test to Muster GmbH Live"><figcaption><p>Nothing changes before you confirm.</p></figcaption></figure>

### 3. Select the differences

The list shows only what is different. **New** does not exist in the target, **Changed** has other values, and **Newer here** was changed in the target later than in the source. **Newer here** is not ticked, so nothing newer is overwritten by accident. Open an entry to compare the values.

Tick what you want to transfer, up to 200 entries at a time. If an entry is only for tests, choose **Test data only** and it is left out. An entry that cannot be transferred shows the reason, for example that a field does not exist in the target.

<figure><img src="../../../.gitbook/assets/flow-transport-differences-20261224.png" alt="Differences between both organisations with the state of each setting"><figcaption><p>The differences between both organisations.</p></figcaption></figure>

### 4. Start the dry run

Click **Start dry run**. The assistant lists what will be created and changed. It warns you if something newer is overwritten, if rules that already exist in the target start to work, or if a transferred rule has no effect because rules are off there.

<figure><img src="../../../.gitbook/assets/flow-transport-dry-run-20261224.png" alt="Result of the dry run with the settings that will be created and changed"><figcaption><p>The dry run changes nothing.</p></figcaption></figure>

### 5. Transfer

Click **Transfer now**. In production you confirm the target organisation first. The assistant reads every setting back and shows how many are correct.

<figure><img src="../../../.gitbook/assets/flow-transport-result-20261224.png" alt="Finished transfer with the number of settings read back and the buttons Undo transfer and Report"><figcaption><p>The transfer with its report.</p></figcaption></figure>

**Report (PDF)** contains source, target, date, decisions and results, for example for your change documentation.

## Take a transfer back

Click **Undo transfer**. A setting that somebody has changed since then is kept, and the assistant names it.

## Related pages

* [Settings Assistant: What the Chat Can Do](settings-assistant-chat.md)
