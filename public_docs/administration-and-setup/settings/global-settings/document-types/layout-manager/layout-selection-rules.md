# Layout Selection Rules

## Overview

A **layout** decides which fields and groups a user sees — and in which order — on the **validation**, **approval**, **reject** and **review** screens of a document. You design layouts in the [Layout Manager](./).

Classically, DocBits chose the layout by the document's **origin**: the country or region taken from the document's language settings, such as `DE` or `US`. Every origin had its own copy of the layout, and nothing else could influence the choice.

With **layout selection rules**, layouts become reusable building blocks that are independent of the origin, and **rules** decide which layout a document gets:

> _When_ the document meets a condition, _then_ it gets this layout. Rules are checked from top to bottom; **the first matching rule wins**. If no rule matches, the **default layout** is used.

The origin is still available — as one condition among many. A rule can just as well look at the supplier, the amount, the document status, the extraction method or any header field.

### Problems they solve

| Requirement                                                         | Classic origin-based layouts                | With selection rules                                                                  |
| ------------------------------------------------------------------- | ------------------------------------------- | ------------------------------------------------------------------------------------- |
| One supplier's invoices need extra fields (project, customs number) | impossible without a new origin             | rule _Supplier ID is 10020_ → layout "Invoice with project fields"                    |
| DE, AT and CH documents should look the same                        | three copies of the same layout to maintain | one layout, one rule per origin (or an ANY group) pointing to it                      |
| E-invoices need a simpler screen than scanned PDFs                  | not possible                                | rule _Extraction Method is ELECTRONIC\_DOCUMENT_ → layout "E-invoice"                 |
| High-value invoices need more fields on the approval screen         | not possible                                | Approval rule _Total Amount greater than 10000_ → layout "High value approval"        |
| The second approver should see a different screen than the first    | separate "second approval" layout type      | Approval rule _Document Status is Pending second approval_ → layout "Second approval" |

## Enable rule-based layouts

Rule-based layouts are switched on **per document type** by an **organisation administrator**.

1. Go to **Settings → Document Processing → Document Types**.
2. Click the **settings** (gear) icon on the document type card.
3. Open **Manage Layouts** and turn the toggle on.

<figure><img src="../../../../../.gitbook/assets/lsr-manage-layouts-toggle-en-20261102.png" alt="The Manage Layouts section in the additional settings of a document type, subtitled Enable Layout Management, with the Manage Layouts toggle switched on."><figcaption><p>The Manage Layouts toggle in the additional settings of a document type</p></figcaption></figure>

The **Layouts** link on the document type card always opens **Layouts & Selection Rules**. What the toggle changes is how the layout is chosen and how it opens: with **Manage Layouts** on, [selection rules](#how-a-layout-is-chosen) pick the layout and the layouts open in the rule-based builder; with it off, the page shows only the layouts, they open in the origin-based builder ([Origin Layouts](../../../../setup/document-types/origin-layouts.md)), and the origin of the document picks the layout. The **Selection rules** tab stays visible in both cases.

### What happens when you switch it on

DocBits converts your existing origin-based layouts into rules — once, for this document type and for each screen:

* The layout of the origin **DEFAULT** becomes the **default layout** (the fallback).
* Every layout of a specific origin becomes a rule **"Layout for XX"** with the condition _Document Origin is XX_, pointing to that layout. These rules get priorities in steps of 10 (for example 2000, 2010, 2020 …), so you can place your own rules before, between or after them.

<figure><img src="../../../../../.gitbook/assets/lsr-default-layout-row-en-20261102.png" alt="The bottom of the Selection rules list: the last origin rules Layout for UY and Layout for VN, followed by the FALLBACK row Default layout marked is_default, which is used when no rule above matches."><figcaption><p>The origin rules created on activation, followed by the default layout (FALLBACK)</p></figcaption></figure>

Nothing is deleted or changed in the layouts themselves. Right after activation every document therefore gets exactly the layout it got before. Only when you add or change rules does the behaviour change.

**Switching it off** returns the document type to origin-based selection immediately. The rules are kept but not used, and they take effect again when you switch the toggle back on. Only an organisation administrator can switch the toggle.

## The Layouts & Selection Rules screen

<figure><img src="../../../../../.gitbook/assets/lsr-layouts-overview-en-20261102.png" alt="The Layouts tab of Layouts and Selection Rules for the INVOICE document type: the screen tabs Field Validation, Approval, Reject and Review, the All, My layouts and System filter, the New layout button and layout cards with Edit, Clone and Delete."><figcaption><p>The Layouts tab: every layout of the document type as a card</p></figcaption></figure>

* **Layouts / Selection rules** (in the page header) switch between the list of layouts and the list of rules. The numbers show how many there are.
* **Field Validation / Approval / Reject / Review** switch the **screen**. Every screen has its own layouts, its own rules and its own default layout — an Approval rule never changes the validation screen.
* On the **Layouts** tab you can create, edit, clone and delete layouts. Each card shows whether a rule uses the layout ("Not targeted by rules" when none does). Filter with **All / My layouts / System**; system layouts are shipped with DocBits and can be viewed and cloned, but not changed or deleted. A clone is suggested as the layout name followed by **(Clone)**, with a number if the name is taken. A layout that a rule still points to cannot be deleted.

{% hint style="info" %}
First and second approval share the **Approval** layouts and rules. To give the second approval stage its own screen, add an Approval rule with the condition _Document Status is Pending second approval_ — see the [example](layout-selection-rules.md#different-screens-for-first-and-second-approval).
{% endhint %}

## How a layout is chosen

Each time a document is opened, and again after it is saved, DocBits decides its layout for the current screen:

1. The **active rules** of the screen are checked in order of **priority** (lowest number first). **The first rule whose condition is true wins**, and its layout is used.
2. If no rule matches, the **default layout** is used.
3. If there is no default either, DocBits falls back to the classic origin-based choice.

Rules whose layout has been deleted or is empty are skipped.

### A worked example

Rules of the **Field Validation** screen:

| Priority | Rule                  | Condition                                   | Layout                         |
| -------- | --------------------- | ------------------------------------------- | ------------------------------ |
| 5        | Project invoices | _Supplier ID is 10020_                  | Invoice with project fields    |
| 10       | E-invoices            | _Extraction Method is ELECTRONIC\_DOCUMENT_ | E-invoice                      |
| 2020     | Layout for DE         | _Document Origin is DE_                     | Field Validation Layout (DE)   |
| —        | Default layout        | —                                           | Field Validation Layout (Base) |

Which layout each document gets:

| Document | Supplier  | Extraction  | Origin | Layout                         | Because                                               |
| -------- | --------- | ----------- | ------ | ------------------------------ | ----------------------------------------------------- |
| 1        | 10020 | e-invoice   | DE     | Invoice with project fields    | priority 5 matches first; later rules are not checked |
| 2        | 10040     | e-invoice   | DE     | E-invoice                      | priority 5 does not match, 10 does                    |
| 3        | 10040     | scanned PDF | DE     | Field Validation Layout (DE)   | only the origin rule matches                          |
| 4        | 10040     | scanned PDF | US     | Field Validation Layout (Base) | no rule matches → default                             |

**Order matters**: put specific rules (one supplier) above general rules (one country).

### When a user changes a field the rules look at

The layout is always chosen from the **current** values of the document. If a user corrects, for example, the supplier on the validation screen, DocBits chooses the layout again after the save, and the screen may switch to another layout. No data is lost: a field that is not part of the new layout keeps its value; it is just not shown until a layout that contains it applies again.

## Manage selection rules

<figure><img src="../../../../../.gitbook/assets/lsr-rules-list-en-20261102.png" alt="The Selection rules tab of the Field Validation screen: a table with the columns Priority, Rule and conditions, Target layout, Source and Active, the first row marked FIRST, drag grips on the left and a three-dots menu on each row."><figcaption><p>The Selection rules tab of the Field Validation screen</p></figcaption></figure>

Each row shows the **priority** (the first row is marked **FIRST**), the **rule name and key** with its **conditions**, the **target layout**, the **source** badge and an **Active** switch.

| Task                | How                                                                                |
| ------------------- | ---------------------------------------------------------------------------------- |
| Create a rule       | **New rule**                                                                       |
| Edit a rule         | Click the row                                                                      |
| Change the order    | Drag the grip on the left of a row up or down. The new order is saved immediately. |
| Switch a rule off   | **Active** switch. Inactive rules are ignored.                                     |
| Edit the target layout | **Edit layout** on the row, or in the **⋮** menu                                |
| Duplicate, export or delete | **⋮** menu of the row (system rules cannot be exported)                     |
| Export or import rules | **Export** and **Import** above the table, see below                            |
| Find a rule         | **Search rules…**                                                                  |

### Export and import rules

**Export** lets you pick the rules to export and downloads them as a JSON file named after the document type (for example `layout_selection_rules_INVOICE_20261111.json`). System rules are not offered. **Import** reads such a file, for example to move rules to another organisation or environment, and shows a preview with the rules that would be imported, skipped or fail before anything is written. If a rule of the same name already exists you choose how to handle it: **skip** it (the default) or import it under a new name. After an import, open each new rule and check that its target layout is the layout you intend.

The **source** badge tells you where a rule comes from: **System** rules are shipped with DocBits. Editing one creates a copy for your organisation, shown as **Customized**; the original stays intact and can be restored. Rules you create are **Custom**.

### The default layout

The last row, marked **FALLBACK** and **is\_default**, is the default layout: it is used whenever no rule above matches and has no condition. It is created when you switch the feature on (from the layout of origin DEFAULT).

{% hint style="info" %}
To use another fallback layout, create a rule **without any condition** and give it the highest priority number, so that it is checked last. It matches every document that no earlier rule matched, before the default is reached.
{% endhint %}

## Create a rule

Click **New rule** on the Selection rules tab of the screen you want to change.

<figure><img src="../../../../../.gitbook/assets/lsr-rule-editor-en-20261104.png" alt="The layout selection rule editor for an invoice: the summary sentence at the top, then Step 1 Scope and priority with Rule name, Rule key, Document Type, Layout Type, Priority and a Log execution checkbox, Step 2 Applies when with the condition Document Origin is AR and the buttons Add Condition and Add nested group, Step 3 Target layout with the selected Field Validation Layout (AR), and the live preview panel on the right with Sample document, matched_by, Resolved layout, Priority hit and watched_fields."><figcaption><p>The rule editor: scope and priority, the conditions, the target layout, and the live preview of what the rule would do.</p></figcaption></figure>

The sentence at the top summarises the rule as you build it — "When doc.doc_origin = AR, an INVOICE document gets the origin-ar layout for Field validation. Checked at priority 0 — the first matching rule wins."

### Step 1 — Scope & priority

| Setting                             | What it does                                                                                                      |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| **Rule Name**                       | Shown in the rule list. Describe the business case: "Project invoices", "E-invoices", "High value approval". |
| **Rule key**                        | Generated from the name; stays the same when you rename the rule.                                                 |
| **Document Type** / **Layout type** | The document type and the screen the rule is for. Taken from where you clicked **New rule**.                      |
| **Priority**                        | Lower numbers are checked first. Leave gaps (5, 10, 20 …) so you can insert rules later.                          |
| **Log execution**                   | Records each evaluation of the rule so you can follow later why a document did or did not match. Leave it off until you need that trace. See [Rule Execution Logs](../rule-execution-logs.md). |

### Step 2 — Applies when

The condition a document must meet. You can use:

* **document attributes**: Document Origin, Extraction Method, Document Status, Sub Document Type,
* **header fields**: Supplier ID, Total Amount, Currency, Purchase Order and every other field of the document type,
* a **custom JSON path** (Advanced).

Table columns are not available: the layout is chosen once for the whole document.

Leave the step empty to match every document at this priority. How conditions work — ALL / ANY, nested groups, all operators, empty values, upper/lower case — is explained on [Rule Conditions (Applies when)](../rule-conditions-applies-when.md). A condition can also look at the text on the document itself (**Document text** fields such as _Document Content_ and _First Page Content_, marked **Slower**) — see [Document text](../rule-conditions-applies-when.md#document-text-doc).

### Step 3 — Target layout

Click the layout the document should get. The list shows your own layouts and the system layouts of the selected screen. A layout cannot be deleted while a rule still points to it.

### Live preview

The panel on the right shows what the rule does for a sample document that has the values of your conditions:

| Line                | Meaning                                                                                               |
| ------------------- | ----------------------------------------------------------------------------------------------------- |
| **Sample document** | The values used for the preview, taken from your conditions                                           |
| **matched\_by**     | Whether a rule matched (`rule`) or the default layout is used                                          |
| **Resolved layout** | The layout the sample document would get                                                              |
| **Priority hit**    | The priority of the rule that matched                                                                 |
| **watched\_fields** | The fields the layout choice depends on. When a user changes one of them, the layout is chosen again. |

Click **Create Rule** (or **Save rule** when editing) to save. **Cancel** returns to the rule list.

## Examples

### Extra fields for one supplier

Screen **Field Validation** · priority **5** · _Supplier ID is 10020_ · target _Invoice with project fields_ (a clone of your standard layout with the additional project and cost center fields).

### One layout for several countries

Screen **Field Validation** · priority **100** · **ANY of**: _Document Origin is Deutsch_, _Document Origin is Austria_, _Document Origin is Switzerland_ · target _DACH invoice_. Deactivate the migrated "Layout for AT" and "Layout for CH" rules if they point to older copies.

### A simpler screen for e-invoices

Screen **Field Validation** · priority **10** · _Extraction Method is ELECTRONIC\_DOCUMENT_ · target _E-invoice_ (without OCR-related fields).

### A stricter approval screen for high amounts

Screen **Approval** · priority **10** · _Total Amount greater than 10000_ · target _High value approval_ (showing cost center, budget owner and contract number).

### Different screens for first and second approval

Screen **Approval** · priority **5** · _Document Status is Pending second approval_ · target _Second Approval Layout_. Documents in the first approval step do not match and get the Approval default layout.

<figure><img src="../../../../../.gitbook/assets/lsr-rule-editor-approval-en-20261104.png" alt="An Approval selection rule in the editor: Rule name Layout for DE, priority 2000, the conditions Document Status is Pending second approval and Document Origin is Deutsch, the target layout Second Approval Layout (DE), and the live preview showing the sample document, matched_by rule, resolved layout and priority hit 2000."><figcaption><p>An Approval rule for the second approval step — the live preview on the right already shows that this rule wins at priority 2000.</p></figcaption></figure>

### A special reject screen for some suppliers

Screen **Reject** · priority **10** · _Supplier ID is one of_ `10040, 10041` · target _Reject with reason codes_.

## Best practices

* **Specific before general.** Supplier rules above country rules, country rules above the default.
* **Leave priority gaps** (5, 10, 20 …) so that new rules fit in without renumbering.
* **Base conditions on reliable fields.** Supplier and origin are set early and rarely change. Conditions on fields that users edit often make the screen switch layouts while they work.
* **Clone, don't start from scratch.** Clone your standard layout and adjust it, so all layouts keep the same basic structure.
* **Check the live preview** and open a real document of each kind after changing rules.
* **Keep a meaningful default** for every screen, so that no document ends up without a layout.

## Troubleshooting

| Symptom                                          | What to check                                                                                                                        |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------ |
| A document gets the wrong layout                 | An earlier rule matches first. Look at the rules above it, or at the **Priority hit** in the preview.                                |
| The default is used although a rule should match | Is the rule **Active**? Does the condition match the exact value (case, spaces)? Is the rule on the right **screen** tab?            |
| The layout changes while a user works            | A field in **watched\_fields** was changed. Base the rule on a more stable field.                                                    |
| A layout cannot be deleted                       | A rule still points to it. Retarget or delete that rule first.                                                                       |
| No layout at all is shown                        | No rule matched, there is no default and no origin-based layout exists for this screen. Add a rule without a condition as catch-all. |
| Nothing changed after activation                 | Expected: activation reproduces the previous origin-based choice. Add your own rules.                                                |
| Second approval shows the first approval layout  | Add an Approval rule on _Document Status is Pending second approval_ above the other Approval rules.                                 |

## Related

* [Rule Conditions (Applies when)](../rule-conditions-applies-when.md)
* [Custom Validation Rules](../custom-validation-rules.md)
* [Transformation Rules](../transformation-rules/)
* [Navigating the Layout Manager](navigating-the-layout-manager.md)
