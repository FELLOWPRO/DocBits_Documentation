# Setting Validation and Match Score

**Force Validation**, **OCR** and **Match Score** decide when a field value needs a person's attention. They are separate settings and can be set for each field of a document type.

Open **Settings → Document Processing → Document Types**, select **Fields** on the card of the document type, and use **Search by Name** to find a field, for example `invoice_id` (shown as **Invoice number**). Click **Save Settings** after every change.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_choose_column_type.png" alt="Field settings with separate Force validation, OCR and Match Score columns."><figcaption><p>Force Validation, OCR and Match Score are separate columns in the field row.</p></figcaption></figure>

## Force Validation

When **Force Validation** is on, a user must confirm the value of the field on the validation screen. Until then the field is reported as "requires validation" and the document is not ready. Use it for values where an error is expensive, such as amounts or bank details.

* It is separate from **Required**. **Required** only checks that the field has a value; marking a field as required does not switch Force Validation on.
* It has no effect on fields that are **Hidden** or **Read Only**, so the checkbox can be unavailable for them.
* It does not create a comparison rule or a regular expression. Custom checks are configured separately, see [Custom Validation Rules](../custom-validation-rules.md).

## OCR threshold

The **OCR** value is the minimum recognition confidence (0 to 100) a value needs. If the confidence of an extracted value is lower and nobody has confirmed the field yet, DocBits marks the field with a "low confidence" message so that a user checks it.

## Match Score threshold

The **Match Score** value is the minimum match score (0 to 100) a value needs. If the score of an extracted value is lower and nobody has confirmed the field yet, DocBits marks the field with a "low match score" message.

## Default values and per-field values

* The **OCR** and **MATCH SCORE** sliders at the top of the page are the default for the whole document type. Both start at 50 for fields without their own value.
* A value in a field row applies to that field only. Leave it empty to use the sliders.
* A higher threshold produces more warnings and more manual checks; a lower threshold produces fewer. Start with the defaults and change a threshold only for fields that regularly cause wrong values or unnecessary warnings.
* **Restore defaults** resets the recognition settings. Use it only if you want to discard your own thresholds.

A field is checked in this order: **Required** (value missing), then **Force Validation**, then the OCR and Match Score thresholds. Hidden and read-only fields skip the Force Validation and threshold checks.

For the other columns see [Fields](README.md) and [Configuring Field Properties](configuring-field-properties-1.md).
