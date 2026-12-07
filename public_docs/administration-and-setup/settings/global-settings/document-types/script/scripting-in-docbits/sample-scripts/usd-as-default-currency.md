---
description: Een script dat USD instelt als standaardvaluta en controleert of de valuta een van de geaccepteerde codes is
---

# USD als Standaardvaluta

## Wat doet dit script?

Vult een leeg valutaveld met `USD`, zet twee veelvoorkomende lange schrijfwijzen van de Amerikaanse dollar om naar de code `USD` en markeert het veld als ongeldig wanneer de uiteindelijke waarde niet een van de geaccepteerde valutacodes is. Het wijzigt alleen het veld `currency` van het document; er worden geen bedragen omgerekend.

## Voordat u het gebruikt

De geaccepteerde codes in de lijst (`USD`, `EUR`, `GBP`, `CAD`, `AUD`, `CHF`) zijn voorbeelden. Vervang ze door de valuta's die u werkelijk verwerkt.

## Trigger

`AFTER_FORMATTING` op documenttype **INVOICE**. De trigger kiest u bij het aanmaken van het script; zie [Voorbeeldscripts](README.md#triggers).

## Volledig Script

```python
currency = get_field_value(document_data, "currency", "")

# 1. Normaliseren
if not currency:
    currency = "USD"                       # standaardwaarde voor een leeg veld
elif currency in ("USD US Dollar", "U.S. Dollars"):
    currency = "USD"

set_field_value(document_data, "currency", currency)

# 2. Controleren tegen de geaccepteerde codes
accepted = ["USD", "EUR", "GBP", "CAD", "AUD", "CHF"]
if currency not in accepted:
    set_field_as_invalid(document_data, "currency", "Currency is not valid")
else:
    set_field_as_valid(document_data, "currency", "")
```

## Stapsgewijze Uitleg

1. **De valuta lezen** van het document.
2. **Normaliseren**: een lege waarde wordt `USD` en de schrijfwijzen "USD US Dollar" en "U.S. Dollars" worden `USD`.
3. **De waarde terugschrijven** en in de variabele `currency` houden, zodat de controle hieronder de uiteindelijke waarde ziet.
4. **De code controleren** tegen de lijst met geaccepteerde valuta's en een validatiemelding tonen als ze niet in de lijst staat.

## Gebruikte Functies

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Veldwaarde lezen
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Veldwaarde schrijven
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Een validatiemelding tonen
- [set\_field\_as\_valid()](../field-functions.md#set\_field\_as\_valid) — De validatiemelding wissen
