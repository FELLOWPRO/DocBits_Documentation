# Compliance Tekstzoeken (Reverse Charge)

{% hint style="info" %}
**Voorwaarde:** Full-text search moet voor uw organisatie zijn ingeschakeld (voorkeur `OPENSEARCH_ENABLED`); zie [Fulltext & Vector Zoekfuncties](../fulltext-search-functions.md).
{% endhint %}

## Wat doet dit script?

Laat zien hoe u het documentarchief gebruikt om te zien of een leverancier op eerdere facturen een compliancezin zoals "REVERSE CHARGE" heeft gebruikt, en de controleur daarop te wijzen. Omdat de archiefzoekopdracht **alle** documenten van de organisatie doorzoekt, mag ze nooit zelf beslissen wat de huidige factuur bevat.

{% hint style="warning" %}
**Stel de belastingcode niet in vanuit het archief.** `fulltext_search()` doorzoekt alle documenten. Bevat ook maar één factuur in het archief de zin, dan geeft de zoekopdracht voor elke nieuwe factuur een treffer. Om te controleren of het **huidige** document de zin bevat, leest u de eigen tekst met `get_document_content()`, zoals getoond bij [Belastingcode Detectie](tax-code-detection.md).
{% endhint %}

## Trigger

`AFTER_FORMATTING` op documenttype **INVOICE**. De trigger kiest u bij het aanmaken van het script; zie [Voorbeeldscripts](README.md#triggers).

## Volledig Script

Het script zoekt naar eerdere facturen van **dezelfde leverancier** die de zin bevatten en toont alleen een hint.

```python
vendor = get_field_value(document_data, "supplier_name", "")

if vendor:
    earlier = fulltext_search(
        "REVERSE CHARGE",
        search_type="match_phrase",
        doc_type="INVOICE",
        vendor_name=vendor,
        size=5
    )

    current_doc_id = document_json["doc_id"]
    earlier = [d for d in earlier if d["doc_id"] != current_doc_id]

    if earlier:
        set_field_as_invalid(
            document_data, "tax_code",
            f"Eerdere facturen van deze leverancier vermelden reverse charge (bijvoorbeeld {earlier[0]['name']}) - controleer de belastingcode"
        )
```

## Variant: Fuzzy Zoeken (OCR-fouttolerant)

Gebruik `search_type="fuzzy"` om ook teksten met OCR-leesfouten zoals "REVERS CHARG" te vinden (tot 2 tekens verschil). Het vindt meer, maar levert ook meer valse treffers op.

```python
earlier = fulltext_search(
    "REVERSE CHARGE",
    search_type="fuzzy",
    doc_type="INVOICE",
    vendor_name=vendor,
    size=5
)
```

## Stapsgewijze Uitleg

1. **De leveranciersnaam lezen** van het huidige document.
2. **Het archief doorzoeken** op de zin, beperkt tot facturen van die leverancier.
3. **Het huidige document uitsluiten** van de treffers.
4. **Een hint tonen** bij de belastingcode, zodat de controleur de belastingbehandeling nakijkt. Het script wijzigt de belastingcode niet.

## Gebruikte Functies

- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — OCR-tekst doorzoeken in alle documenten
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Een validatiemelding tonen
