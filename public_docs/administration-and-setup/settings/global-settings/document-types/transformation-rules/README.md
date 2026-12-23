# Transformation Rules

## From extracted value to downstream verification

<figure><img src="../../../../../.gitbook/assets/process-transformation-en-20261103.png" alt="How transformation rules work: An extracted value becomes a specifically processed value."><figcaption><p>An extracted value becomes a specifically processed value. The diagram is schematic; the active settings of your organization determine the actual behavior.</p></figcaption></figure>

A transformation changes existing data; it does not perform OCR again. It reads an input, checks its condition, runs the configured steps and writes the result back. If the condition is not met, the rule is skipped.

**Example:** A table cell contains `STK`. A value mapping that applies to the supplier writes `PCE`. Downstream PO matching then uses the normalized unit code. Also test a value that is already normalized and a value to which the rule should not apply.

1. **Trigger:** Rules run after extraction and again whenever the document is saved with changed extraction data. The option **Also run after master data lookup** adds a further pass after the master data lookup and before PO matching.
2. **Order:** Within a run, the scopes are processed in this order: **Header field** and **Field group** rules together (by priority) → **Routing** → **Table rows** → **Table column**. Within a scope, priority and rule key determine the order. All matching rules run, one after the other; there is no "first match wins" (see [When several rules write the same target](#when-several-rules-write-the-same-target)).
3. **Effect:** A table rule can change or remove line items. This can change the row count and the prerequisites for purchase order matching. Replacing rows that have already been matched can remove an existing assignment.
4. **Control:** Compare input, preview and saved result. When execution logging is enabled, the condition trace shows why a rule was applied or skipped.

**Check repetitions:** A rule should not change its already prepared value each time it is saved. Use appropriate idempotent steps, an unchanged source or the intended one-time execution. The details and examples follow below; [PO matching rules](../more-settings/purchase-order/purchase-order-matching-rules.md) explain the downstream mapping.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules/v1/en.mp4" %}

## Practical example

[Correct an OCR error in a PO number](correct-po-number-ocr-error.md): change the affected `060` prefix to `06O`, preserve the remaining characters and verify unaffected values.

## Overview

**Scope:** A rule applies to one of the following:

* a **header field** (invoice number, currency, supplier tax ID …),
* a **field group**: a field inside a repeatable group of the layout, processed once per copy of the group,
* a **column** in every row of a table (unit, item number, price basis …),
* the **rows** of a table (clear them, add a row),
* an **attribute of the document** — today the sub-organisation it belongs to (**Routing**).

Each rule **reads** a value, sends it through a short **pipeline** of steps, and **writes** the result back. Rules run before purchase order matching; see [When rules run](#when-rules-run) for the exact passes. If a rule must run in a fixed order relative to validation or scripts, check the execution log first.

Transformation rules replace most of the small scripts organisations used to write for "always trim this field", "map this supplier's unit codes", "add the prefix our ERP expects" or "collapse this supplier's lines into one total line" — with a form, a live preview and no code.

### Problems they solve

| Requirement                                                                                  | Rule                                                                                               |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| A supplier prints the invoice number without the `INV-` prefix our ERP expects               | Header field _Invoice Number_, only for that supplier: Trim → UPPERCASE → Affix: add prefix `INV-` |
| Suppliers send German unit codes (`STK`, `Std`), the ERP expects UN/ECE codes (`PCE`, `HUR`) | Table column _UNIT_: Map values `STK → PCE`, `KG → KGM`, `Std → HUR`                               |
| Item numbers come with a prefix such as `Art.-Nr. 4711`                                      | Table column _ITEM\_NUMBER_: Affix: strip prefix `Art.-Nr.`                                        |
| Tax IDs contain spaces and dots                                                              | Header field _Supplier Tax ID_: Sanitise, keep alphanumeric                                        |
| A supplier is matched on the total, not on lines                                             | Table rows: Clear all rows → Add a row with the net amount                                         |
| All documents of certain suppliers belong to a sub-organisation                              | Routing: set the sub-organisation when _Supplier ID is one of …_                                   |
| Dates must be written in a fixed format into a free-text field                               | Header field: Reformat date `%d.%m.%Y`                                                             |
| The PO number sits in the wrong field (for example in _Invoice Number_)                      | Header field _Purchase Order_: read from _Invoice Number_, only when _Purchase Order is empty_     |
| The PO number carries leading zeros or a prefix that the purchase order does not have        | Header field _Purchase Order_: Trim `0` on the left, or Affix: strip prefix                        |
| Item numbers differ from the purchase order lines in case, spaces or prefixes                | Table column _ITEM\_NUMBER_: Affix: strip prefix → Sanitise → UPPERCASE                            |
| A supplier states the price per piece, but the order is per package                          | Table column _UNIT\_PRICE_: **Calculate** `row.UNIT_PRICE * row.PACK_CONTENT`, only when the pack content is greater than 1, run once |

## Enable transformation rules

Transformation rules are switched on **per document type** by an **organisation administrator**. The switch is **off by default**: as long as it is off for a document type, none of its rules run, even if rules exist.

1. Go to **Settings → Document Processing → Document Types**.
2. Click the **settings** (gear) icon on the document type card.
3. Open **Transformation Rules** and turn the toggle on (it is off until you do). Click **Manage transformation rules** to open the list.

<figure><img src="../../../../../.gitbook/assets/doc-type-rule-toggles-20261207.png" alt="The rule toggles in the additional settings of a document type, including Transformation Rules"><figcaption><p>The Transformation Rules toggle in the additional settings of a document type</p></figcaption></figure>

The card of the document type now shows a **Transformation Rules** link, and a **Logs** link for the execution logs.

## The rule list

The list shows all rules of the document type, sorted by **priority** and then by name. This is **not** the order in which the rules run: when a document is processed, the scope comes first (see [When rules run](#when-rules-run)); the priority only decides the order inside a scope.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-list-20261207.png" alt="The Transformation Rules list with rank numbers, scope filters, Export and Import buttons and the open row menu of a rule"><figcaption><p>The rule list: rank, scope chips and filters on top, Export and Import in the toolbar, and the row menu of a rule.</p></figcaption></figure>

### What a rule card shows

* **Rank number and drag handle** on the left (see [Change the order](#change-the-order)).
* The rule **name** and the one-sentence summary of what it does.
* **Chips**: the scope (**Header**, **Table rows**, **Table column**, **Field group**, **Routing**), the number of steps, **once per doc** (Run only once per document), **after lookup** (Also run after master data lookup), the source of the rule (see below), **created via assistant/MCP** (the rule was created by the Settings assistant or through the MCP interface, not in the builder) and **Log execution** when logging is on.
* Who changed the rule and when.
* An **Active** toggle. Switching a rule off keeps it but stops it from running. Switching a **System default** rule on or off creates your own copy of it.
* A **⋮** menu with **Customize** (system default rules), **Duplicate**, **Reset to default** (customized system rules) and **Delete**.

Above the list you can search, filter by scope (**All**, **Header**, **Table**, **Column**, **Group**, **Routing**) and by **Active / Inactive**, and use **Export**, **Import** and **New rule**.

Rules come from three sources, as for validation rules, shown as three colours with a legend: **System default** rules shipped with DocBits (use **Customize** to get an editable copy), **Customized** system rules (**Reset to default** restores the original) and **Custom** rules you created.

### Change the order

Drag a rule card by its handle to a new position. DocBits saves the new order as the rules' **priority** (0, 1, 2 …); rules with a lower number run earlier within their scope. Only rules whose position changed are saved. Dragging is available only while no search or filter is active. If you move a **System default** rule, DocBits first creates your own copy of it.

Use the order deliberately when two rules write the same target (see below).

### Export and import rules

**Export** opens a picker in which you choose the rules to export; DocBits downloads them as one JSON file (`transformation_rules_<document type>_<date>.json`). **Import** takes such a file by drag and drop or file selection. If a rule with the same key already exists, you choose how to handle the conflict:

* **Skip**: keep the existing rule and ignore the imported one.
* **Rename**: import the rule under a new key next to the existing one.

When the import is finished, a result list shows for each rule whether it was **created**, **revived**, **renamed**, **skipped** or **failed**. Use export and import to move rules between document types or environments. Check the imported rules in the live preview before you rely on them.

<figure><img src="../../../../../.gitbook/assets/transformation-export-picker-20261207.png" alt="The export picker of the Transformation Rules list for choosing the rules to export"><figcaption><p>The export picker: choose the rules that go into the JSON file.</p></figcaption></figure>

## Create a rule

Click **New rule**. The builder has three steps on the left and a **Live preview** on the right. At the top it summarises the rule in one sentence while you build it.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-scope-20261207.png" alt="The scope cards of the rule builder: Header field, Table rows, Table column, Field group and Routing"><figcaption><p>The five scope cards of the rule builder: Header field, Table rows, Table column, Field group and Routing.</p></figcaption></figure>

### Step 1 — What & where

**What does this rule change?** — the scope:

| Scope            | Changes                                                   | Target                                              | Runs              |
| ---------------- | --------------------------------------------------------- | --------------------------------------------------- | ----------------- |
| **Header field** | one value per document                                    | a header field, e.g. _Invoice Number_               | once per document |
| **Table rows**   | whole line-item rows — clear them or add rows             | a table, e.g. `INVOICE_TABLE`                       | once per document |
| **Table column** | a value in every line-item row                            | a table and a column, e.g. `INVOICE_TABLE` / `UNIT` | once per row      |
| **Field group**  | a field inside a repeatable group of the layout (sub-group) | a field group and the field in it; the source can be another field of the same group | once per copy of the group |
| **Routing**      | an attribute of the document — today the sub-organisation | _sub-organisation_                                  | once per document |

With **Field group**, you also pick the group under **Field group**; the picker is empty when no layout of the document type has a repeatable group. Then enter the **Rule Name** (the **Rule key** is generated from it), pick the **Target field** / **Table name** / **Target column**, and optionally a **Description**. **Log execution** writes one log entry per application — useful while you tune a rule.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-field-group-20261207.png" alt="Step 1 of a transformation rule with the Field group scope selected and the Field group picker"><figcaption><p>Step 1 with the Field group scope: pick the group, then the target field inside it.</p></figcaption></figure>

### Step 2 — When it runs

* **Always** — the rule runs on every document of the type.
* **Only when…** — the rule runs only if a condition is true, for example _Supplier ID is HP0000278_. For **Table column** rules the condition can use the columns of the current row and is checked row by row. See [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) for all fields, operators and examples. A condition can also look at the text on the document itself (**Document text** fields such as _Document Content_ and _First Page Content_, marked **Slower**) — see [Document text](../rule-conditions-applies-when.md#document-text-doc).

Two options control how often the rule applies:

| Option                                            | Effect                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Run only once per document**                    | Normally rules run again on every save. With this on, the rule applies **at most once** to a document and is then finished with it. A pass in which the conditions do not match does not count, so the rule can still apply on a later save. Needed for steps that would change the value again on every save (see [Idempotency](./#run-once-and-idempotency)) and for table rules that should not rebuild the lines again. |
| **Also run after master data lookup**             | Runs the rule in an additional pass after the lookup data (for example supplier master data) has been filled in, and before purchase order matching. Use it when the rule needs a value that a lookup provides. The rule still runs at the usual stages too. A run-once rule with this option is held back during the after-extraction pass; if lookup is skipped, a later pass can still apply it.      |

### Step 3 — The pipeline

<figure><img src="../../../../../.gitbook/assets/s150-transformation-rule-pipeline.png" alt="Processing steps of a transformation rule in the English editor."><figcaption><p>Processing steps of a transformation rule in the English editor.</p></figcaption></figure>

* **Read from** — **the field (or column) itself**, or **another field**. Reading from another field lets you fill a field from a different one, for example copy the purchase order number from a free-text field.
* **Steps** — the value goes through the steps **from top to bottom**; the output of one step is the input of the next. Add steps with **+ Add a step**, reorder them with the arrows, remove them with **✕**. Every step shows the intermediate value of the sample on its right.
* **Write to** — the target from step 1. DocBits writes the stored value and refreshes the display value automatically afterwards.

### The steps

In the examples below, `·` marks one space so that leading, trailing and repeated spaces remain visible. Enter a real space in DocBits, not the `·` symbol.

<figure><img src="../../../../../.gitbook/assets/transformation-step-menu-20261207.png" alt="The step menu of the rule builder with all steps grouped by purpose"><figcaption><p>All steps, grouped by purpose</p></figcaption></figure>

| Step               | Settings                                                                                  | Example input → output                                                                     |
| ------------------ | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| **Calculate**      | formula with numbers, brackets, the operators `+` `-` `*` `/`, fields and functions; **Round to decimals** 0 to 6 (default 2) | formula `row.UNIT_PRICE * row.PACK_CONTENT` with 2 decimals: `0.515` × `12` → `6.18`       |
| **Change case**    | UPPERCASE, lowercase, Title Case, Capitalise first                                        | `inv-4711` → `INV-4711`                                                                    |
| **Trim**           | side (both, left, right); characters (blank = whitespace)                                 | `··4711·` → `4711`; with characters `0` and side left: `004711` → `4711`                   |
| **Pad**            | length, fill character, side                                                              | length 10, `0`, left: `4711` → `0000004711`                                                |
| **Truncate**       | maximum length                                                                            | 10: `ABCDEFGHIJKL` → `ABCDEFGHIJ`                                                          |
| **Affix**          | add prefix, add suffix, strip prefix, strip suffix; text                                  | add prefix `INV-`: `4711` → `INV-4711`; strip prefix `Art.-Nr.` : `Art.-Nr. 4711` → `4711` |
| **Sanitise**       | keep only (alphanumeric, letters, digits, alphanumeric + space) or strip given characters | keep alphanumeric: `DE 123.456.789` → `DE123456789`                                        |
| **Take a slice**   | start, length or end                                                                      | start 0, length 4: `2026-09-29` → `2026`                                                   |
| **Extract**        | pattern, capture group                                                                    | pattern `PO[- ]?(\d+)`, group 1: `Order PO-45001234` → `45001234`                          |
| **Find & replace** | pattern, replace with, count (0 = all)                                                    | pattern `\s+`, replace with one space: `ACME····GmbH` → `ACME·GmbH`                        |
| **Map values**     | mappings (from → to), value when no match (blank = keep input), ignore case               | `STK → PCE`: `stk` → `PCE`                                                                 |
| **Reformat date**  | output pattern (`%d.%m.%Y`, `%m/%d/%Y`, `%Y-%m-%d`, `%d %b %Y`)                           | `%d.%m.%Y`: `2026-09-29` → `29.09.2026`                                                    |
| **Format number**  | locale (de\_DE, en\_US, en\_GB, fr\_FR), min. and max. decimals                           | de\_DE, 2 decimals: `1234.5` → `1234,50`                                                   |
| **Fix value**      | the value                                                                                 | always writes the value, whatever the field contained                                      |
| **Clear**          | –                                                                                         | empties the field                                                                          |

**Capitalise first** changes `hELLO wORLD` to `Hello world`; **Title Case** changes it to `Hello World`. Both modes lowercase the remaining letters.

**Table rows** rules use two different steps, which work on rows instead of values:

| Step               | Effect                                                                                                                                                                                          |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Clear all rows** | deletes every extracted row. Rows added by a later step survive.                                                                                                                                |
| **Add a row**      | adds one row **after the last row** or **before the first row**. For each column choose **Value** (a fixed value) or **Field** (the value of a header field). Columns you leave out stay empty. |

#### Calculate — set the value from a formula

**Calculate** is in the **CALCULATE** group, the first group in the **Add a step** menu. The step sets the target from a plain arithmetic formula. It is offered on **Header field**, **Table column** and **Field group** rules. It is not offered on **Table rows** or **Routing** rules.

The formula is one arithmetic expression without a comparison. It accepts:

* numbers with a dot as decimal separator, for example `0.515` or `1234.5`;
* brackets and a unary minus;
* the operators `+`, `-`, `*` and `/`. Write multiplication as `*` and division as `/`;
* field references: `row.COLUMN` (a column of the same row), `header.FIELD` and `doc.ATTRIBUTE`. A **Field group** rule also reads `group.FIELD`, the field of the same copy of the group;
* the functions `default()` and `coalesce()`. For a header target, `sum()`, `min()` and `max()` also work over the rows of the table that the validation screen shows.

References and function names are not case-sensitive. The field picker lists the fields that the builder offers for the rule's scope and the document attributes; for a header target it also lists the columns of the document type's table. Header fields include custom fields. The formula language is the same as in [Custom Validation Rules](../custom-validation-rules.md).

**Round to decimals** offers 0 to 6 decimals. The default is 2. DocBits calculates with exact decimals, rounds half away from zero and stores the result as a plain number with a dot as decimal separator, for example `6.18` or `1234.5`.

The step runs only when the rule's **Only when** conditions match. It also runs when the target field is empty, so it can fill an empty field. The written value is the value that the rest of the document and purchase order matching use.

The calculation can fail:

* An empty field, a non-numeric field or a division by zero leaves the value unchanged. DocBits writes the reason to the rule execution log, even when **Log execution** is off.
* For a header `sum()`, `min()` or `max()`, rows with an empty or non-numeric value are skipped. The step fails only when no row has a number.
* A valid result of `0` is written.

A formula that DocBits cannot parse, or that reads a field outside the rule's scope, is refused when you save the rule.

**Self-reference and run once:** a formula that reads its own target field cannot be saved unless **Run only once per document** is on. The save is blocked and the message names the field and the option. A **Field group** rule has no run-once option, so a group formula that reads its own field is always refused; the message says that the field cannot be calculated from itself. A field with the same name in another scope is a different field: a header field `LINE_TOTAL` can read `sum(row.LINE_TOTAL)` and save.

**Preview:** the live preview shows a **Formula reads** block with one sample input for each field that the formula reads. Type a value for each field. A field that a condition also uses is typed once. The existing **Sample input** is the value of the rule's own target; do not type it again. For a header `sum()`, `min()` or `max()`, one value stands for one row. The preview shows the working, for example `0.515 × 12 = 6.18` or `sum(74.16) = 74.16`, and the calculated value. On a failure it shows the reason, and the value stays unchanged. The rule test shows the calculated value or the failure reason. When the rule scope changes, DocBits clears a formula that reads fields the new scope cannot use.

**Example:** Table column **INVOICE\_TABLE / UNIT\_PRICE** · only when _row.PACK\_CONTENT is greater than 1_ · **Calculate** `row.UNIT_PRICE * row.PACK_CONTENT` · **Round to decimals** 2 · **Run only once per document**. Sample: `0.515 × 12 = 6.18`. See [Calculate the price per package](./#calculate-the-price-per-package).

{% hint style="info" %}
**Reformat date** expects the date as DocBits stores it internally (`YYYY-MM-DD`). Apply it to the field itself, not to a text that already contains a formatted date.
{% endhint %}

### Live preview

The live preview runs the rule on a sample while you build it:

* **Sample input** — type a value as it would come from the document. For table rules, enter the number of extracted rows (**Sample table**) and values for the fields that new rows read (**Row source values**).
* **Condition values** — for rules with a condition, type the values of the condition fields. The preview shows **Conditions match — rule runs** or **Conditions do not match — rule is skipped**.
* **Calculate samples** — for a rule with a **Calculate** step, **Formula reads** shows one input for each field that the formula reads. Type each value once; a field that a condition also uses is typed once. For a header `sum()`, `min()` or `max()`, one value stands for one row. The step shows the working (for example `0.515 × 12 = 6.18`) and the result. On a failure it shows the reason, and the value stays unchanged.
* Below, you see the value after **every step** and the final result that would be written ("invoice\_id → INV-230620-03A", or "unchanged").

**Spaces in sample values:** `·` below represents one ordinary space. The markers make the input readable; enter actual spaces in **Sample input**.

| Step                                 | Sample input (spaces shown as `·`) | Result      |
| ------------------------------------ | ---------------------------------- | ----------- |
| Trim, both sides                     | `··4711·`                          | `4711`      |
| Find & replace: `\s+` with one space | `ACME····GmbH`                     | `ACME·GmbH` |

Trim removes whitespace at the ends; it does not collapse spaces between words. For Find & replace, enter one actual space in **Replace with**.

Nothing is saved while you use the preview. Click **Save** to store the rule.

## Examples

### Clean up a supplier's invoice number

Header field **Invoice Number** · only when _Supplier ID is HP0000278_ · Trim → Change case UPPERCASE → Affix add prefix `INV-`. Sample `··230620-03a·` → `INV-230620-03A` (`·` = one space). See the screenshot of the pipeline above.

### Map unit codes

Table column **INVOICE\_TABLE / UNIT** · always · Trim → Map values `STK → PCE`, `KG → KGM`, `Std → HUR`, **Ignore case when matching** on, no-match value blank (keep input).

<figure><img src="../../../../../.gitbook/assets/s150-transformation-column-value-map.png" alt="Value mapping for a table column in the transformation editor."><figcaption><p>Value mapping for a table column in the transformation editor.</p></figcaption></figure>

### One total line for a supplier matched on the total

Table rows **INVOICE\_TABLE** · only when _Supplier ID is HP0000278_ · Clear all rows → Add a row with `POSITION` = value `001`, `QUANTITY` = value `1`, `NET_AMOUNT` = field _Total Net Amount_.

<figure><img src="../../../../../.gitbook/assets/s150-transformation-add-row-columns.png" alt="Unsaved transformation step to add a table row."><figcaption><p>Unsaved transformation step to add a table row.</p></figcaption></figure>

Order matters: **Clear all rows** must come **before** **Add a row**. The builder warns you if it does not ("Clear all rows runs after Add a row …"), and it also warns if an **Add a row** step is not preceded by **Clear all rows**, because the rule would then append another copy of the row on every save. Pair this rule with a match-on-total purchase order matching rule that is active for one-line documents.

### Fill the purchase order from the invoice number field

Header field **Purchase Order** · only when _Purchase Order is empty_ · **Read from** _Invoice Number_ → Trim → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-po-from-invoice-number.png" alt="The rule builder for the rule that fills Purchase Order from Invoice Number, with the live preview"><figcaption><p>The rule and its live preview: <code>po-4711</code> becomes <code>PO-4711</code> in <code>purchase_order</code>. Example rule with a sample value.</p></figcaption></figure>

Some suppliers print the order number where the extraction expects the invoice number. Then **Invoice Number** holds the PO number and **Purchase Order** is empty, and the purchase order matcher finds nothing to match. This rule copies the value over before the matching starts. A document with exactly this problem can go from _not matched_ to _fully matched_ once it is saved with the rule. The rule only runs while **Purchase Order** is empty, so it never overwrites a number that was extracted correctly.

### Make item numbers comparable for purchase order matching

Table column **INVOICE\_TABLE / ITEM\_NUMBER** · always · Affix: strip prefix `Art.-Nr.` → Sanitise: keep alphanumeric → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-item-number-compare.png" alt="The rule builder for the item number rule with the live preview"><figcaption><p>The live preview shows every step: <code>Art.-Nr. ab-12/3</code> becomes <code>AB123</code></p></figcaption></figure>

If the invoice writes `Art.-Nr. ab-12/3` and the purchase order has `AB123`, the lines do not match. The rule brings the invoice value into the form of the purchase order. Check the form that your purchase orders use and adapt the steps.

### Calculate the price per package

Table column **INVOICE\_TABLE / UNIT\_PRICE** · only when _row.PACK\_CONTENT is greater than 1_ · **Calculate** `row.UNIT_PRICE * row.PACK_CONTENT` · **Round to decimals** 2 · **Run only once per document** on.

Sample: `0.515 × 12 = 6.18`. The line's unit price becomes `6.18`, and purchase order matching uses the new value. A second save does not multiply again, because the rule runs once per document.

### More examples

| Goal                                             | Scope                                            | Condition                                 | Steps                                                   |
| ------------------------------------------------ | ------------------------------------------------ | ----------------------------------------- | ------------------------------------------------------- |
| Remove spaces and dots from the tax ID           | Header _Supplier Tax ID_                         | always                                    | Sanitise: keep alphanumeric                             |
| Strip the article prefix                         | Column _ITEM\_NUMBER_                            | always                                    | Affix: strip prefix `Art.-Nr.`                          |
| 10-digit supplier numbers                        | Header _Supplier ID_                             | always                                    | Trim → Pad length 10 with `0`, left                     |
| Take the PO number out of a reference text       | Header _Purchase Order_, read from another field | only when _Purchase Order is empty_       | Extract `PO[- ]?(\d+)`, group 1                         |
| Always use one currency for a supplier           | Header _Currency_                                | only when _Supplier ID is 10040_          | Fix value `CHF`                                         |
| Remove a wrongly extracted value                 | Header _Discount Term_                           | only when _Supplier ID is 20723_          | Clear                                                   |
| Price basis per unit                             | Column _UNIT\_PRICE\_PER_                        | only when _row.UNIT\_PRICE\_PER is empty_ | Fix value `1`                                           |
| Route suppliers to a sub-organisation            | Routing                                          | _Supplier ID is one of_ `10040, 10041`    | assign a fixed sub-organisation                         |
| Remove leading zeros from the PO number          | Header _Purchase Order_                          | always                                    | Trim characters `0`, side left                          |
| Keep only the digits of the PO number            | Header _Purchase Order_                          | always                                    | Sanitise: keep digits only (`PO-45001234` → `45001234`) |
| Cut an over-long PO reference                    | Header _Purchase Order_                          | only when _Supplier ID is 20723_          | Truncate to 10 characters                               |
| Add the prefix your ERP expects to the PO number | Header _Purchase Order_                          | only when _Supplier ID is 10040_          | Affix: add prefix `4500`                                |
| Write amounts the way your ERP reads them        | Header _Total Amount_                            | always                                    | Format number, locale `de_DE`, 2 decimals               |
| Remove spaces inside item numbers                | Column _ITEM\_NUMBER_                            | always                                    | Sanitise: strip the characters (space)                  |
| Use upper case for item numbers                  | Column _ITEM\_NUMBER_                            | always                                    | Change case UPPERCASE                                   |
| Send POs of one plant to a sub-organisation      | Routing                                          | _Purchase Order starts with_ `4500`       | assign a fixed sub-organisation                         |

## Routing rules (sub-organisation)

A **Routing** rule does not change a field. It stamps an attribute on the document when its conditions match — today the **sub-organisation**. Choose **Assign a fixed sub-organisation** and pick it from the list, or **Map from a field** to map values of an extracted field to sub-organisations. The document then belongs to that sub-organisation, with its users, permissions and settings. A value that is not a valid sub-organisation is never written.

## When rules run

* **During processing**, after extraction, with an additional pass after the master data lookup for rules that have **Also run after master data lookup** switched on. A run-once rule with that option is held back during the after-extraction pass; if lookup is skipped, a later pass can still apply it. The relative order of scripts depends on their trigger.
* On **every save** of the document in which the extracted data changed. Rules without **Run only once per document** are applied again each time.
* Within one pass, rules run in this order: **Header** and **Field group** rules together (by priority) → **Routing** → **Table rows** → **Table column**. A column rule therefore also applies to rows that a table rule has just added. Within a scope, rules run by priority, then by rule key. The order of the list on the settings page (priority across all scopes) is therefore not the run order across scopes.

### When several rules write the same target

DocBits does not stop at the first matching rule. **Every rule whose condition matches runs**, one after the other, and each one writes its target. If two rules write the same field, the one that runs later overwrites the result of the earlier one. Prefer one rule per target, or set the priority (drag and drop) so that the rule that should win runs last.

### Errors

* If the condition of a rule cannot be evaluated, the rule counts as **not matching** and is skipped; the error is written to the logs.
* If a regular expression in an **Extract** or **Find & replace** step takes too long, DocBits stops it and leaves the value **unchanged**.
* If a **Calculate** step cannot use its input — an empty field, a non-numeric field or a division by zero — the value stays **unchanged**. DocBits writes the reason to the rule execution log even when **Log execution** is off.

### Run once and idempotency

Most steps give the same result when they run on their own output — trimming a trimmed value, mapping `PCE` again, adding a prefix that is already there. These rules can safely run on every save.

The current editor treats **Take a slice**, **Extract** and **Find & replace** as position-dependent steps and requires **Read from another field**, so their input stays separate from the target. **Run only once per document** does not remove this restriction. Where the requirement is a conditional prefix replacement, use the [two Affix steps in the PO prefix example](correct-po-number-ocr-error.md).

**Calculate** can change its own input: a formula that reads its target field multiplies or adds again on every save. DocBits therefore refuses to save such a formula unless **Run only once per document** is on. A **Field group** rule has no run-once option, so a group formula that reads its own field is always refused; the field cannot be calculated from itself.

## Transformation rules and purchase order matching

Rules run **before** purchase order matching, so they can prepare exactly what the matcher reads:

| The matcher reads                       | A rule can                                                                            | Example                                                                                                           |
| --------------------------------------- | ------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| The purchase order number in the header | copy it from another field, extract it from a text, remove prefixes and leading zeros | [Fill the purchase order from the invoice number field](./#fill-the-purchase-order-from-the-invoice-number-field) |
| The item numbers of the lines           | strip prefixes, remove special characters, unify the case                             | [Make item numbers comparable](./#make-item-numbers-comparable-for-purchase-order-matching)                       |
| The unit codes                          | map the supplier's codes to yours                                                     | [Map unit codes](./#map-unit-codes)                                                                               |
| The unit prices of the lines            | calculate a price per package from the price per piece and the pack content            | [Calculate the price per package](./#calculate-the-price-per-package)                                             |
| The number of lines                     | collapse the lines into one total line                                                | [One total line](./#one-total-line-for-a-supplier-matched-on-the-total)                                           |

Table rules and column rules change what the PO matcher sees:

* A table rule that **rebuilds** lines (for example clear all rows and add one total line) keeps an existing purchase order match as long as it produces the **same lines again** — values are compared by meaning, so `1.0` and `1.00` are the same line. The lines keep their identity and the match survives every save.
* If a rule **replaces or removes lines that were matched**, the match cannot be kept. The document then records which rule dropped it, the Purchase Order Matching screen shows this as the reason ("_The PO match could not be saved: the transformation rule "…" rebuilt the table_") and administrators get a link to the rule. The **matching history** of the document shows a _Transformation rules_ step before the first matching stage with the rules that ran.
* The number of lines after the rules is what the [activation conditions](../more-settings/purchase-order/purchase-order-matching-rules.md#activation-conditions) of the matching rules count. A rule that collapses an invoice into **one** line only makes sense together with a match-on-total rule that is active for one-line documents (`[[count(table_lines)]] >= 1`).

## Logs

With **Log execution** on, every application of the rule is written to **Document Types → (document type) → Logs**, with the outcome (applied, no change, skipped), the document and — for skipped rules — the condition trace that explains why. A failed **Calculate** step writes its reason even when **Log execution** is off. See [Rule Execution Logs](../rule-execution-logs.md) and [Read the condition trace](../rule-conditions-applies-when.md#read-the-condition-trace-in-the-logs).

## Best practices

* **One purpose per rule.** "Clean up invoice number" and "Map unit codes" are two rules, not one.
* **Build with the live preview**, using real values copied from documents, including odd ones (spaces, lower case, prefixes).
* **Limit supplier-specific rules with a condition** instead of letting them run on everything.
* **Prefer idempotent steps.** Use run once only where you need it.
* **Watch the purchase order match** after adding table rules; check the matching history of a few documents.
* **Switch Log execution off** once the rule works.

## Troubleshooting

| Symptom                                                                 | What to check                                                                                                                                                                                                                        |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| The rule did not change anything                                        | Is it active, and is the feature enabled for the document type? Is the condition true for this document (exact value, including spaces and case)? Has a **run once** rule already been applied to the document? Check the log trace. |
| The value changes again on every save                                   | Check the steps and their conditions. Position-dependent steps require a separate source field in the current editor; Run only once does not remove that restriction.                                                                |
| A table gets one more row on every save                                 | An **Add a row** step without **Clear all rows** before it. Add the clear step first, or switch on run once.                                                                                                                         |
| The purchase order match is lost after saving                           | A table rule replaced the matched lines. The reason on the document names the rule; make the rule reproduce the same lines, or set it to run once.                                                                                   |
| A matching rule never runs after the transformation                     | The rule changed the number of lines; adjust the activation condition of the matching rule.                                                                                                                                          |
| The rule needs a value from supplier master data, but it is still empty | Switch on **Also run after master data lookup**.                                                                                                                                                                         |
| A field has a different value than the rule should write | Another rule may write the same target later. Check the order in the list (rank number) and the run order by scope; the later rule wins. |
| A date is not reformatted                                               | Reformat date expects `YYYY-MM-DD` as input.                                                                                                                                                                                         |

## Related

* [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) — conditions in depth
* [Custom Validation Rules](../custom-validation-rules.md) — check the transformed values
* [Layout Selection Rules](../layout-manager/layout-selection-rules.md) — choose the layout a document uses
* [Purchase Order Matching Rules](../more-settings/purchase-order/purchase-order-matching-rules.md)

## Detailed practical training

[Transformation rules: worked examples](complete-practical-guide.md) collects tested inputs and results per step, counter-examples, the limits of the preview and nine short video tutorials.
