# Transformation rules: worked examples

This page complements [Transformation Rules](README.md). The overview explains what rules are, how to create them and when they run. Here you find, step by step, what each transformation does to a concrete value, which counter-examples to test and where a result can surprise you. Nine short videos walk through the same topics in the editor.

**A preview is a first check only.** It does not prove that a document was saved correctly, that a purchase order matched, or that an ERP received an export. Always test the saved result as well, with a matching value, a non-matching value, an empty value and an already processed value.

## Test a rule safely

1. Define the result you need, the target field and the format your target system expects.
2. Build the rule in the live preview and check every intermediate value.
3. Save the rule, reopen it and verify source, target, conditions and steps.
4. Test on a copy of a document or on a document type that is not used in production. Save the document, reload it and compare the stored value with the display value. For tables check the row count and the columns too.
5. Save again. Values must not keep changing and rows must not multiply.
6. If the process depends on it, verify the PO match and the ERP receipt separately. A transformation log proves neither.

**Run only once per document** counts a rule as applied only after it actually executes; a pass in which the condition does not match does not consume it. Test both the source and the pipeline, because run once does not protect against a wrong source or a wrong step.

<figure><img src="../../../../../.gitbook/assets/transformation-document-persisted-en-20261028.png" alt="A document after saving: the original value is kept in the source field and the transformed value INV-4711 is stored in the output field"><figcaption><p>After saving and reloading, the source field keeps the original value and the output field holds the transformed value.</p></figcaption></figure>

## Examples and counter-examples per step

Inputs and results below were verified with the server-side test of the rule editor. Such a test does not change saved documents.

### Calculate a value from a formula

The **Calculate** step sets a header field, a table column or a field-group field from a plain arithmetic formula. The formula accepts numbers with a dot decimal separator, brackets, a unary minus and the operators `+`, `-`, `*` and `/`. It reads `row.` columns, `header.` fields, `doc.` attributes and, in a field group, `group.` fields. It uses `default()`, `coalesce()` and, for a header target, `sum()`, `min()` and `max()`. The rule runs only when its **Only when** conditions match.

| Case | Input | Result | Watch out |
| --- | --- | --- | --- |
| Formula `row.UNIT_PRICE * row.PACK_CONTENT`, 2 decimals | `0.515` and `12` | `6.18` | The preview shows the working as `0.515 × 12 = 6.18`. |
| Round to decimals 2 | `1.005` | `1.01` | DocBits rounds half away from zero: `-1.005` becomes `-1.01`. |
| Round to decimals 0 to 6 | 2 decimals (default) | `6.18` | Set the decimals for each step from 0 to 6. The default is 2. |
| Valid result of zero | `1 - 1` | `0` | A result of `0` from valid numbers is written. |
| Empty field | `row.QUANTITY` is empty | unchanged | The reason in the log names the empty field. |
| Non-numeric field | `ABC` in `row.UNIT_PRICE` | unchanged | The reason in the log names the non-numeric field. |
| Division by zero | `row.AMOUNT / row.QUANTITY` with `row.QUANTITY` = `0` | unchanged | The reason in the log names the division by zero. |
| Header `sum(row.LINE_TOTAL)` | `74.16`, empty, `ABC` | `74.16` | Empty and non-numeric rows are skipped. The step fails only when no row has a number; `min()` and `max()` work the same way. |

The preview shows one sample input for each field that the formula reads. A field that a condition uses is typed once. For a header `sum()`, `min()` or `max()`, one value stands for one row.

A formula that reads its own target field cannot be saved unless **Run only once per document** is on. The message names the field and the option. A **Field group** rule has no run-once option, so a group formula that reads its own field is refused: the field cannot be calculated from itself.

### Change case, Trim and Sanitise

| Step | Input | Result | Watch out |
| --- | --- | --- | --- |
| Change case: UPPERCASE | `inv-4711` | `INV-4711` | An input that is already upper case stays unchanged. |
| Change case: lowercase | `INFO@BEISPIEL.DE` | `info@beispiel.de` | |
| Change case: Title Case | `acme gmbh` | `Acme Gmbh` | Abbreviations and proper names change more than expected. |
| Change case: Capitalise first | `aCME GMBH` | `Acme gmbh` | The remaining letters are lower-cased. |
| Trim, both sides | `··4711··` | `4711` | Spaces inside a value remain: `47 11` stays `47 11`. |
| Trim, left, character `0` | `004711` | `4711` | The characters form a set, not a prefix: `000` becomes empty. |
| Sanitise: keep letters and digits | `DE 123.456.789` | `DE123456789` | Punctuation can carry meaning; remove it only if the target system expects that. |
| Sanitise: keep letters | `DE-123` | `DE` | |
| Sanitise: keep digits | `DE-123` | `123` | |
| Sanitise: keep letters, digits and spaces | `ACME GmbH!` | `ACME GmbH` | |
| Sanitise: strip given characters | `ab-12/3.` | `ab123` | The input is a character class; put a hyphen at the end of the class so that it stays literal, for example `.-`. |

`·` marks one space. Enter real spaces in DocBits.

Video: Clean text

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-02-text-cleaning-preview-admin/v1/en.mp4" %}
Case, Trim and Sanitise with worked examples and counter-examples.
{% endembed %}

### Pad, Truncate, Prefix and Suffix

| Step | Input | Result | Watch out |
| --- | --- | --- | --- |
| Pad: length 10, `0`, left | `4711` | `0000004711` | |
| Pad: length 10, `0`, left | `12345678901` | `12345678901` | Padding never shortens a value. |
| Pad: length 6, `_`, right | `ABC` | `ABC___` | |
| Truncate: 10 | `ABCDEFGHIJKL` | `ABCDEFGHIJ` | The removed part is lost; different references can become identical. |
| Affix: add prefix `INV-` | `4711` | `INV-4711` | |
| Affix: add prefix `INV-` | `INV-4711` | `INV-4711` | An exact prefix that is already present is not added twice. |
| Affix: add suffix `-DE` | `4711` | `4711-DE` | |
| Affix: strip prefix `Art.-Nr. ` | `Art.-Nr. 4711` | `4711` | Matching is case-sensitive: `ART.-NR. 4711` stays unchanged. |
| Affix: strip prefix `Art.-Nr. ` | `Art.-Nr. Art.-Nr. 4711` | `Art.-Nr. 4711` | One occurrence is removed per run, so repeated saves can keep shortening a value. Test a second run. |
| Affix: strip suffix ` EUR` | `123 EUR` | `123` | Only acts at the matching end: `123 EUR netto` stays unchanged. |

Video: Pad, Truncate, Prefix and Suffix

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-03-numbers-and-affixes-preview-admin/v1/en.mp4" %}
Pad, Truncate, Prefix and Suffix with worked examples and counter-examples.
{% endembed %}

### Take a slice, Extract and Find & replace

These three steps must read from **another field** than the one they write to. The editor requires a separate source, and **Run only once per document** does not lift this requirement.

| Step | Input | Result | Watch out |
| --- | --- | --- | --- |
| Take a slice: start 0, length 4 | `2026-10-28` | `2026` | Counting starts at 0; a value shorter than the slice stays as it is. |
| Take a slice: start 3, end 7 | `DE-4711-X` | `4711` | The end position is excluded. |
| Take a slice: start -4 | `INV-4711` | `4711` | Negative positions count from the end. |
| Extract: pattern `PO[- ]?(\d+)`, group 1 | `Order PO-45001234` | `45001234` | Group 0 returns the whole match. |
| Extract: same pattern | `Invoice 4711` | empty | No match produces an empty value; only the first match is used. |
| Find & replace: `\s+` with one space | `ACME····GmbH` | `ACME·GmbH` | No match leaves the input unchanged. |
| Find & replace: `-` with `/`, count 1 | `AB-CD-EF` | `AB/CD-EF` | Count 0 replaces every match. |

Video: Substrings and patterns

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-04-substrings-and-patterns-preview-admin/v1/en.mp4" %}
Cut, Extract and Replace with worked examples and counter-examples.
{% endembed %}

### Map values (per table row)

| Case | Input | Result | Watch out |
| --- | --- | --- | --- |
| `STK → PCE`, ignore case | `stk` | `PCE` | |
| `STK → PCE` | `PCE` | `PCE` | A value that is already normalised stays unchanged. |
| `STK → PCE`, no fallback | `BOX` | `BOX` | With a blank no-match value the input is kept. |
| `STK → PCE`, fallback `C62` | `BOX` | `C62` | A fallback overwrites every value without a pair. |
| Strip prefix, keep alphanumeric, UPPERCASE | `Art.-Nr. ab-12/3` | `AB123` | Use only if your purchase orders use exactly this form. |

Spaces are not trimmed automatically; add **Trim** first if needed. Pairs such as `A → B` and `B → C` can turn `A` into `C` across two runs. Test every output code again as an input.

Video: Value mappings

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-05-value-mapping-preview-admin/v1/en.mp4" %}
Value mappings and rules per table row.
{% endembed %}

### Reformat date and Format number

| Step | Input | Result | Watch out |
| --- | --- | --- | --- |
| Reformat date: `%d.%m.%Y` | `2026-10-28` | `28.10.2026` | The input must be in the stored form `YYYY-MM-DD`. |
| Reformat date: `%d.%m.%Y` | text without a date | unchanged | Unreadable text stays unchanged. |
| Format number: `de_DE`, 2 decimals | `1234.5` | `1234,50` | No thousands separator; this is formatting, not a conversion. |
| Format number: `en_US`, 2 decimals | `1234.5` | `1234.50` | |

For a date field, the stored value can remain ISO while the displayed format changes. Verify stored and displayed values separately.

Video: Dates and numbers

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-06-dates-and-numbers-preview-admin/v1/en.mp4" %}
Format dates and numbers correctly.
{% endembed %}

### Copy from another field, Fix value and Clear

| Step | Input | Result | Watch out |
| --- | --- | --- | --- |
| Read from another field, Trim, UPPERCASE | `··po-4711··` | `PO-4711` | The source stays unchanged: this is a copy with processing, not a move. |
| Fix value `EUR` | `USD` | `EUR` | Overwrites the existing value and is not a currency conversion. Restrict it with a condition. |
| Fix value `EUR` | empty | `EUR` | |
| Clear | `Altwert` | empty | Empties the value; the field and the document remain. |

To fill only empty targets, add the condition **target is empty** and use **Fix value**. A separate "default" step does not exist in the editor's step menu.

Video: Copy fields, fixed values, Clear

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-07-field-copy-and-defaults-preview-admin/v2/en.mp4" %}
Carry over fields, fixed values, Clear and default values.
{% endembed %}

### Rebuild table rows

**Clear all rows** deletes the rows of the selected table; **Add a row** adds a row before the first or after the last row, using a fixed value or a header field for each column. This is not an automatic summation of existing lines.

* The order matters. **Clear all rows**, then **Add a row** gives the new row. The reverse order removes the row that was just added.
* Without a preceding **Clear all rows**, every save appends another row.
* Rebuilding lines can change row identities and remove an existing purchase order assignment. For an invoice that is deliberately matched on the total you additionally need a suitable [purchase order matching rule](../more-settings/purchase-order/purchase-order-matching-rules.md).
* A column rule runs after the table rules, so it also cleans up newly added rows.
* Check the row count, the column values and the matching status again after a second save.

Video: Rebuild table rows

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-08-table-rows-preview-admin/v1/en.mp4" %}
Rebuild table rows with Clear all rows and Add a row.
{% endembed %}

### Routing, order, master data and repetitions

**Routing** writes the sub-organisation of the document, either as a fixed selection or mapped from a source value. It does not grant user permissions and does not make approval decisions. Use only existing sub-organisations and test the opposite case.

Scopes run in the order header field, routing, table rows, table column. A cleaned header value can therefore already be read by a routing rule. **Also run after master data lookup** adds a pass before PO matching so that a rule can use values filled in from master data; it does not move the other passes there. Together with **Run only once per document**, the rule waits for that pass during the first extraction. Check the execution log for condition, result and phase, and reload the document to confirm the stored effect.

<figure><img src="../../../../../.gitbook/assets/transformation-routing-phases-en-20261028.png" alt="Rule options Run only once per document and Also run after master data lookup in the transformation rule editor"><figcaption><p>The options for one-time execution and the additional pass after the master data lookup (unsaved preview).</p></figcaption></figure>

Video: Routing and execution

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-09-routing-and-execution-preview-admin/v1/en.mp4" %}
Routing, order, master data and repetitions.
{% endembed %}

### Basics and scopes

Video: Basics, scopes and safe tests

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-01-foundations-preview-admin/v2/en.mp4" %}
Choose a scope, configure source and target, and verify the result.
{% endembed %}

## Limits

Transformation rules do not run OCR again and do not complete an ERP posting. The **Calculate** step does only the arithmetic that you write; it does not know units, currencies or exchange rates. A header `sum()`, `min()` or `max()` reads only the table that the validation screen shows. Routing is limited to the sub-organisation. A preview, a saved value, a PO match and an ERP receipt are separate checks.

## Training document

{% file src="../../../../../.gitbook/assets/transformation-training-invoice-en-20261028.pdf" %}
Download training invoice
{% endfile %}

The fictitious invoice contains two lines, different unit representations and a purchase order reference in free text. Use it to try the examples above.
