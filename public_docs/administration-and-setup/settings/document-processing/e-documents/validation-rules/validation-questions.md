# The twelve validation setup questions

Open **Validation Setup** under [E-Invoice Validation](README.md). Select **Edit answers**, then **Custom**. The wizard starts with **B2B Domestic**. The questions below paraphrase the choices in the wizard.

## Which files do you accept?

| Question | How your choice affects validation |
| --- | --- |
| 1. Which XRechnung versions do you accept? | Select the versions your suppliers use. If a version is missing from your selection, DocBits reports `VAL-VERSION-NOT-ALLOWED` and stops before checking the schema. |
| 2. Which ZUGFeRD and Factur-X profiles do you accept? | Check whether your process needs invoice lines. **MINIMUM** and **BASIC WL** omit them. An excluded profile triggers `VAL-PROFILE-NOT-ALLOWED`. |
| 3. Do you also allow PDF/A-1 and PDF/A-2? | DocBits expects PDF/A-3 by default. Allowing older variants turns `PDFA-NOT-A3` into a warning so DocBits can check the embedded XML. Check whether your organisation has manually raised the severity of this rule. |

See the [version and profile list](validation-setup.md) for how DocBits matches the version in the file.

## Which bank details do you need?

| Question | How your choice affects validation |
| --- | --- |
| 4. Do you accept invoices without an IBAN? | **Yes** reduces certain findings about missing payment details, such as `BR-50`, to warnings. An IBAN supplied on the invoice can still fail the checksum test. |
| 5. Do you accept only German IBANs? | With this restriction, any other country prefix triggers `VAL-IBAN-COUNTRY-NOT-ALLOWED`. Check an invoice from a supplier outside Germany before choosing this option. |
| 6. Do you require a BIC for credit transfers? | If required, a missing or invalid BIC causes an error. Otherwise, DocBits allows a blank BIC and warns about an invalid one. |

## How do you handle VAT and rounding?

| Question | How your choice affects validation |
| --- | --- |
| 7. Do you accept reverse charge invoices? | **No** makes VAT category `AE` an error. |
| 8. Do you accept intra-community supplies? | **No** makes VAT category `K` an error. [ERP tax code mapping](../tax-code-mapping.md) takes place later, at export. |
| 9. How much rounding difference do you allow? | **€0.00** keeps the standard totals rules. With **€0.01** or **€0.05**, DocBits applies the tolerance to the VAT total, gross total and amount due wherever it can calculate those amounts. |

Suppose the gross total should be €119.00. With a tolerance of €0.01, €119.01 is within the limit. At €119.02, DocBits reports `VAL-AMOUNT-SUM-MISMATCH`. DocBits can reduce `BR-CO-14`, `BR-CO-15` and `BR-CO-16` to warnings only for totals it could calculate from the XML.

## When do you need a reference and what happens next?

| Question | How your choice affects validation |
| --- | --- |
| 10. When do you need the buyer reference (BT-10)? | **Optional** turns `BR-DE-15` into a warning. The default keeps the reference mandatory for XRechnung. Requiring it every time extends the check to other validated formats. German public bodies often use this field for their Leitweg-ID. |
| 11. What happens when a check fails? | **Reject** turns on blocking. Accepting with a warning lets the invoice continue and keeps errors in the report. **Log only** turns errors into warnings except where a check had to stop. This mode never blocks the invoice or triggers a supplier notification. |
| 12. Should DocBits notify the supplier? | Check this setting even when blocking is off. Under [Actions](../notification-routing.md), choose the agent that handles each finding. |

## Before you save

In **Review**, compare the settings with your current choices. The wizard preserves your manual [rule changes](validation-rule-severities.md). If a finding unexpectedly appears as an error afterwards, look up its code in the rule table.
