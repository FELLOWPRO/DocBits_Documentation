# Model Training

<figure><img src="../../../../../.gitbook/assets/model-training-page-en-20261010.png" alt="Train Model page of the Invoice document type with sample metrics, Import, Train model, Test classification, and the training document list"><figcaption><p>The Train Model page shows the sample metrics, the Import, Train model and Test classification actions, and the list of training documents.</p></figcaption></figure>

## Overview

Model training teaches DocBits how to recognise your documents. Administrators import sample PDF documents, start the training and then check with new documents whether DocBits assigns the correct document type and origin. See [Purpose and Use](purpose-and-use-model-training.md) for when training is worthwhile.

Open the page under **Settings → Document Processing → Document Types** and select **Model Training** on the card of the document type.

## Key features and options

1. **Metrics overview** (above the list):
   * **Sample**: number of sample documents used for training.
   * **Exported**: number of documents that have been successfully exported after processing.
   * **Company Σ**: total number of company-specific documents processed.
   * **Overall Σ**: total number of documents processed across all categories.
2. **Training and testing options**:
   * **Import**: adds sample documents to the training list. Only PDF files are accepted. See [Import sample documents for model training](import-data-model-training.md).
   * **Train model**: starts the training with the imported documents. Training runs in the background and can take several minutes; DocBits shows a message when it has started and when it has finished. If the browser shows that training is still running, it continues on the server.
   * **Test classification**: checks which document type and origin DocBits assigns to a document you upload. See [Testing the model](testing-the-model.md).
3. **Training document list**:
   * **Name**: file name of each imported training document.
   * **Actions** (the three-dot menu in each row): **Delete** removes that document from the list. See [Manage training data](manage-training-data.md).

## Requirements and limits

* **Train model** and **Test classification** stay disabled while the list contains fewer than 10 training documents (when the training limit of your subscription applies).
* A document that is already in the list cannot be imported again.
* Importing and training change how DocBits recognises new documents. Check the effect with **Test classification** and a few real documents after every training.

## Common problems

| Problem | What to do |
| --- | --- |
| **Train model** or **Test classification** is disabled | Import more sample documents. At least 10 are required when a training limit applies. |
| Import is rejected as "invalid file type" | Only PDF files can be imported. Convert other formats first. |
| Import is rejected as "already uploaded" | The document is already in the training list. Choose other documents. |
| The message says training is still running | Training continues in the background. Wait a few minutes, then run **Test classification**. |
| Test classification shows **Failed** | The document type found does not match this document type. Import more and more varied samples of this type, train again and retest. See [Best practices](best-practices.md). |
