# Best practices

* **Use representative samples.** Import several documents per layout and supplier you process, not many copies of the same one. Make sure each sample really belongs to the document type you train.
* **Import only PDF files** and select the matching **Amount & Date Format** in the uploader. See [Import sample documents](import-data-model-training.md).
* **Keep test documents separate.** Never test with documents you used for training. See [Testing the model](testing-the-model.md).
* **Check after every training.** Run **Test classification** with documents of your main document types, not only the one you trained for.
* **Clean up the list.** Delete samples that are wrong or no longer representative (Delete cannot be undone) and train again. See [Manage training data](manage-training-data.md).
* **Train in a test organization first** when you work for a customer environment, and train in production only after the results are good.
