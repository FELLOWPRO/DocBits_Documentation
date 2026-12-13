# Auto extract tax code

When this setting is on, DocBits fills the tax code field on the validation screen automatically, so reviewers do not have to pick it for every invoice. The code is derived from the document type (cost invoice or order invoice), whether the invoice shows a tax amount, the tax percentage, and the supplier's country compared with your company's country.

## Prerequisites

* A **tax code field** is set up for the document type. Without it, there is nothing to fill.
* Your tax codes in the ERP match the codes in the table below. The table shows the codes the automatic logic uses; check them against your own setup before you rely on the result.

## Where to enable it

1. Go to **Settings → Document Processing → Classification and Extraction** (sidebar group **Document Processing**).
2. Expand **Extraction** on the **General** tab and turn on **Auto extract tax code**.

<figure><img src="../../../../.gitbook/assets/s150-auto_extract_tax_code_1.png" alt="The Extraction section of the Classification and Extraction settings with the Auto extract tax code switch"><figcaption><p>The <strong>Auto extract tax code</strong> switch in the Extraction settings.</p></figcaption></figure>

## How the tax code is determined

* **Cost invoice** means an invoice without a PO number. **Order invoice** means an invoice with a PO number.
* The supplier's country is taken from the first two characters of the tax ID or from the country of the supplier's address.
* "Company country" is the country of your own company; "EU country" and "non-EU country" are checked against the ERP country table.
* The text value ("LD", "ED", "ID", "IG") is combined with the tax percentage, rounded to the highest absolute amount on the invoice.

| Invoice type | Tax amount on invoice | Supplier country | Tax code | Text value |
| --- | --- | --- | --- | --- |
| Cost invoice | Yes | Company country | NAGDH | LD + % |
| Cost invoice | No | Company country | NAGD0 | LD + % |
| Cost invoice | No | Other EU country | EUDH | ED 0 % |
| Cost invoice | No | Non-EU country | IMGD | ID 0 % |
| Order invoice | Yes | Company country | NAHGH | IG + % |
| Order invoice | No | Company country | NAHG0 | IG + % |
| Order invoice | Yes | Other EU country | EUGH | ED 0 % |
| Order invoice | Yes | Non-EU country | IMHG | IG 0 % |

{% hint style="info" %}
The codes above are the ones the automatic logic uses. Whether they can be changed per organization is not described here; contact support if your ERP uses different tax codes.
{% endhint %}

Reviewers can still change the tax code on the validation screen before approving a document.

**Related guides** · [Classification And Extraction](README.md)
