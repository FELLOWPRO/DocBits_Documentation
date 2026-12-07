# Ontbrekende Velden Invullen uit Historie

{% hint style="info" %}
**Voorwaarde:** Full-text search moet voor uw organisatie zijn ingeschakeld (voorkeur `OPENSEARCH_ENABLED`); zie [Fulltext & Vector Zoekfuncties](../fulltext-search-functions.md).
{% endhint %}

## Wat doet dit script?

Wanneer een document een PO-nummer heeft maar geen leveranciersnaam, doorzoekt het script het archief op eerdere facturen die hetzelfde PO-nummer noemen en vult de daar gevonden leveranciersnaam in. Dat bespaart typewerk, maar de waarde komt uit een ander document en moet dus worden gecontroleerd.

{% hint style="warning" %}
**Vul alleen niet-kritieke velden in, en nooit bedragen.** De archiefzoekopdracht vindt elk document dat het PO-nummer bevat, niet noodzakelijk van dezelfde leverancier of voor dezelfde levering. Kopieer alleen beschrijvende waarden zoals een leveranciersnaam of een betalingsvoorwaarde en laat een persoon ze bevestigen. Kopieer geen bedragen (bijvoorbeeld `total_amount`) uit een ander document: een verkeerd bedrag zou doorstromen naar de export.
{% endhint %}

## Trigger

`AFTER_FORMATTING` op documenttype **INVOICE**. De trigger kiest u bij het aanmaken van het script; zie [Voorbeeldscripts](README.md#triggers).

## Volledig Script

```python
po = get_field_value(document_data, "purchase_order", "")
supplier = get_field_value(document_data, "supplier_name", "")

if po and not supplier:
    # Archief doorzoeken op documenten met dit PO-nummer
    history = fulltext_search(
        po,
        doc_type="INVOICE",
        size=3
    )

    current_doc_id = document_json["doc_id"]
    for doc in history:
        if doc["doc_id"] != current_doc_id and doc.get("vendor_name"):
            set_field_value(document_data, "supplier_name", doc["vendor_name"])
            set_field_as_invalid(
                document_data, "supplier_name",
                f"Voorgesteld op basis van {doc['name']} - bevestig a.u.b."
            )
            break
```

## Stapsgewijze Uitleg

1. **Het PO-nummer en de leverancier lezen** uit het huidige document.
2. **De voorwaarde controleren**: alleen doorgaan als er een PO-nummer is maar de leverancier ontbreekt.
3. **Het archief doorzoeken** op andere facturen die het PO-nummer bevatten, met uitsluiting van het huidige document.
4. **De leveranciersnaam kopiëren** van de eerste overeenkomst die er een heeft en het veld markeren, zodat de controleur de suggestie bevestigt.

## Gebruikte Functies

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Veldwaarde lezen
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — OCR-tekst doorzoeken in alle documenten
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Veldwaarde schrijven
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Een validatiemelding tonen
