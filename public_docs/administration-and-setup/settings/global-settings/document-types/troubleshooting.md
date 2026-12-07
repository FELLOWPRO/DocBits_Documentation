# Troubleshooting

Common situations when configuring document types. The settings pages named in the table explain each area in detail.

| Symptom | What to check |
| --- | --- |
| A document type does not process documents. | Open **Settings → Document Processing → Document Types** and check that the **Activate** switch on its card is on. The **Extraction** switch only selects the extraction mode (Flex or Fix); it does not switch the type on or off. See [Activate or deactivate a document type](activation.md). |
| A link such as Validation Rules, Transformation Rules, Scripts or E-Doc is missing on the card. | The links appear only when the matching feature is switched on for the type and the organisation. Custom validation rules are switched on per document type under the settings gear. See [Document Types](README.md). |
| A field is not extracted or extracted wrongly. | Check the field in **Fields** (group, technical name, OCR and Match Score thresholds). If the field is captured wrongly on the sample document, the cause is the field settings or the trained model, not the layout. See [Fields](fields/README.md) and [Model Training](model-training/README.md). |
| A field or column is missing on the validation screen. | Check that the field is placed in the layout (Layout Builder, **Fields** tab, filter **Unused**) and that it is not set to Hidden. See [Layout Manager troubleshooting](layout-manager/troubleshooting.md). |
| A new or changed table column does not appear on existing documents. | Column changes apply to documents that are uploaded or restarted after the change. Restart the document. See [Table Columns](table-columns/README.md). |
| Documents are blocked by validation or the built-in amount checks disappeared. | While custom validation rules are switched on for a type, the built-in amount checks are replaced by your rules. Recreate the checks you rely on, or review the rule logs. See [Custom Validation Rules](custom-validation-rules.md). |
| A value is wrong after extraction. | Transformation rules correct values after extraction and before validation. Check the rule order and the rule logs. See [Transformation Rules](transformation-rules/README.md). |
| A test type appeared in the list. | **Next** in the creation dialog saves the new type immediately. Avoid test names in a production organisation; a custom type can be deleted, default types cannot. See [Adding/Editing Document Types](adding-editing-document-types.md). |
