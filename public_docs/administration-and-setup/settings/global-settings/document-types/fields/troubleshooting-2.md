# Troubleshooting

Typical problems with fields and how to find the setting behind them. All settings are on the **Field Settings** page: **Settings → Document Processing → Document Types**, then **Fields** on the card of the document type.

| Symptom | What to check |
| --- | --- |
| A field stays empty after extraction | In the field row, check **Use AI**. **No** means the AI extraction does not fill the field; **Default** keeps the built-in behaviour of the field. |
| A document cannot be validated and a field is marked as required | The field is **Required** and has no value. Fill the field, or switch **Required** off for the document type if the value is not always present. |
| A field shows "requires validation" | **Force Validation** is on for the field. A user has to confirm the value on the validation screen. Switch it off only if the value does not need a manual check. |
| A field shows a low-confidence or low-match-score message | The recognition confidence is below the **OCR** threshold, or the match is below the **Match Score** threshold of the field (or of the default sliders at the top). Check the value; lower the threshold only if the warnings are not useful. |
| A field cannot be edited | **Read Only** is on for the field. |
| A field is not shown | **Hidden** is on for the field. Switching Hidden on also switches Required and Force Validation off. |
| A change has no effect | **Save Settings** was not clicked, or you changed another document type. Settings are saved per document type. |
| Many fields changed at once | The checkbox in a column header switches that column on or off for every field of the document type. Review the rows before saving, or note that **Restore defaults** resets all field settings of the document type immediately, without a confirmation. The OCR and Match Score sliders overwrite the value of every row. |

For the meaning of each column see [Fields](README.md) and [Setting Validation and Match Score](setting-validation-and-match-score.md).
