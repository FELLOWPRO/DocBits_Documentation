---
description: >-
  Find the supplier whose documents people correct most often, and turn a
  repeated correction into a tested rule.
---

# Improve a Supplier

If people correct the same field for the same supplier again and again, a rule can do it. The Settings Assistant finds these corrections, suggests a rule and tests it on past documents before you switch it on.

## Before you start

* You are an administrator of your organisation.
* There are at least 10 finished documents of the supplier from the last 60 days, and at least 5 of them were corrected.

## Open the supplier optimiser

Open the Settings Assistant and type `/suppliers`, or ask, for example, "Which supplier causes the most corrections?" and click **Find the supplier with the most corrections**.

## Example: the payment terms are always missing

### 1. Choose the supplier

The list shows the suppliers with the most corrections of the last 60 days. In the example, all 12 corrections belong to _Musterlieferant GmbH_. Click **Show causes**.

<figure><img src="../../../.gitbook/assets/flow-supplier-list-20261224.png" alt="Corrections by supplier with Musterlieferant GmbH, 12 corrections in 12 documents"><figcaption><p>The supplier with the most corrections is at the top.</p></figcaption></figure>

### 2. Read the suggested rule

The assistant shows the fields that people correct most often. Here somebody entered _30 days net_ as **Payment Terms** in every invoice. The corrections follow a fixed pattern, so the assistant suggests a rule. It applies only to this supplier.

<figure><img src="../../../.gitbook/assets/flow-supplier-rule-20261224.png" alt="Suggested rule: set Payment Terms to 30 days net, only for this supplier, with the test on past documents"><figcaption><p>The suggested rule and its test.</p></figcaption></figure>

If there is no fixed pattern, the assistant says so and suggests nothing.

### 3. Check the test

The assistant applies the rule to past documents without changing them, and counts how many would be better, unchanged or worse.

**Worse** means that the rule would replace a correct value. Look at each of these documents and tick **I have looked at this document**. Only then can you switch the rule on.

### 4. Switch the rule on

Click **Create rule and switch it on**. If rules were switched off for this document type, they are switched on too. The assistant tells you which other rules start as a result.

<figure><img src="../../../.gitbook/assets/flow-supplier-active-20261224.png" alt="Rules created here, with the new rule and the button Undo"><figcaption><p>The rule is active.</p></figcaption></figure>

Under **Rules created here** you see later how often the field was corrected before and since. This needs at least 10 finished documents after the start.

## Take the rule back

Click **Undo** next to the rule. The rule is switched off. Documents that were already processed stay as they are.

## If there is no suggestion

| Message | What it means |
|---|---|
| There are … finished documents | A rule needs at least 10 finished documents of the supplier. Documents that were finished only recently are counted a little later. |
| DocBits does not read this supplier reliably | A rule could not be limited to this supplier. Check supplier number and name first. |
| The corrections follow no fixed pattern | You can still create a rule yourself with **Open rules**. |

## Related pages

* [Settings Assistant: What the Chat Can Do](settings-assistant-chat.md)
