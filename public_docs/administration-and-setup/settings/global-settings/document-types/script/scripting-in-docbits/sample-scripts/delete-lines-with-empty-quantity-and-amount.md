# Lege Regels Verwijderen en het Nettobedrag Controleren

## Wat doet dit script?

Twee stappen in één script voor facturen met een tabel met regelposten:

1. **Lege regels verwijderen.** Regels waarvan zowel de hoeveelheid als het regelbedrag leeg of nul is, worden als verwijderd gemarkeerd. Zulke regels zijn vaak paginavoeten of lege rijen die per ongeluk als tabelregel zijn gelezen en zouden anders worden geëxporteerd.
2. **De totalen controleren.** De regelbedragen worden opgeteld en vergeleken met het nettobedrag van het document. Verschillen ze meer dan 0,05, dan wordt het nettobedrag als ongeldig gemarkeerd, zodat een persoon het controleert.

## Voordat u het gebruikt

* De tabel `INVOICE_TABLE`, de kolommen `TOTAL_AMOUNT` en `QUANTITY` en het veld `net_amount` zijn voorbeelden; gebruik de namen van uw documenttype.
* Het script markeert regels met `is_deleted`; het gebruikt `remove_rows_from_table()` niet. Test het op voorbeelddocumenten en controleer de regelposten op het validatiescherm voordat u erop vertrouwt. Om rijen op positie te verwijderen, zie [Tabelfuncties](../table-functions.md#remove\_rows\_from\_table).
* De tolerantie van 0,05 is een voorbeeld. [Tabelsom Validatie](table-sum-validation.md) gebruikt 0,01; kies één waarde voor al uw scripts.

## Trigger

`AFTER_FORMATTING` op documenttype **INVOICE**. De trigger kiest u bij het aanmaken van het script; zie [Voorbeeldscripts](README.md#triggers).

## Volledig Script

```python
table = tables_dict.get("INVOICE_TABLE")

if table:
    # Stap 1: regels met lege hoeveelheid en bedrag als verwijderd markeren
    for row in table["rows"]:
        amount = get_column_value(row, "TOTAL_AMOUNT", "0")
        quantity = get_column_value(row, "QUANTITY", "0")
        try:
            if float(amount or 0) == 0 and float(quantity or 0) == 0:
                row["is_deleted"] = True
        except ValueError:
            pass  # regels met niet-numerieke waarden ongemoeid laten

    # Stap 2: de som van de resterende regels vergelijken met het nettobedrag
    lines_total = 0.0
    for row in table["rows"]:
        if row.get("is_deleted"):
            continue
        try:
            lines_total += float(get_column_value(row, "TOTAL_AMOUNT", "0") or 0)
        except ValueError:
            pass

    try:
        net_amount = float(get_field_value(document_data, "net_amount", "0") or 0)
        if abs(net_amount - lines_total) > 0.05:
            set_field_as_invalid(document_data, "net_amount",
                                 "Invoice total mismatches lines total", "AMOUNTS_MISMATCH")
    except ValueError:
        pass
```

## Stapsgewijze Uitleg

1. **De tabel lezen** `INVOICE_TABLE`. Er gebeurt niets als het document zo'n tabel niet heeft.
2. **Lege regels markeren**: een regel wordt als verwijderd gemarkeerd wanneer hoeveelheid en regelbedrag beide nul of leeg zijn.
3. **De resterende regels optellen** (verwijderde regels worden overgeslagen).
4. **Vergelijken** van de som met het nettobedrag. Is het verschil groter dan 0,05, dan wordt het nettobedrag ongeldig gemarkeerd met de code `AMOUNTS_MISMATCH` en de melding "Invoice total mismatches lines total".

Dit helpt de gegevens consistent te houden voor een ERP-systeem dat exacte bedragen verwacht.

## Gebruikte Functies

- [get\_column\_value()](../table-functions.md#get\_column\_value) — Kolomwaarden uit rijen lezen
- [get\_field\_value()](../field-functions.md#get\_field\_value) — Het nettobedrag lezen
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Een validatiemelding tonen
