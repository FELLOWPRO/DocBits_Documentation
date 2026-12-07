# Testing the model

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-en-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-en-light-20261029.png" alt=""></picture><figcaption><p>Evaluate with independent test documents</p></figcaption></figure>

**Test classification** checks which document type and origin DocBits assigns to a document. Use it after every training to see whether the model recognises your documents correctly.

Test with documents that were **not** used for training, otherwise the result says little about new documents.

## Run a test

1. Open **Settings → Document Processing → Document Types** and select **Model Training** on the card of the document type you want to test.
2. Click **Test classification**. The button is disabled while the training list holds fewer than 10 documents (when a training limit applies).
3. Drag a PDF into the dialog or select it with the upload field.
4. Wait for the result.

<figure><img src="../../../../../.gitbook/assets/site-extra-model-training-overview-en.png" alt="Model Training page with the Import, Train model and Test classification buttons above the training document list"><figcaption><p>The Test classification button is next to Train model.</p></figcaption></figure>

## Read the result

| Result | Meaning |
| --- | --- |
| **Status** | **Success** if the document type found equals the document type you are testing, otherwise **Failed**. |
| **Doc Type** and **Doc Type Score** | The document type DocBits found and how confident it is, in percent. |
| **Doc Locale** and **Doc Locale Score** | The origin (country or language) DocBits found and how confident it is, in percent. |

A single successful test does not guarantee the same result for every future document. Test several documents, including different suppliers and layouts, and note which ones fail.

## If tests fail

Import more and more varied samples of the failed document type, train again and repeat the test with the same documents. See [Best practices](best-practices.md).
