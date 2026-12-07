# Manage training data

The training list on the [Model Training](README.md) page shows every sample document of the document type by file name. You can add documents and remove them again.

## Add documents

Use **Import** to add PDF documents, see [Import sample documents for model training](import-data-model-training.md). A document that is already in the list cannot be added twice.

## Remove documents

1. Open **Settings → Document Processing → Document Types** and select **Model Training** on the card of the document type.
2. In the row of the document, open the three-dot menu under **Actions** and choose **Delete**.

Remove documents that are not representative, belong to a different document type or were imported by mistake.

Editing a training document, its labels or its metadata is not possible. To correct a sample, delete it and import the corrected file.

## After changes

Click **Train model** again so that the model uses the changed list, then check the result with [Test classification](testing-the-model.md). While fewer than 10 documents remain in the list, **Train model** and **Test classification** are disabled when a training limit applies.
