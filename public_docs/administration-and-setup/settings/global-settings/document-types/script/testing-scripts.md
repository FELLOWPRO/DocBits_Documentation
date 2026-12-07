# Testing Scripts

A script changes document data automatically. A faulty script can write wrong values into every document of a document type, so test every script before it runs on real documents. This is especially important in customer environments such as sandbox, demo and production.

The script editor has no **Test** button. You test a script by processing real or test documents, as described below.

## How to test a script

1. **Work in a test organization or a development environment first.** Do not try out a new script in production.
2. **Keep the script inactive while you test.** Create the script or a draft of the changed version and leave it inactive, or switch it off. See [Script Activation and Management](script-activation-and-management.md): a published version is read-only, so changes are made in a draft and made active only when ready.
3. **Choose representative documents.** Include a normal document, documents with missing values and a document with unusual values such as other currencies or dates.
4. **Switch the script on and process the documents.** Upload them or restart existing test documents so that the script runs at its trigger.
5. **Check the result.** Compare the field values with what you expect. On the validation screen of a document the script log lists the scripts that ran (name, trigger, status, last execution and time spent), so you can see whether your script ran and whether it failed.
6. **Fix and repeat.** Edit the draft, save it and run the same documents again until the result is correct.
7. **Roll out.** Make the tested version active in the target environment and check the first real documents.

## Typical mistakes

* A wrong **Trigger On** or **Execution order**: the script runs too early or too late, or after another script that overwrites its result. The execution order only sorts scripts with the same trigger.
* A misspelled field name: `get_field_value` then returns the default value, and `set_field_value` creates a new field instead of filling the existing one. Check the technical field names on the [Fields](../fields/README.md) page.
* A script that works on one document but fails on documents with an empty value: always test with empty values.

If the script fails or shows no effect, check the status in the script log first, then the code. The [AI Assistant](script-ai-assistant.md) can help to explain an error.
