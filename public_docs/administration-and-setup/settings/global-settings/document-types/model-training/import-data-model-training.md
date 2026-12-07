# Import sample documents for model training

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-04-trainingsimport-en-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-04-trainingsimport-en-light-20261029.png" alt="Diagram of the import steps: prepare PDF documents, choose the format, import them into the training list"></picture><figcaption><p>Prepare, import and check sample documents</p></figcaption></figure>

Importing adds sample documents to the training list of a document type. Imported samples are used by **Train model** together with the training examples DocBits collects automatically from your processed documents.

## Prepare the documents

* Use PDF files. Other file types are rejected with the message that only PDF files can be uploaded.
* Choose documents that represent the layouts, languages and suppliers you process. Several different examples are better than many copies of the same layout.
* Remove duplicates. A document that is already in the list is rejected as "already uploaded".
* Keep documents for testing separate from the training documents. See [Testing the model](testing-the-model.md).

## Import the documents

1. Open **Settings → Document Processing → Document Types** and select **Model Training** on the card of the document type.
2. Click **Import**. The **Document Uploader** dialog opens.
3. Choose the **Amount & Date Format** that matches the files. It is stored as the origin of the sample, which is what DocBits learns for the origin of your documents. For example, `1.234,56` and `1,234.56` use different separators, and `05/06/2026` is read according to the selected format.
4. Drag the PDF files into the dialog or select them with the upload field.

<figure><img src="../../../../../.gitbook/assets/model-training-import-dialog-format-20261207.png" alt="Document Uploader dialog opened from Train Model with United States selected in the Amount &#x26; Date Format field, the Drag and Drop file(s) here area and the Upload field; no files selected"><figcaption><p>The <strong>Document Uploader</strong> dialog with a format chosen: select the amount and date format first, then the files.</p></figcaption></figure>

After the upload, the documents appear in the training list. If the upload is rejected, the message names the reason (wrong file type or already uploaded).

## Next step

When the list contains enough varied documents, click **Train model** on the [Model Training](README.md) page. There is no fixed minimum number of documents. The training applies to your whole organization, not only to this document type.
