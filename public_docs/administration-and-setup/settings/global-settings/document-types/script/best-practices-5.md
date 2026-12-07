# Best Practices

Recommendations for scripts that run in DocBits document processing. For the mechanics, see [Script Activation and Management](script-activation-and-management.md) and [Scripting in DocBits](scripting-in-docbits/README.md).

## Keep each script small and single-purpose

* One script per task, for example "calculate due date" or "check supplier". Small scripts are easier to test, switch off and explain.
* Several scripts on a document type run one after the other. Set the **Execution order** when one script depends on the result of another script with the same trigger (lower numbers run first). Scripts with different triggers run in the order of the processing steps.
* Give each script a name that says what it does.

## Choose the trigger deliberately

* Use `AFTER_FORMATTING` for checks and calculations on freshly processed documents; it runs once per processing run.
* Use `ON_FIELD_CHANGE` only for rules that must react while a person edits a document, such as "required if". It runs every time a field changes, so keep these scripts short.
* The list of triggers is in [Sample Scripts](scripting-in-docbits/sample-scripts/README.md#triggers).

## Use the functions that DocBits provides

* Read and write values with `get_field_value()` and `set_field_value()` and check the result with `set_field_as_invalid()` and `set_field_as_valid()`, so users see a clear message on the field.
* Guard calculations: a field can be empty, and `float("abc")` raises an error. Wrap conversions in `try` / `except ValueError` and use default values.
* Do not rely on `print()`; its output goes to the server log and is not visible in the editor.

## Test before you activate

* Test every new or changed script in a test organization with representative documents, including documents with empty fields and with unusual values.
* A published version is read-only. Change it by creating a draft from **Version History**, test the draft, and then make it the active version. Keep the previous version available for going back.
* Scripts that change statuses, create tasks or export documents have effects downstream. Test them with particular care.

## Keep scripts safe and traceable

* Do not put passwords, tokens or other secrets into a script.
* Switch off a script that is no longer needed (**Inactive**) instead of leaving it active with an unclear purpose.
* Add short comments that explain the business reason ("Supplier X always sends the net amount without freight"), not only what the code does.
