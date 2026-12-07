# Creating and Editing Scripts

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits Document Scripts Explained: Automate Custom Logic in Your Document Workflow
{% endembed %}

Create a script when you want DocBits to apply your own rule to every document of a document type. Scripts are written in Python. This page explains the editor and shows a first working example. Switching scripts on and off, versions and execution order are covered in [Script Activation and Management](script-activation-and-management.md).

## Create a script

1. Open **Settings → Document Processing → Document Types** and select **Scripts** on the card of the document type.
2. Click **New**. The script editor opens.
3. Fill in the fields at the top of the editor:

| Field | Meaning |
| --- | --- |
| **Name** | A meaningful name that describes the purpose of the script. |
| **Document Type** | The document type the script applies to. |
| **Sub Document Type** | Optional. Limits the script to a sub document type. |
| **Trigger On** | When the script runs, for example **After Extraction** or **Before Validation**. See the list in [Script](README.md). |
| **Execution order** | A whole number from 0 upwards. Scripts with a lower number run first. |

4. Write the code. Every script receives the document as `document_data`; the available functions are described under [Scripting in DocBits](scripting-in-docbits/README.md). The toolbar of the editor offers **Format**, **Undo Unsaved Changes**, **Save**, the AI chat ([AI Assistant in the Script Editor](script-ai-assistant.md)) and **Show Version History**.
5. Click **Save**.

## A first example

This script maps currency symbols and words to ISO codes. Set **Trigger On** to **After Extraction** and the document type to **Invoice**.

```python
currency_map = {
    "€": "EUR",
    "EURO": "EUR",
    "$": "USD",
    "£": "GBP"
}
currency_value = get_field_value(document_data, "currency", None)
if currency_value:
    currency_value = currency_value.upper()
    if currency_value in currency_map:
        currency_value = currency_map[currency_value]
    set_field_value(document_data, "currency", currency_value)
```

More examples are in the [sample scripts](scripting-in-docbits/sample-scripts/README.md).

## Before you rely on a script

A saved script can be active immediately and then runs on every new document of the document type. After saving, check the **Active/Inactive** status, test the script with representative documents and keep it inactive until the result is correct. See [Testing Scripts](testing-scripts.md).

To change a script that is already published, create a draft from its version history; see [Script Activation and Management](script-activation-and-management.md).
