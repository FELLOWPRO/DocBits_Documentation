# Import sample documents for model training

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-04-trainingsimport-en-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-04-trainingsimport-en-light-20261029.png" alt=""></picture><figcaption><p>Prepare, import and check sample documents</p></figcaption></figure>

Importing adds sample documents to the training list of a document type. Only imported samples can be used by **Train model**.

## Prepare the documents

* Use PDF files. Other file types are rejected with the message that only PDF files can be uploaded.
* Choose documents that represent the layouts, languages and suppliers you process. Several different examples are better than many copies of the same layout.
* Remove duplicates. A document that is already in the list is rejected as "already uploaded".
* Keep documents for testing separate from the training documents. See [Testing the model](testing-the-model.md).

## Import the documents

1. Open **Settings → Document Processing → Document Types** and select **Model Training** on the card of the document type.
2. Click **Import**. The **Document Uploader** dialog opens.
3. Choose the **Amount & Date Format** that matches the files. For example, `1.234,56` and `1,234.56` use different separators, and `05/06/2026` is read according to the selected format.
4. Drag the PDF files into the dialog or select them with the upload field.

<figure><img src="../../../../../.gitbook/assets/model-training-import-dialog-en.png" alt="Document Uploader dialog opened from Train Model with the Amount &#x26; Date Format selector, the Drag and Drop file(s) here area and the Upload field; no files selected"><figcaption><p>The <strong>Document Uploader</strong> dialog: choose the amount and date format, then select the files.</p></figcaption></figure>

After the upload, the documents appear in the training list. If the upload is rejected, the message names the reason (wrong file type or already uploaded).

## Next step

When enough documents are in the list, click **Train model** on the [Model Training](README.md) page. At least 10 documents are required when a training limit applies.
