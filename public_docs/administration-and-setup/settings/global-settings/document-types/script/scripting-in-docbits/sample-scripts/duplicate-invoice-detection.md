# Dubbele Factuur Detectie

{% hint style="info" %}
**Voorwaarde:** Full-text search moet voor uw organisatie zijn ingeschakeld (voorkeur `OPENSEARCH_ENABLED`); zie [Fulltext & Vector Zoekfuncties](../fulltext-search-functions.md).
{% endhint %}

## Wat doet dit script?

Doorzoekt het documentarchief op bestaande facturen met hetzelfde factuurnummer van dezelfde leverancier. Als een mogelijk duplicaat wordt gevonden, wordt het factuurnummerveld als ongeldig gemarkeerd met een waarschuwing die de documentnaam en status van het duplicaat toont.

{% hint style="warning" %}
**Mogelijke valse treffers:** De zoekopdracht kijkt in de volledige tekst van alle documenten. Een factuurnummer kan ook in een ander document van dezelfde leverancier voorkomen, bijvoorbeeld als verwijzing in een creditnota, en dan als duplicaat tellen. Het script toont daarom alleen een waarschuwing die een persoon moet controleren en negeert het huidige document. Alleen documenten met de statussen `ready_for_validation` en `exported` worden vergeleken; afgewezen of verwijderde documenten tellen niet mee. Pas de lijst in `status=` aan uw verwerkingsflow aan.
{% endhint %}

## Trigger

`AFTER_FORMATTING` op documenttype **INVOICE**. De trigger kiest u bij het aanmaken van het script; zie [Voorbeeldscripts](README.md#triggers).

## Volledig Script

```python
inv_id = get_field_value(document_data, "invoice_id", "")
vendor = get_field_value(document_data, "supplier_name", "")

if inv_id and vendor:
    # Zoek naar documenten met hetzelfde factuurnummer van dezelfde leverancier
    existing = fulltext_search(
        inv_id,
        vendor_name=vendor,
        status="ready_for_validation,exported",
        size=5
    )

    # Huidig document uitsluiten van resultaten
    current_doc_id = document_json["doc_id"]
    duplicates = [
        d for d in existing
        if d["doc_id"] != current_doc_id
        and d.get("doc_type") == "INVOICE"   # creditnota's en andere documenten die het nummer noemen negeren
    ]

    if duplicates:
        dup = duplicates[0]
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Possible duplicate: {dup['name']} ({dup.get('status', 'unknown')})"
        )
```

## Stapsgewijze Uitleg

1. **Factuurnummer en leverancier lezen** uit het huidige document
2. **Archief doorzoeken** met `fulltext_search()` gefilterd op leveranciersnaam en relevante statussen
3. **Huidig document uitsluiten** van resultaten om zelfovereenkomsten te voorkomen
4. **Als ongeldig markeren** als een duplicaat wordt gevonden, met weergave van bestandsnaam en status van het bestaande document

## Gebruikte Functies

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Veldwaarde lezen
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — OCR-tekst doorzoeken in alle documenten
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Validatiefout weergeven
