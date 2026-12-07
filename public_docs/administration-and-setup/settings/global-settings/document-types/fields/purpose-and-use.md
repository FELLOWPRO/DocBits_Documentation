# Purpose and Use

**Field Settings** control, per document type, how every field is treated during processing and validation: whether it must be filled, whether users may see or edit it, whether a person has to confirm it, and how confident the recognition must be before a value is accepted without a warning.

Open the page under **Settings → Document Processing → Document Types** and select **Fields** on the card of the document type.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207.png" alt="Field Settings page of the Invoice document type with the recognition sliders at the top and the Invoice details field group with one row per field below"><figcaption><p>Field Settings of the Invoice document type: recognition sliders at the top, one row per field below.</p></figcaption></figure>

## When to change field settings

* A value is regularly missing or wrong and users must not be able to complete a document without it: mark the field **Required**.
* A value must always be checked by a person, for example an amount that is paid out: use **Force Validation**.
* A value is only shown for information or is filled by a script: use **Read Only** or **Hidden**.
* Too many fields are flagged with a low-confidence or low-match warning, or too few: adjust the **OCR** and **Match Score** thresholds.

## What to keep in mind

* A change applies to the selected document type only. Other document types keep their own settings.
* Changes in the field rows are applied when you click **Save Settings**. **Restore defaults**, **Create field** and **Create new group** act immediately.
* Settings such as **Required** and **Force Validation** change what users must do before a document can be validated. Check a few real documents after every change, ideally in a test organization first.

Details of every column are described in [Fields](README.md) and [Configuring Field Properties](configuring-field-properties-1.md).
