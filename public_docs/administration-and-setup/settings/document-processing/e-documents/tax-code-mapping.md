# Map e-invoice VAT categories to ERP tax codes

Electronic invoices can carry a VAT category such as **S** rather than the ERP's tax code. **eDoc Tax Code Mapping** defines the intended conversion. It is separate from editing tax amounts or e-invoice validation rules.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-page-20261207.png" alt="The Tax Code Mapping page with the Add Mapping button and an empty table"><figcaption><p>Tax Code Mapping with an empty table. Entries are added with Add Mapping.</p></figcaption></figure>

## Before you start

You need administrator permissions; the page is not available to other users. Changes apply to the current organization only. Have ready the tax country, VAT category and tax rate of the invoices concerned, and the ERP tax code agreed with your ERP administrator.

## Add a mapping

1. Open **Settings → Document Processing → E-Documents → Tax Code Mapping**. The table lists existing entries with the columns **Tax Country**, **E-Invoice VAT Category**, **Tax Rate (%)**, **ERP Tax Code**, **Sub-Organizations** and **Active**. An empty table shows only the header row.
2. Choose **Add Mapping**.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-form-20261207.png" alt="The Add tax code mapping dialog before any entry is saved"><figcaption><p>The form before any entry is saved.</p></figcaption></figure>
3. Enter the **Tax country** as a two-letter ISO code, for example `DE`. The field is required.
4. Select the **E-invoice VAT category** (default **S — Standard rate**). The list is fixed and contains the ten categories below. They have different meanings; do not interchange them to bypass an error.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-category-20261207.png" alt="The list of the ten e-invoice VAT categories open in the Add tax code mapping dialog"><figcaption><p>The fixed list of VAT categories.</p></figcaption></figure>
5. Optionally enter the **Tax rate (%)**. Leave it empty to match any rate of this category.
6. Enter the **ERP tax code**. Leave it empty to explicitly allow the raw category to be exported unchanged; use that only if the destination accepts the category. Such entries appear with an orange **allowed unmapped** badge.
7. Optionally pick one **Sub-Organization** (single selection). Leave it empty to apply the mapping to the whole organization. For several sub-organizations, create one entry each.
8. Choose **Add**. New entries are always active; the **Active** column is display-only (green check).
9. Test a representative e-invoice with a controlled export target, and also test a missing mapping to check the failure path.

| Code | Meaning |
|---|---|
| S | Standard rate |
| AA | Lower rate |
| Z | Zero rated |
| E | Exempt from tax |
| AE | VAT reverse charge |
| K | Intra-community exempt |
| G | Export outside the EU |
| O | Outside scope of tax |
| L | Canary Islands (IGIC) |
| M | Ceuta/Melilla (IPSI) |

The category labels are shown in English in every interface language.

For example, a German invoice with category `S` and rate `19` needs the ERP code configured for that case. Obtain the actual code from your ERP configuration; a demonstration code is not a production default.

## Input rules

* The tax country must be exactly two letters.
* The ERP tax code can have at most 50 characters and must not contain an underscore (`_`).
* Only one active entry may exist for the same combination of country, category, rate and sub-organization. Otherwise DocBits rejects the entry with "An active mapping with this key already exists".

## Which entry is used

When several entries fit an invoice line, the most specific one wins: an entry for the sub-organization beats an organization-wide entry, and an entry with an exact tax rate beats an entry for the category only. If two entries are equally specific, the match is ambiguous and the export stops with an error, so avoid overlapping entries.

## What happens at export

Before an export, DocBits replaces the raw VAT categories (such as `S` or `Z`) in tax code fields and in the tax columns of tables by the mapped ERP tax code. If a category has no entry, the export stops with an error instead of sending an invalid tax code to the ERP. An entry with an empty ERP code lets the raw category through. Changes apply to later exports only; earlier exports are not changed.

## Change or delete a mapping

Entries cannot be edited. To change one, delete it with the red trash icon in the last column (confirm the dialog) and add it again. Deleting is permanent and affects future exports only.

## Resolve an error

For a missing-mapping error, compare the invoice's country, category, rate and sub-organization with your entries. Check the integration response before repeating an export with an uncertain destination result.

See [E-Invoice Validation](validation-rules/README.md) and [Export](../export/README.md).
