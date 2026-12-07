# Purpose and Use: Model Training

Model training improves how DocBits recognises your documents. You provide sample PDF documents of a document type, start the training, and DocBits uses them to decide, for new documents, which document type and origin they belong to.

## When to train

* New suppliers or layouts are classified as the wrong document type.
* You added a document type and want DocBits to recognise it automatically.
* Many documents of one document type need manual correction of the type.

Training is not needed for every change. Missing or wrong field values are handled by [field settings](../fields/README.md), [scripts](../script/README.md) or table and extraction configuration, not by model training.

## What it changes and what to watch for

* After training, new documents are classified with the updated model. Check a few documents of your main document types afterwards, because a changed model can also change how other documents are recognised.
* In a customer environment, make and test changes in a test organization before you train in production.

Next steps: [Import sample documents](import-data-model-training.md), [Manage training data](manage-training-data.md), [Testing the model](testing-the-model.md).
