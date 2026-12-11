# Finding codes in the validation report

Search the [validation report](validation-report.md) for the code. If a line number appears, select **Show in XML** to jump to it. Resolve file reading errors first. They can prevent later checks from running.

## File and embedded XML

| Code | What to do |
| --- | --- |
| `PDF-UNREADABLE` | Try opening the original PDF. Ask for a fresh copy if the file is damaged. |
| `PDFA-NOT-A3` | Check the PDF/A version and your [policy for older PDF variants](validation-questions.md). Ask the sender for a fresh PDF/A-3 export if needed. |
| `FX-AF-MISSING` | DocBits cannot find the associated invoice XML. Ask the supplier to regenerate the PDF with the XML embedded. |
| `XML-PARSE` | Check the line and column in the message. If an XML tag is broken, ask the sender to correct the file. |
| `XSD-VALIDATION-ERROR` | DocBits could read the XML but its structure failed the schema check. Give the sender the element name and XML path from the report. |

## Version, profile and coverage

| Code | What to do |
| --- | --- |
| `VAL-VERSION-NOT-ALLOWED` | Compare the declared XRechnung version with the [accepted versions](validation-setup.md). Agree on a different version with the supplier if needed. |
| `VAL-PROFILE-NOT-ALLOWED` | Check the ZUGFeRD or Factur-X profile in the XML. Ask your administrator whether the document type should accept it. |
| `VAL-VERSION-NO-BUNDLE` | No rule set is available for this version. DocBits could check neither the schema nor the business rules. This can happen with XRechnung 4.0 Preview. |
| `VAL-FORMAT-UNSUPPORTED` | No rule set matches the format identifier. This finding alone does not stop processing. Ask your administrator to check the format. |
| `VAL-RULES-NOT-CHECKED` | DocBits could not apply any business rules. Give your administrator the format, profile and time of the check. |

## Supplier, buyer and totals

| Code | What to do |
| --- | --- |
| `BR-CO-26` | Ask the supplier to include at least one seller identifier in the XML (BT-29, BT-30 or BT-31). |
| `BR-DE-15` | The XRechnung lacks the buyer reference (BT-10). Give the supplier the agreed reference. |
| `VAL-BUYER-REFERENCE-MISSING` | Your organisation requires a buyer reference for this format. Check the setting in the wizard. |
| `VAL-AMOUNT-SUM-MISMATCH` | Compare the reported amount with the calculated total and the [rounding tolerance](validation-questions.md). |

## Bank details and VAT category

| Code | What to do |
| --- | --- |
| `VAL-IBAN-CHECKSUM` | The checksum failed. Ask the supplier to verify the IBAN and correct the invoice. |
| `VAL-IBAN-COUNTRY-NOT-ALLOWED` | Compare the IBAN country prefix with your organisation’s country restriction. |
| `VAL-BIC-MISSING` | Your organisation requires a BIC for credit transfers. Check the payment method and bank details. |
| `VAL-BIC-INVALID` | The BIC format is invalid. Ask the supplier to verify it. |
| `VAL-VAT-REVERSE-CHARGE-NOT-ACCEPTED` | VAT category `AE` indicates reverse charge. Check internally whether you accept this type of invoice. |
| `VAL-VAT-INTRA-COMMUNITY-NOT-ACCEPTED` | VAT category `K` indicates an intra-community supply. Review the acceptance setting in the wizard. |

## After you identify the cause

If the supplier corrected the invoice, process the new file as a separate document. If you changed a setting, restart processing on the original invoice. Compare the time and rule set in the new report. [Next steps and rejection](validation-next-step-and-reject.md)
