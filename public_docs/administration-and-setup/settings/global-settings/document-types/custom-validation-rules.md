# Custom Validation Rules

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/custom-validation-rules/v1/en.mp4" %}

## Overview

Custom validation rules let an administrator define **their own checks** on the data DocBits extracts from a document — without writing a script and without waiting for a product change.

A rule answers three questions:

1. **Where** is the problem shown? On a header field, or on a cell of a table row.
2. **When** does the rule apply? Always, or only for documents (or rows) that meet a condition — see [Rule Conditions (Applies when)](rule-conditions-applies-when.md).
3. **What** must be true? A field must be filled, match a format, lie in a range, match a list, compare correctly with another field, or add up.

When the check fails, DocBits marks the field or cell on the **validation screen** and shows your message — exactly like a built-in check. With the severity **Error** the document cannot be validated until the problem is fixed. With **Warning** the document is held as well, but the user can clear it by acknowledging the message on the field, without changing the value — see [Acknowledge a warning on the validation screen](custom-validation-rules.md#acknowledge-a-warning-on-the-validation-screen).

Rules are defined per **document type** and run on every document of that type: during processing and every time the document is saved.

Everyone who can open the settings can read the rules and test them. Creating, editing, activating, importing and deleting rules requires an **organization administrator**; other users get an "organization administrator required" error.

### Problems they solve

| Business requirement                                         | Without custom rules                   | With a custom rule                                                                                |
| ------------------------------------------------------------ | -------------------------------------- | ------------------------------------------------------------------------------------------------- |
| German invoices over 250 EUR must show the supplier's tax ID | a script, or users have to remember it | **Required** on Supplier Tax ID, _applies when_ origin is DE and total amount is greater than 250 |
| A supplier's invoice numbers always look like `INV-123456`   | typos reach the ERP                    | **Pattern** `^INV-\d{6}$` on Invoice Number for that supplier                                     |
| Every article line needs a quantity above zero               | lines with quantity 0 are exported     | **Range** (minimum 0.01) on the Quantity column                                                   |
| The due date must not be before the invoice date             | wrong payment runs                     | **Compare fields**: Due Date on or after Invoice Date                                             |
| The lines must add up to the net amount                      | only the fixed built-in check          | **Formula** `sum(row.NET_AMOUNT) == header.total_net_amount` with your own tolerance              |
| Only currencies your ERP knows are allowed                   | export errors in the ERP               | **List of Values** on Currency                                                                    |
| Flag unusual values without forcing a correction             | a script, or users have to remember it | any rule with the severity **Warning** — the user confirms the value with **Acknowledge**         |

## Enable custom validation rules

Custom validation rules are switched on **per document type**. There is no organisation-wide switch.

1. Go to **Settings → Document Processing → Document Types**.
2. On the card of the document type, click the **settings** (gear) icon.
3. Open the **Custom Validation Rules** section and turn the toggle on.
4. Click **Manage validation rules** to open the rule list.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207.png" alt="The rule toggles in the additional settings of a document type: Manage Layouts, Custom Validation Rules and Transformation Rules"><figcaption><p>The toggles for Manage Layouts, Custom Validation Rules and Transformation Rules</p></figcaption></figure>

From now on the card of the document type also shows a **Validation Rules** link, and a **Logs** link for the execution logs.

<figure><img src="../../../../.gitbook/assets/doc-types-rules-links.png" alt="The document type card with the Validation Rules link"><figcaption><p>The links on the document type card</p></figcaption></figure>

{% hint style="warning" %}
**The toggle changes how the amount checks run.** While custom validation rules are on for a document type, the amount checks are carried out by rules: the totals check ("total amount = net amount + tax amount") comes back as an **active system default rule** (`totals_sum_check_us` / `totals_sum_check_eu`), so you do not need to recreate it. The line amount / discount checks (`line_total_math*`) are system defaults that are **inactive** by default; activate the one that fits your documents if you rely on it. See [System default rules](custom-validation-rules.md#system-default-rules-catalog). All other field validations (required fields, formats, master data) keep running.
{% endhint %}

## The rule list

**Document Types → (document type) → Validation Rules** lists every rule of the document type.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207.png" alt="The Custom Validation Rules list with the Field group level filter, the Import and Export buttons and the open row menu of a rule"><figcaption><p>The rule list: filter by level and state, Import and Export in the toolbar, and the row menu with Edit, Duplicate, Export and Delete.</p></figcaption></figure>

Each card shows the rule's name and description, and the badges for its **level** (Header / Line / Table / Field group), **severity** (Error / Warning), the **field** the error is attached to and its **source**. Use the switch on the right to activate or deactivate a rule, and the **⋮** menu to edit, duplicate, export or delete it. Filter the list by level (**All / Header / Line / Table / Field group**) and by state (**All / Active / Inactive**), or search it. Each card also shows who changed the rule last and when. The switch is saved immediately.

The toolbar has **Import** and **Export** buttons. Export writes the rules of the document type to a file; Import reads such a file into the same or another document type or organization. The **⋮** menu of a rule also offers **Export** for that single rule. Check imported rules with **Test rule** before you rely on them.

### System default, Customized and Custom rules

| Source             | What it is                                                           | What you can do                                                                                                                                                                                                 |
| ------------------ | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **System default** | A rule shipped with DocBits for all organisations.                   | It cannot be edited directly — the builder shows "This is a system default rule and cannot be edited." Click **Customize** to create your own editable copy, or switch it off to stop it for your organisation. |
| **Customized**     | A system default that your organisation has changed or switched off. | Edit it like your own rule. **Reset to Default** deletes your copy and brings back the original.                                                                                                                |
| **Custom**         | A rule your organisation created.                                    | Edit, **Duplicate**, **Delete**.                                                                                                                                                                                |

Changes to system defaults never affect other organisations.

### System default rules catalog

DocBits ships these system default rules for the document type Invoice (several are also provided for other document types such as credit notes). Switch on the ones you need; Active means the rule runs without any action from you.

| Rule key | Checks | Default state |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Total amount = net amount + tax amount (tolerance 0.05 / 0.10; skipped for electronic documents) | **Active** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Line total = quantity × unit price, with the discount variants | Inactive |
| `lines_sum_matches_net` | Lines add up to the net amount (Warning) | Inactive |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | German VAT ID format, SEPA IBAN format, allowed German tax rates | Inactive |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Date plausibility | Inactive |
| `line_quantity_positive` | Quantity above zero on lines | Inactive |

## Create a rule

Click **New rule**. The builder has three steps. **Test rule** and **Save** are at the top right. **Save** stores the rule and activates it at once; switch it off in the list if it should not run yet.

### Step 1 — Name & scope

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207.png" alt="Step 1 of the validation rule builder with the four rule levels Header field, Table line, Whole table and Field group"><figcaption><p>Step 1 for a header field rule. The four level buttons decide what the rule can see and where the error lands.</p></figcaption></figure>

| Setting                            | What it does                                                                                                                                                                      |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Rule level**                     | What the rule looks at and where the error is shown — see [Rule levels](custom-validation-rules.md#rule-levels).                                                                  |
| **Severity**                       | **Error** marks the field invalid and blocks validation until the value is corrected. **Warning** also holds the document, but the user can clear it with **Acknowledge** on the validation screen without changing the value. |
| **Rule Name**                      | Shown in the list, in the logs and to administrators. Make it describe the rule ("Supplier tax ID required for German invoices").                                                 |
| **Rule key**                       | A technical key generated from the name. It stays the same when you rename the rule later. Click the pencil to choose your own key before the first save; after that it is fixed. |
| **Description**                    | Optional explanation for other administrators.                                                                                                                                    |
| **Table name**                     | _Table line only._ The table whose rows are checked, for example `INVOICE_TABLE`.                                                                                                 |
| **Attach error to field / column** | The field (or, for table lines, the column) that shows the error on the validation screen.                                                                                        |
| **Log execution**                  | Writes one log entry per evaluation, including why the rule applied or not. See [Rule Execution Logs](rule-execution-logs.md).                                                          |

#### Rule levels

| Level            | Runs                                            | Error is shown on           | Can read                                                                         | Typical rule                                         |
| ---------------- | ----------------------------------------------- | --------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------- |
| **Header field** | once per document                               | a header field              | `header.*`, `doc.*`                                                              | "Supplier tax ID is required for German invoices"    |
| **Table line**   | once for every row of the selected table        | the cell of the failing row | `row.*` (the current row), `header.*`, `doc.*`                                   | "Quantity must be greater than zero"                 |
| **Whole table**  | once per document, looking at all rows together | a header field              | totals over the rows (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | "The line net amounts must add up to the net amount" |
| **Field group**  | once for every instance of a field group       | the field group instance    | the fields of the group (`group.*`), `header.*`, `doc.*`                         | a check that applies to every instance of a repeated field group |

**Whole table** rules only offer the **Formula** check; the other checks are not available at this level. For a **Field group** rule, step 1 shows a **Field group** picker (the rule is listed with the badge *Field group · name*).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207.png" alt="Step 1 of a Field group rule with the Field group picker next to the rule name and key"><figcaption><p>Step 1 of a Field group rule: the Field group picker replaces the target field. The picker is empty when no layout has a repeatable group.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207.png" alt="Step 1 for a table line rule with the table name and the column that shows the error"><figcaption><p>A table line rule: the table and the column that shows the error</p></figcaption></figure>

### Step 2 — Applies when

Decide whether the rule runs for every document or only for some. Leave it empty to check every document. Otherwise add condition lines — for example "Document Origin is Deutsch" and "Total Amount greater than 250" — and combine them with **All** / **ANY** and nested groups.

<figure><img src="../../../../.gitbook/assets/applies-when-nested-example.png" alt="An Applies when condition"><figcaption><p>The check only runs for German documents above 250 with EUR or no currency</p></figcaption></figure>

For table line rules, the condition can also use the columns of the current row, and it is evaluated **row by row**: rows that do not match are simply not checked.

<figure><img src="../../../../.gitbook/assets/applies-when-row-condition.png" alt="A row condition"><figcaption><p>Only article lines (rows with an item number) are checked</p></figcaption></figure>

Conditions are explained in detail — every field, operator and comparison rule, with many examples — on [Rule Conditions (Applies when)](rule-conditions-applies-when.md). A condition on the header or the whole table can also look at the text on the document itself (**Document text** fields such as _Document Content_ and _First Page Content_, marked **Slower**) — see [Document text](rule-conditions-applies-when.md#document-text-doc).

### Step 3 — Check: what must be true

Pick one check. The settings below the cards change with the check you pick.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207.png" alt="Step 3 of the rule builder with the seven checks Required, Formula, Pattern, Range, Compare fields, Allowed values and List of Values"><figcaption><p>The seven checks. Required needs no further settings.</p></figcaption></figure>

#### Required — field must have a value

Fails when the field is empty (missing, or only spaces). No further settings.

Use it together with **Applies when** to make a field **conditionally** required. A field that must always be filled is better configured as a required field in the field settings.

> _Supplier Tax ID is required_ — applies when _Document Origin is Deutsch_ and _Total Amount greater than 250_.

#### Formula — amounts must add up

An arithmetic comparison. The expression contains exactly **one** comparison (`==`, `!=`, `>`, `>=`, `<`, `<=`); both sides can use `+ - * /`, numbers, brackets and field references.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207.png" alt="A Whole table rule with the Formula check, a tolerance and placeholders in the error message"><figcaption><p>A whole-table formula with a tolerance and placeholders in the message. Whole table rules offer only the Formula check.</p></figcaption></figure>

* Click the chips under the expression to insert functions and field prefixes: `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. While you type a field name, a list of matching fields opens.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` work over all rows and are only available at the level **Whole table**. `count()` counts the rows in which the column is filled.
* `default(header.discount, 0)` uses `0` when the field is empty; `coalesce(header.a, header.b, 0)` uses the first filled value.
* **Tolerance**: for `==` and `!=`, differences up to this amount count as equal. Use `0.01` or `0.05` to absorb rounding. It has no effect on `<`, `>`, `<=` and `>=`.
* Empty or unreadable amounts count as `0`. A division by zero skips the rule instead of raising an error.
* In the error message, `{actual}` is replaced by the result of the left side and `{expected}` by the result of the right side.

Examples:

| Purpose                                    | Level        | Expression                                                                 | Tolerance |
| ------------------------------------------ | ------------ | -------------------------------------------------------------------------- | --------- |
| Header totals are consistent               | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01      |
| Lines add up to the net amount             | Whole table  | `sum(row.NET_AMOUNT) == header.total_net_amount`                           | 0.05      |
| Line amount = quantity × unit price        | Table line   | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`                          | 0.01      |
| Tax not higher than 19 % of the net amount | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19`                | –         |
| At least one line                          | Whole table  | `count(row.ITEM_NUMBER) >= 1`                                              | 0         |

#### Pattern — match a format / regex

The value must match a **regular expression**. The expression searches the value, so anchor it with `^` (start) and `$` (end) when the whole value must match. Tick **Case-insensitive match** if case does not matter.

| Format                                             | Regular expression               |
| -------------------------------------------------- | -------------------------------- |
| `INV-` followed by six digits                      | `^INV-\d{6}$`                    |
| German VAT ID                                      | `^DE\d{9}$`                      |
| Purchase order starting with 45 and 10 digits long | `^45\d{8}$`                      |
| Only digits                                        | `^\d+$`                          |
| IBAN (rough check)                                 | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

#### Range — between min and max

The value must be a number between **Minimum** and **Maximum** (both included). Fill in one or both. A value that is not a number fails. Formatted amounts such as `1.234,56` are understood.

The bounds themselves are typed as plain numbers: an optional sign and digits, with a comma accepted as the decimal separator (`0,5`). Thousands separators, exponents and words are refused when you save, with a hint that the bound is not a number. Fill in at least one bound, because a range without a minimum and a maximum is not saved, and keep the minimum at or below the maximum.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207.png" alt="A table line rule with the Range check and a minimum of 0.01"><figcaption><p>Range with a minimum only: quantities must be at least 0.01</p></figcaption></figure>

#### Compare fields — e.g. due date ≥ invoice date

Compares the value of a field with another field, with **today** or with a fixed value, using _equal to_, _not equal to_, _greater than_, _less than_, _on or after (≥)_ or _on or before (≤)_. Numbers are compared as numbers and dates as dates.

* Due Date **on or after (≥)** Invoice Date
* Invoice Date **on or before (≤)** today — no invoices dated in the future
* Discount **less than** 100

#### Allowed values — from a fixed list

The value must be one of the values you type, **one value per line**. Optionally case-insensitive. Good for short, stable lists (`EUR`, `CHF`, `USD`).

#### List of Values — from a named LOV

Like _Allowed values_, but the values come from a shared **List of Values** managed under **Settings › List of Values**. Pick the list instead of retyping it; when the list changes, the rule uses the new values (after a short caching delay). Only the list entries' values count, not their labels.

{% hint style="info" %}
Except for **Required**, every check **passes when the value is empty**. A Pattern rule on the Purchase Order does not complain about invoices without a purchase order. If an empty value is a problem too, add a Required rule, or limit the rule with _Applies when … is not empty_.
{% endhint %}

#### Error message and error code

* **Error message shown to the processing user** — the text on the validation screen. Say what is wrong **and** what to do: "Supplier tax ID is missing. German invoices over 250 EUR must show it."
* **Error code** — a short technical code, for example `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. It appears in exports and logs and lets you group errors.

#### When a save skips a field

A validation rule needs a position on the document page. If a field carries a value but has no position on the page, no rule can be attached to it — and saving then does not report a plain success: DocBits names each skipped field and says that the rule was not saved for it.

Give the field a position in the template or in the mapping, then save the rule again.

## Test rule

Click **Test rule** to run the current version of the rule — saved or not — against a document. Enter a **Document ID**, or switch to **By Document JSON** and paste extracted data. **Nothing is saved**, and the document is not changed.

The result is one of three outcomes:

| Outcome                              | Meaning                                                                                                              |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------- |
| **Rule failed — error raised**       | The condition matched and the check failed. The message is shown exactly as the user would see it.                   |
| **Rule passed**                      | The condition matched and the check passed. Table line rules show the result per row ("4 of 4 checked rows passed"). |
| **Rule skipped — scope not matched** | The _Applies when_ condition was false for this document, so nothing was checked and no error was raised.            |

<figure><img src="../../../../.gitbook/assets/validation-rule-test-failed-20261207.png" alt="Test rule dialog showing Rule failed with the configured error message"><figcaption><p>The test document has no purchase order number: the rule fails and shows the configured message.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped-20261207.png" alt="Test rule dialog showing Rule skipped, scope not matched"><figcaption><p>The Applies when condition does not match the test document, so the rule is skipped and no error is raised.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test rule: per-row results"><figcaption><p>A table line rule reports every checked row</p></figcaption></figure>

Test every new rule on at least one document that should fail, one that should pass and one that should be skipped.

## When rules run

* **During processing**, together with the other validations, after extraction and transformation rules.
* **On every save** of the document on the validation screen.
* **After a rule change**, existing documents are **not** re-checked all at once. Each document is re-checked with the new rules the next time it is saved or reprocessed. Documents that are already exported are not affected.
* Rules with the severity Error run before rules with the severity Warning; within each group the order is fixed by the rule key. There is no priority setting. A field shows **one** error: if two rules fail on the same field, the first one wins; later rules do not overwrite it.
* Warnings are collected separately and never hide an error: a field that also fails a hard rule shows only the error, and there is nothing to acknowledge there.
* If a rule cannot be evaluated — for example a division by zero in a formula — it is skipped. A broken rule never marks a document invalid by mistake.

## Acknowledge a warning on the validation screen

A failing rule with the severity **Warning** holds the document the same way an error does: until the field is acknowledged, the document cannot be validated. The difference is what the user has to do.

On the validation screen the rule's message appears under the field, together with the button **Acknowledge**. One click confirms every warning on that field without changing its value. The message is then replaced by the note **Acknowledged. Changing the value asks again.**

The confirmation belongs to the value it was given for. If the user edits the value, re-extracts it or the field is re-checked with a different result, the warning comes back and has to be acknowledged again. A field that shows a hard error instead is not acknowledgeable — correct the value there.

On a read-only document the button is not shown, so a warning there has to be resolved by someone who can edit the field.

The **Acknowledge** button is offered for header fields.

## Logs

Switch on **Log execution** in a rule to record its evaluations. The option is off by default. Every evaluation then appears under **Document Types → (document type) → Logs**, with the outcome (**passed**, **failed** or **skipped**), the document and the condition trace that explains why. The same page shows the logs of transformation and layout selection rules.

Search by rule key, rule ID or document, and narrow the list by rule type, outcome, whether the rule was executed and a date range. See [Rule Execution Logs](rule-execution-logs.md) for the filters, the columns, the entry details and the notes on table growth. Switch **Log execution** off again when you have finished analysing the rule.

## Recipes

Copy these rules as a starting point. Field and column keys are those of the standard **Invoice** document type; adjust them to your document types.

**1. Supplier tax ID for German invoices above 250 EUR** Header field · Error · attach to _Supplier Tax ID_ · Applies when **All**: _Document Origin_ is _Deutsch_, _Total Amount_ greater than _250_ · Check **Required** · Message "Supplier tax ID is missing. German invoices over 250 EUR must show it." · Code `REQUIRED_CONDITIONAL`.

**2. Header totals add up** (a stricter variant of the active system default `totals_sum_check_*`) Header field · Error · attach to _Total Amount_ · always · **Formula** `header.total_amount == header.total_net_amount + header.total_tax_amount`, tolerance `0.01` · Message "Total {actual} does not equal net plus tax ({expected})."

**3. Lines add up to the net amount** (similar to the inactive system default `lines_sum_matches_net`) Whole table · Error · attach to _Total Net Amount_ · always · **Formula** `sum(row.NET_AMOUNT) == header.total_net_amount`, tolerance `0.05` · Message "Line net amounts add up to {actual}, but the invoice net amount is {expected}." · Code `LINES_HEADER_MISMATCH`.

**4. Quantity must be positive on article lines** Table line · Error · table `INVOICE_TABLE`, column `QUANTITY` · Applies when _row.ITEM\_NUMBER_ is not empty · **Range** minimum `0.01` · Code `OUT_OF_RANGE`.

**5. Line amount = quantity × unit price** Table line · Warning · column `NET_AMOUNT` · always · **Formula** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, tolerance `0.01`.

**6. Invoice number format of one supplier** Header field · Error · _Invoice Number_ · Applies when _Supplier ID_ is _20723_ · **Pattern** `^INV-\d{6}$`.

**7. Due date not before invoice date** Header field · Error · _Due Date_ · always · **Compare fields** Due Date _on or after (≥)_ Invoice Date · Code `DATE_ORDER`.

**8. No invoices dated in the future** Header field · Error · _Invoice Date_ · always · **Compare fields** Invoice Date _on or before (≤)_ today.

**9. Only approved currencies (confirm instead of correct)** Header field · **Warning** · _Currency_ · always · **List of Values** _approved\_currencies_ · Code `VALUE_NOT_ALLOWED`. The user has to acknowledge the warning before the document can be validated.

**10. Purchase order required above 5,000** Header field · Error · _Purchase Order_ · Applies when _Total Amount_ greater than _5000_ · **Required**.

## Best practices

* **Start as a warning.** Because saving activates a rule immediately, choose the severity **Warning** for a new rule, watch it for a few days (Test rule, logs), then switch it to **Error**. Users are not forced to correct the value, but they are stopped until they acknowledge each hit.
* **One rule, one message.** Several small rules with clear messages are easier to understand than one big formula.
* **Use Applies when instead of copies.** One rule with a condition is better than five copies for five suppliers.
* **Be tolerant with money.** Always give amount formulas a tolerance.
* **Name rules after the business rule**, not after the technique ("Due date not before invoice date", not "Compare rule 3").
* **Switch Log execution off** once a rule works; it writes an entry on every save.

## Troubleshooting

| Symptom                                     | What to check                                                                                                                                      |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| The rule never raises an error              | Is the feature enabled for the document type and the rule **Active**? Run **Test rule** on the document: "skipped" means _Applies when_ was false. |
| An empty field is not reported              | Only **Required** reports empty values. Add a Required rule.                                                                                       |
| The line amount checks are not running      | The system defaults `line_total_math*` are inactive by default. Activate the one that fits, or create a Formula rule (recipe 5). The totals check is an active system default.                                                              |
| A changed rule has no effect on a document  | Documents are re-checked on their next save. Save or reprocess the document.                                                                       |
| A Pattern matches values it should not      | Patterns search inside the value. Anchor with `^` and `$`.                                                                                         |
| Only one of two errors is shown on a field  | A field shows the first failing rule only (errors before warnings). Attach one of the rules to another field, or merge them into one rule.                                      |
| Table columns are missing in _Applies when_ | They are only available at the level **Table line**.                                                                                               |
| The system default rule cannot be changed   | Click **Customize** to create your own copy.                                                                                                       |

## Related

* [Rule Conditions (Applies when)](rule-conditions-applies-when.md) — conditions in depth
* [Transformation Rules](transformation-rules/) — correct values before they are validated
* [Layout Selection Rules](layout-manager/layout-selection-rules.md) — choose the layout a document uses
* [Setting Validation and Match Score](fields/setting-validation-and-match-score.md) — validation settings per field

**How do I make the invoice number mandatory?** · [Fields and rules](../../../../practice/50-cases.md#set-3)
