# Add a new edition of a form

Use this procedure when a form that DocBits already processes is issued in a new edition, for example a new year's version with changed fields or positions. The new edition is set up as a copy of the previous sub type. No code is needed for this: the work is configuration in each organization.

A new edition is a new sub type of the same document type. The previous sub type stays in place while documents of the old edition still arrive.

## Steps

1. **Compare the new form with the previous edition.** Check the fields, their positions and the number of pages. Note every difference, because each one has to be configured. Keep a sample of each edition for the tests in step 7.
2. **Copy the previous sub type.** In **Document Sub Types**, open **Actions** on the previous sub type and select **Copy**. Use a name that contains the year of the new edition. The name cannot be changed later. Then open **Edit** and set the title. See [Using Actions](using-actions.md).
3. **Check fields and layout.** The copy contains the fields, field settings and layouts of the previous sub type. Add, remove or move fields where the new edition differs. See [Configure subtypes](configure-subtypes.md).
4. **Attach scripts again.** Scripts are not copied. Attach the scripts that the new edition needs under **Scripts**, and activate them. See [Configure subtypes](configure-subtypes.md#scripts).
5. **Import samples and train.** Import sample PDFs of the new edition under [Model Training](model-training/import-data-model-training.md) and start the training. Training affects the whole organization and applies only to new documents. Use [Test classification](model-training/testing-the-model.md) to check the result before you rely on it. Model training stores the document type and origin of a sample, not the sub type. Check which sub type a new document receives after training, and correct the assignment rule if needed.
6. **Check the export configuration and mapping.** Export configurations are selected by document type. Check that the export mapping of the document type still fits the new edition. Some settings are read per sub type, for example the export of unmatched purchase order lines, so check them on the copy as well. See [Export](../../document-processing/export/README.md).
7. **Test with real samples in the test organization.** Process several real documents of the new edition and at least one document of the previous edition. Confirm the sub type, the field values, the layout and the export result.
8. **Repeat the configuration in production.** Apply the same steps in the production organization. Keep the previous sub type while old documents still arrive, and delete it only when no documents of that edition remain.

A software deployment is only needed when a script, an export or an integration needs new code. The steps above do not require one.

## Responsibilities

| Step | Depends on | Role | Evidence |
| --- | --- | --- | --- |
| 1. Compare the new form with the previous edition | The new form and the previous sub type | Consultant | Comparison notes and the sample files |
| 2. Copy the previous sub type | Step 1 | Administrator | The new sub type in the list, with its name and title |
| 3. Check fields and layout | Step 2 | Administrator | Field settings and layout preview of the new sub type |
| 4. Attach scripts again | Step 2 | Administrator | Active scripts listed under **Scripts** |
| 5. Import samples and train | Step 1 and the samples | Administrator | Training list and a **Test classification** result |
| 6. Check export configuration and mapping | Steps 2 and 3 | ERP owner | Export configuration and mapping of the document type |
| 7. Test with real samples | Steps 3 to 6 | Consultant | Processed test documents of both editions |
| 8. Repeat in production | Step 7 passed | Administrator | Production sub type and its first processed documents |

## Related pages

* [Document Sub Types](document-sub-types.md)
* [Configure subtypes](configure-subtypes.md)
* [Using Actions](using-actions.md)
* [Model Training](model-training/README.md)
