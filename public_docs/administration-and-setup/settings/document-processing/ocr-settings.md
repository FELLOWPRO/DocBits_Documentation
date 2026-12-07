# OCR Settings

## Overview

OCR (Optical Character Recognition) turns scanned pages into text. These settings control how strictly DocBits checks scan quality, whether it reads text that is already embedded in a PDF, which OCR version it uses, and how header fields and tables are extracted. They apply to the whole organization and are used by administrators when documents are read poorly or extraction results change after an OCR update. Changes affect documents processed afterwards.

{% embed url="https://youtu.be/5XqEP-5fq6M" %}
DocBits OCR & E-Text Explained: Settings, Quality & Header Extraction
{% endembed %}


## How to Access OCR Settings

To access the OCR settings:

*   Navigate to: **Settings** → **Document Processing** → **OCR Settings**

    <figure><img src="../../../.gitbook/assets/settings-ocr-nav-20261207.png" alt="Settings Document Processing list with an arrow pointing to OCR Settings"><figcaption><p>OCR Settings in the Document Processing group of the Settings sidebar.</p></figcaption></figure>

## OCR Quality

In this section, you can set the minimum document quality required for OCR processing by adjusting the quality slider. Move the slider left or right to decrease or increase the quality threshold, respectively.

If a document does not meet the defined quality level, DocBits provides three options for handling it:

* **Run Anyway**\
  The document will be processed regardless of its quality.
* **Run Again After Confirmation**\
  **DocBits** will pause and prompt you to confirm whether to proceed with processing.
* **Throw Error**\
  Document processing will stop entirely (use with care: affected documents are not processed further), and an error message will be displayed, indicating that the document did not meet the required quality threshold.

<figure><img src="../../../.gitbook/assets/ocr-quality-20261207.png" alt="OCR Quality slider set to 75 percent with the low-quality handling dropdown showing Run anyway, Run again after confirmation and Throw error"><figcaption><p>The quality slider and the handling for documents below the threshold.</p></figcaption></figure>

## General OCR Settings

* **Use E-Text if Available**\
  E-text is the text that is already embedded in digitally created ("born-digital") PDFs. When enabled, **DocBits** will use this embedded text instead of performing OCR. This improves both speed and accuracy, as the text is extracted directly without requiring OCR processing.
* **Use DESKEW if Available**\
  This option automatically corrects the alignment of scanned documents. Straightening skewed images helps improve OCR accuracy.
*   **AI OCR Version**\
    Selects which version of DocBits' AI text recognition reads your documents. Besides the numbered versions (**1\_2**, **2\_0**, **2\_1**), you can choose **Nexus** or **Nexus Classic**.

    * **Nexus** is the new OCR version. It reads text the way it is printed. A document number such as `D-64372` is recognized as one single item.
    * **Nexus Classic** reads the same documents, but treats punctuation such as hyphens as separate items, so `D-64372` becomes `D - 64372`.

    **Which one should I choose?** Use **Nexus** for new setups. If you already have extraction rules that were set up with an earlier OCR version, select **Nexus Classic**. Your existing rules then keep working exactly as before and you do not have to rebuild them.

    You can also switch versions if you are not getting the results you expect or while you are investigating OCR quality. Hover over the help icon next to **AI OCR Version** to see a short explanation in the app.

    <figure><img src="../../../.gitbook/assets/ocr-version-nexus.png" alt="General OCR settings with the AI OCR Version dropdown open, listing 1_2, 2_0, 2_1, Nexus and Nexus Classic"><figcaption><p>General OCR settings with the AI OCR Version dropdown open, listing 1_2, 2_0, 2_1, Nexus and Nexus Classic</p></figcaption></figure>

## OCR Settings for Tables

* **Use AI Data for Tables if Available**\
  When enabled, DocBits will use OCR data for tables instead of embedded electronic text (E-Text) — even if the **Use E-Text if Available** setting is turned on. Consider enabling it when table columns or amounts are read incorrectly from the embedded text of a PDF; check results on a few typical documents afterwards.

## OCR Settings for Header Fields

* **Use Rules Extraction**\
  DocBits will apply your predefined extraction rules for identifying header fields.
* **Use AI Extraction**\
  DocBits will use AI to automatically detect and extract header fields.

If both options are enabled, DocBits performs extraction in this order: **Rules Extraction → AI Extraction**.

{% hint style="info" %}
For best results and consistent behavior, enable both options. DocBits then uses rule-based and AI-based methods in combination during header extraction.
{% endhint %}

## Extraction Insights

At the bottom of the OCR settings page, the **Extraction Insights** section contains one switch, **Show extraction insights panel**. It is off by default and applies to the whole organisation.

When you turn it on, the field validation page gets an extra icon (tooltip **Show extraction insights**) that opens the **Extraction insights** panel. The panel explains how each field of the open document was extracted, so users can see why DocBits chose a value:

* **Extraction method** — a label on every field shows how the value was found: **Trained rule**, **AI extracted**, **Calculated** (computed from the supplier lookup) or **From e-invoice** (read directly from the XML of an electronic document).
* **Confidence** — each field shows a confidence level from **Low confidence** and **Worth checking** up to **Likely correct**, **Confident** and **Highly confident**. Use **Sort by → Needs attention** to list the fields that deserve a second look first.
* **Technical details** — **Show technical details** reveals the matched rule, its score and the components behind it (**Label match**, **Context pattern**, **Coordinates**, **Final confidence**), the training history and the competing candidate rules.
* **Filter and sort** — type in **Filter fields…** to narrow the list, and sort by document order, field name, needs attention or most confident.
* **Refresh** — reloads the insights of the current document.
* **Clean up duplicates** — appears when fields have more than one rule. After you confirm, DocBits keeps the winning rule of each field and deletes the duplicates. An administrator can restore deleted rules.

If a document has no extraction data yet, the panel shows **No extraction data available**.

{% hint style="info" %}
The panel only explains an extraction that already happened. Turning it on or off does not change how documents are processed.
{% endhint %}

The limit for the number of pages that are OCRed is not part of this page. It is the **Pages to process** setting in [Classification and Extraction](classification-and-extraction/README.md#document-processing).
