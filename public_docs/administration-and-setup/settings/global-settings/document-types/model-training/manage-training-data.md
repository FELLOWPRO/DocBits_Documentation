# Manage training data

The training list on the [Model Training](README.md) page shows the sample documents that were imported for the document type by file name. Training examples that DocBits collects automatically from processed documents are not listed here; they are only counted in **Exported** and **Company Σ**. You can add documents and remove them again.

## Add documents

Use **Import** to add PDF documents, see [Import sample documents for model training](import-data-model-training.md). A document that is already in the list cannot be added twice.

## Remove documents

1. Open **Settings → Document Processing → Document Types** and select **Model Training** on the card of the document type.
2. In the row of the document, open the three-dot menu under **Actions** and choose **Delete**.

Remove documents that are not representative, belong to a different document type or were imported by mistake. **Delete** takes effect immediately, asks for no confirmation and cannot be undone.

Editing a training document, its labels or its metadata is not possible. To correct a sample, delete it and import the corrected file.

## After changes

Click **Train model** again so that the model uses the changed list, then check the result with [Test classification](testing-the-model.md).
