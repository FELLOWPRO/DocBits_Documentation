# Troubleshooting

Common reasons why a script does not do what you expect, and what to check. The editor shows the script; the script list shows its trigger, execution order, version and status (see [Script Activation and Management](script-activation-and-management.md)).

## The script does not run at all

| Check | Explanation |
| --- | --- |
| Is the script **Active**? | An inactive script does not run during document processing. Check the switch on the script card. |
| Is the right version active? | Saving a draft does not activate it. In **Version History**, the version marked **ACTIVE** is the one that runs. |
| Is it assigned to the right document type? | A script runs only for documents of the document type selected in the script. |
| Is the trigger correct? | A script with `AFTER_FORMATTING` runs once per processing run and does not react to later edits by a user; for that, `ON_FIELD_CHANGE` is the trigger. See [Sample Scripts](scripting-in-docbits/sample-scripts/README.md#triggers). |
| Does another script overwrite the result? | Scripts with the same trigger run in execution order, and a script with a higher number can change a value again. Scripts with different triggers run in the order of the processing steps (for example **After Extraction** before **Before Validation**), whatever their numbers; **All** runs last. Check the trigger and **Execution order** chips on the cards. |

## The script runs, but the result is wrong or missing

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| A field stays empty or unchanged | The field name in the script differs from the field name of your document type | Compare the name with the field list of the document type. |
| `ValueError` when calculating | The value is empty or not a plain number, for example `1.234,56` or an empty string | Convert with `try` / `except ValueError` and use a default, as in the [examples](scripting-in-docbits/sample-scripts/README.md). |
| A table is not found | The table name in `tables_dict.get("...")` is not the name of your table | Check the table name of the document type. A script that works on `INVOICE_TABLE` finds nothing in another table. |
| A date or amount looks different than expected | Values are formatted with the document's date and amount format | Use `set_date_value()` and `set_amount_value()`, which apply the format, see [Field Functions](scripting-in-docbits/field-functions.md). |
| A search function raises `Fulltext search license is missing` | Fulltext search is not enabled for the organization | See [Fulltext & Vector Search Functions](scripting-in-docbits/fulltext-search-functions.md), or ask your DocBits contact. |

## How to find the cause

1. Reproduce the problem with a single test document in a test organization.
2. Make intermediate values visible: use `set_field_as_invalid()` or `set_field_as_valid()` with a message that contains the value, for example `f"net={net}"`. `print()` output goes to the server log, not to the editor. Remove such test messages afterwards.
3. Switch off other scripts of the document type temporarily, or compare their execution order, to find which script changes the value.
4. Change one thing at a time in a draft, test it, and only then make the draft the active version.
5. If you use the [AI Assistant in the Script Editor](script-ai-assistant.md), give it the symptom and a sample value; check its suggestion against this page before you activate it.

If the cause stays unclear, contact support with the script name, version, document type, trigger and a sample document.
