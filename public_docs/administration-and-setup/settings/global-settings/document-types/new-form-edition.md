# Add a new edition of a form

Use this procedure when a form that DocBits already processes is issued in a new edition, for example a new year's version with changed fields or positions. The new edition is set up as a copy of the previous sub type. No code is needed for this: the work is configuration in each organization.

A new edition is a new sub type of the same document type. The previous sub type stays in place while documents of the old edition still arrive.

## Steps

Do steps 2 to 9 in the test organization. Change the production organization only in step 10, after the test has passed.

1. **Compare the new form with the previous edition.** Check the fields, their positions and the number of pages. Note every difference, because each one has to be configured. Keep a sample of each edition for the tests in step 9.
2. **Copy the previous sub type.** In **Document Sub Types**, open **Actions** on the previous sub type and select **Copy**. Use a name that contains the year of the new edition. The name cannot be changed later. Then open **Edit** and set the title. See [Using Actions](using-actions.md).
3. **Check fields and layout.** The copy contains the layouts and the fields in the field groups that belong to the sub type itself. Fields that were added to a group of the document type are not copied: add them again. Some field settings are not copied either, for example the list of values and the field label. Compare every field of the new sub type with the previous one. Do not rely on the field settings list alone; check a processed test document of the new sub type. Then add, remove or move fields where the new edition differs. Note every added, renamed or removed field for step 8. See [Configure subtypes](configure-subtypes.md).
4. **Attach scripts again.** Scripts that are limited to the previous sub type are not copied. Attach the scripts that the new edition needs under **Scripts**, and activate them. See [Configure subtypes](configure-subtypes.md#scripts).
5. **Set how documents get the new sub type.** Copying a sub type does not change the assignment: rules that name the previous sub type keep assigning it, also to documents of the new edition.
   * Under **Classification Rules**, check every rule whose **Sub Document Type** is the previous sub type. Add a rule for the new sub type with a pattern that only matches the new edition, for example its barcode. The rule dialog does not accept a pattern that another rule already uses. If you change the existing rule instead, documents of the previous edition that match it also get the new sub type. See [Classification Rules](../../document-processing/classification-and-extraction/README.md#classification-rules).
   * If your organization uses **AI Models**, check the **Sub Document Type** of the labels. The edit dialog of a label does not offer the sub type, so ask your DocBits consultant to change it. See [AI Models](../../document-processing/classification-and-extraction/README.md#ai-models).
6. **Review everything else that names the previous sub type.** These settings are not extended to the copy. Add the new sub type where the new edition needs the same behavior, and keep the previous one while old documents still arrive.
   * Conditions on **Sub Document Type** in validation rules, transformation rules and layout selection rules. See [Rule Conditions](rule-conditions-applies-when.md).
   * Layout selection rules that select a layout of the previous sub type. The copy has its own layouts. See [Layout Selection Rules](layout-manager/layout-selection-rules.md).
   * Workflows with a condition on the sub type. See [Workflow](../../../workflow/README.md).
   * Scripts for the whole document type that check the sub type in their code.
7. **Import samples and train.** Import sample PDFs of the new edition under [Model Training](model-training/import-data-model-training.md) and start the training. Training affects the whole organization and applies only to new documents. Use [Test classification](model-training/testing-the-model.md) to check the result before you rely on it. Model training stores the document type and origin of a sample, not the sub type, so it does not replace step 5.
8. **Update the export.** Export configurations are selected by document type, so the new edition uses the same configuration as the previous one.
   * Add every field that was added in step 3 and is needed in the target system to the mapping file or export file (for example the XML output) of the export configuration. Check the entries of renamed and removed fields. The previous edition uses the same mapping, so keep the entries that it still needs. See [Export](../../document-processing/export/README.md).
   * The setting for exporting unmatched purchase order lines is stored per sub type and is not copied. The purchase order settings page has no selection for the sub type. If the previous sub type has its own value, ask your DocBits consultant to set it for the new one.
9. **Test with real samples in the test organization.** Process several real documents of the new edition and at least one document of the previous edition. Confirm the sub type, the field values, the layout, the workflow and the export result. If a document gets the wrong sub type, go back to step 5.
10. **Repeat the configuration in production.** Apply steps 2 to 8 in the production organization, then check the first processed documents. The internal key of a sub type contains the organization, so select or enter the sub type again in rules instead of taking over the value from the test organization. Keep the previous sub type while old documents still arrive, and delete it only when no documents of that edition remain.

A software deployment is only needed when a script, an export or an integration needs new code. The steps above do not require one.

## Responsibilities

| Step | Depends on | Role | Evidence |
| --- | --- | --- | --- |
| 1. Compare the new form with the previous edition | The new form and the previous sub type | Consultant | Comparison notes and the sample files |
| 2. Copy the previous sub type | Step 1 | Administrator | The new sub type in the list, with its name and title |
| 3. Check fields and layout | Steps 1 and 2 | Administrator | Comparison of the field settings with the previous sub type, layout preview, list of changed fields |
| 4. Attach scripts again | Steps 2 and 3 | Administrator | Active scripts listed under **Scripts** |
| 5. Set how documents get the new sub type | Step 2 | Administrator | Classification rule with the new sub type |
| 6. Review everything else that names the previous sub type | Steps 2 and 3 | Administrator | List of the checked rules and workflows |
| 7. Import samples and train | Step 1 and the samples | Administrator | Training list and a **Test classification** result |
| 8. Update the export | Step 3 (list of changed fields) | ERP owner | Mapping file with the added fields |
| 9. Test with real samples | Steps 3 to 8 | Consultant | Processed test documents of both editions |
| 10. Repeat in production | Step 9 passed | Administrator | Production sub type and its first processed documents |

## Related pages

* [Document Sub Types](document-sub-types.md)
* [Configure subtypes](configure-subtypes.md)
* [Using Actions](using-actions.md)
* [Model Training](model-training/README.md)
* [Classification and Extraction](../../document-processing/classification-and-extraction/README.md)
* [Rule Conditions](rule-conditions-applies-when.md)
* [Export](../../document-processing/export/README.md)
