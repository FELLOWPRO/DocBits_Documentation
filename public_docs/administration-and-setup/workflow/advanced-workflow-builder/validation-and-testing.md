---
description: "Validate structure, choose document or custom test input, inspect node results and preserve regression scenarios."
---

# Validation & Testing

## Video: Variables, tests and activation

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/en.mp4" %}

[Open video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/en.mp4) · [Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/en.vtt) · 1:53

<details>
<summary>Transcript (English)</summary>

Open Variables with the braces icon. Choose Text, Number, Yes or No, or Document. Search finds variable names. A Document variable stores a reference set by a dedicated workflow action. This form does not accept document values.

Choose a unique name, type and initial value. Creating, editing and deleting variables persist immediately for the organization. Other workflows can share these values. Saving or discarding the canvas cannot undo variable changes.

Select Validate. Review errors and warnings above the canvas. Click a message to focus its node. Check actions, entry connections, handles, cycles and merges. Structural validation does not prove that runtime data is correct.

Toolbar play opens Select Test Document. Choose a document, Custom Data, or Test Without Document for independent cards. Start play runs directly. Tests use the current canvas, including unsaved edits, and simulate destructive actions.

Prepare separate tests above, below and exactly at one thousand, plus missing data. After running, inspect node messages and durations: green success, orange false, red error, gray skipped. Retest fixes; use Test Manager for repeatable scenarios.

Auto-save keeps a local browser draft about every thirty seconds after changes. Save explicitly to the server. The activation toggle is unavailable before the first save. Check the enabled state in Workflow List before expecting automatic execution.

</details>

[Watch all five chapters](videos.md)

**Validate** checks graph structure. **Test** evaluates the current graph with specific input. A valid drawing or one green test does not prove that every production case is covered.

## Validate

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/en.mp4" %}

**Video:** Validate a workflow · 0:50 · [Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/en.vtt)

<details>

<summary>Transcript</summary>

**Validate checks how the workflow is built** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/en.mp4#t=0.25)

Before you save, click Validate in the toolbar. It checks how the workflow is built: whether a When card starts it, whether every card is connected, and whether the paths make sense. Problems are listed above the canvas.

**Click a message to find the card** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/en.mp4#t=16.416)

Click a message to jump to the card it is about. Here the assign card is not connected, so it would never run. Connect it.

**No messages: the workflow is valid** · [0:27](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/en.mp4#t=27.416)

Validate again. When nothing is left, the workflow is valid and you can save it.

**Validate first, then test** · [0:33](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/en.mp4#t=33.95)

Save runs the same checks, but it saves the workflow even if problems are left, so validate first. Validate does not check your data or the settings inside the cards. To see what a workflow does with a real document, test it.

</details>

Use the **check-circle** button or **Cmd/Ctrl + Shift + V**. Errors and warnings appear above the canvas. Click a message with a node reference to focus that node.

| Check | Correction |
| --- | --- |
| Entry | Include and connect Start or When. Entry nodes cannot be targets. |
| Action | Include at least one Then. |
| Connections | Use a supported output handle and a valid destination input. |
| Cycles | Remove self-connections and loops. |
| Merges | At least two inputs for Wait ALL/ANY; two distinct sources for OR. |
| Unused nodes | Reconnect or remove orphaned processing nodes. Notes need no connections. |
| Existing Delay | Positive duration, no more than 86,400 seconds. |
| Cards | Resolve missing-card and version-compatibility warnings. |

A warning can flag a questionable design, such as several outcome handles from one source feeding the same target. Review its meaning; it is not successful testing.

Validation cannot reliably establish that every version-specific card field contains correct runtime data. Configure the visible fields and test realistic input. Runtime tests can reveal missing data that structural checks do not detect.

## Choose test input

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/en.mp4" %}

**Video:** Testing a workflow · 1:42 · [Captions (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/en.vtt)

<details>

<summary>Transcript</summary>

**Test before you switch it on** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/en.mp4#t=0.25)

Test a workflow before you switch it on. A test runs what is on the canvas right now, also changes you have not saved yet. Actions such as assigning or exporting are only simulated, so the document stays as it is.

**Test the whole workflow** · [0:15](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/en.mp4#t=15.75)

Here is a workflow that is not saved yet. To test the whole workflow, click Test Workflow in the toolbar.

**Choose a test document** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/en.mp4#t=23.65)

Choose the document to test with. Workflows that do not need a document can also be tested without one. Search for the document by its name, select it and click Test.

**Read the result on the canvas** · [0:37](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/en.mp4#t=37.016)

The test follows the path the document takes. This invoice is not pending approval, so the And card ends with a failed condition, and the orange path continues to the assign card. Paths that were not taken are greyed out, and the banner at the top shows the result and how long the test took.

**Details for every card** · [0:55](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/en.mp4#t=55.95)

Click Details to see every card with its result and message. Re-test runs the test again after you have changed something.

**Test a single card** · [1:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/en.mp4#t=65.85)

To test a single card, hover over it and click the play button. You can also right-click the card and choose Test from this node. The test starts at this card, with the same choice of document.

**Hover the badge for details** · [1:19](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/en.mp4#t=79.75)

Only this card and the cards after it run. Hover over the badge to see the card's result. Change the card and test again until it does what you expect.

**What the colours mean** · [1:30](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-testing/v1/en.mp4#t=90.916)

In short: green means success, orange a failed condition, and red an error. Cards that did not run are faded and get a grey badge.

</details>

Use the toolbar **play-circle** or **Cmd/Ctrl + Shift + T** to open **Select Test Document**.

<figure><img src="../../../.gitbook/assets/advanced_workflows_test_picker_en.png" alt="Select Test Document with document search, custom data and Test Without Document"><figcaption><p>Choose the input required by your cards. Document-independent testing cannot verify document-dependent conditions.</p></figcaption></figure>

| Choice | How | Appropriate use |
| --- | --- | --- |
| **Search Document** | Enter at least two characters, select a document and choose Test. | Document-dependent checks using available document data. |
| **Custom Data** | Enter valid document-data JSON and test. This requires the document-data structure, not arbitrary key/value JSON. | Controlled input and edge cases when you know the structure. |
| **Test Without Document** | Run without selecting a document. | Document-independent cards and control-flow checks. |

<figure><img src="../../../.gitbook/assets/advanced_workflows_custom_data_en.png" alt="Custom Data tab with the document-data JSON input"><figcaption><p>Use complete document-data JSON for controlled scenarios. The placeholder comment alone does not provide the fields a document-dependent card needs.</p></figcaption></figure>

The **Start play control** tests directly without opening the picker. **Test from here** on a node starts at that point. Required downstream context must still exist. A partial test does not verify the omitted trigger and upstream checks.

After a partial test, repeat the scenario from the full entry point, especially when it includes merge nodes. A test starting halfway through the graph can have a different set of completed predecessors from a real document event.

Tests use the **current canvas**, including unsaved edits. Test mode simulates destructive actions and skips actual delays. A simulated export, email or task does not establish that the production integration completed.

## Read results

Inspect the summary and per-node result indicators on the canvas. Open result details for messages and duration per node. The result dialog offers **View in Designer**, **Re-test** and **Close** where available.

| Result | Meaning | Inspect |
| --- | --- | --- |
| **Green — Success** | Node completed successfully. | Expected action and route. |
| **Orange — Failed Condition** | Evaluated condition was false. | Orange alternative and input values. |
| **Red — Error** | Evaluation or action failed. | Exact node message and required data. |
| **Gray — Skipped** | Node did not run. | Preceding outcome, entry and branch. |

A false condition can lead to an expected alternative and a successful workflow. A successful error handler can coexist with an overall error. Read individual nodes as well as the overall badge.

Overall test duration can include setup and document loading. Per-node durations describe the individual operations; the measurements need not add up exactly.

## Field references in cards and test results

A card that uses a document field stores a field reference. The builder resolves this reference to the field's current name:

- **Field Name** on the card and the badge of the collapsed card show the name from the document type. Renaming the field there updates the displayed name; the stored reference stays until you choose another field.
- [Workflow Logs](../workflow-logs.md) and test snapshots in [Test Manager](../test-manager.md) show the field name for stored references.
- If the field no longer exists, the card shows the first eight characters of the stored reference.
- Copying a card into another organisation carries the field names. When you paste and save the card there, that organisation resolves the names to its own fields.
- Test runs compare a field reference by its current field name. Holding the same field once by its name and once by its stored reference does not mark the card as changed since this run.

## Repeatable tests

Use [Test Manager](../test-manager.md) for saved regression scenarios. Cover:

- True, false and error outcomes.
- Exact amount/date/tolerance boundaries.
- Missing data and unexpected document types.
- All merge inputs matching, only one matching and none matching.
- Every relevant event entry and expected downstream action.

Re-test corrections and alternatives. Then **Save**, check the enabled state in Workflow List and inspect a new real run in [Workflow Logs](../workflow-logs.md).
