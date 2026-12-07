# Totale Kosten Berekenen

## Wat doet dit script?

Telt extra kosten op, hier vracht en verpakking, en schrijft de som naar het veld `total_charges`. Gebruik het wanneer uw documenten de kosten in aparte velden dragen en de export één totaal nodig heeft.

## Voordat u het gebruikt

De veldnamen `additional_amount_2` (vracht) en `additional_amount` (verpakking) en het doelveld `total_charges` zijn voorbeelden. Vervang ze door de velden van uw documenttype.

## Trigger

`AFTER_FORMATTING` op documenttype **INVOICE**. De trigger kiest u bij het aanmaken van het script; zie [Voorbeeldscripts](README.md#triggers).

## Volledig Script

```python
freight = get_field_value(document_data, "additional_amount_2", "")
packaging = get_field_value(document_data, "additional_amount", "")

total = 0.0
for value in (freight, packaging):
    if value:
        try:
            total += float(value)
        except ValueError:
            pass  # waarden negeren die geen gewoon getal zijn

# set_field_value maakt het veld aan als het niet bestaat
set_field_value(document_data, "total_charges", "{0:.2f}".format(total))
```

## Stapsgewijze Uitleg

1. **De bedragen voor vracht en verpakking lezen** met `get_field_value()`.
2. **De waarden optellen die getallen zijn**. Lege velden tellen als 0 en een waarde die geen gewoon getal is, wordt overgeslagen in plaats van het script te stoppen.
3. **De som schrijven** met twee decimalen naar `total_charges`. Het veld wordt automatisch aangemaakt als het niet bestaat.

## Gebruikte Functies

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Veldwaarde lezen
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Veldwaarde schrijven, maakt het veld aan indien nodig
