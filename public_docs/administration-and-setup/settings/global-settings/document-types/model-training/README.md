# Model Training

The page itself is titled **Train Model**. Only administrators can open it.

<figure><img src="../../../../../.gitbook/assets/model-training-page-en-20261010.png" alt="Train Model page of the Invoice document type with sample metrics, Import, Train model, Test classification, and the training document list"><figcaption><p>The Train Model page shows the sample metrics, the Import, Train model and Test classification actions, and the list of training documents.</p></figcaption></figure>

## Overview

Model training teaches DocBits how to recognise your documents. Administrators import sample PDF documents, start the training and then check with new documents whether DocBits assigns the correct document type and origin. See [Purpose and Use](purpose-and-use-model-training.md) for when training is worthwhile.

The page is a single page: it has no tabs, no training history and no status panel.

Open the page under **Settings → Document Processing → Document Types** and select **Model Training** on the card of the document type.

## Key features and options

1. **Metrics overview** (above the list):
   * **Sample**: number of imported sample documents in the list below.
   * **Exported**: number of documents your organization has processed that DocBits collected automatically as training examples (for example exported or manually corrected documents of this type). Shown only when the value is above zero.
   * **Company Σ**: all training examples of this document type in your organization: imported samples plus the automatically collected ones. Shown only when the value is above zero.
   * **Overall Σ**: the same count for this document type across all organizations on the platform. It is a platform-wide counter, not a count of your own documents. Shown only when the value is above zero.
2. **Training and testing options**:
   * **Import**: adds sample documents to the training list. Only PDF files are accepted. See [Import sample documents for model training](import-data-model-training.md).
   * **Train model**: starts the training of the classification model of your whole organization, not only of this document type. It uses your imported samples and the training examples DocBits has collected automatically. Training runs in the background and can take several minutes. DocBits shows a message when it has started and checks the progress about every 10 seconds; after 30 minutes the page reports that training is still running, but it continues on the server. An error message appears if the training fails.
   * **Test classification**: checks which document type and origin DocBits assigns to one PDF document you upload. See [Testing the model](testing-the-model.md).
3. **Training document list**:
   * **Name**: file name of each imported training document.
   * **Actions** (the three-dot menu in each row): **Delete** removes that document from the list immediately, without a confirmation, and it cannot be undone. See [Manage training data](manage-training-data.md).

<figure><img src="../../../../../.gitbook/assets/model-training-train-started-20261207.png" alt="Train Model page with the information message Model training started. This may take several minutes. and the Train model button in its loading state"><figcaption><p>After you click <strong>Train model</strong>, DocBits shows a message and the button stays busy while the training runs.</p></figcaption></figure>

## Requirements and limits

* Only administrators can open the page.
* **Train model** and **Test classification** are always available; there is no minimum number of imported documents. Results are only meaningful with enough varied samples.
* A document that is already in the list cannot be imported again.
* Training affects the whole organization and applies to **new** documents only. Documents that were already classified are not classified again.
* There is no rollback: a new training replaces the previous model, and there are no model versions to return to. If results get worse, correct the training list and train again.
* DocBits also retrains automatically every hour, including from exported and manually corrected documents, so the model changes even if you do not click **Train model**. Clicking the button only makes the change take effect sooner.
* Importing and training change how DocBits recognises new documents. Check the effect with **Test classification** and a few real documents after every training.

## Common problems

| Problem | What to do |
| --- | --- |
| Import is rejected as "invalid file type" | Only PDF files can be imported. Convert other formats first. |
| Import is rejected as "already uploaded" | The document is already in the training list. Choose other documents. |
| The message says training is still running | Training continues in the background. Wait a few minutes, then run **Test classification**. |
| Test classification shows **Failed** | The document type found does not match this document type. The result only shows the **Failed** badge, without the type found or scores. Import more and more varied samples of this type, train again and retest. See [Best practices](best-practices.md). |
