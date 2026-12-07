# Vergelijkbare Documenten Detectie (Vectorzoekopdracht)

{% hint style="info" %}
**Voorwaarde:** Full-text search moet voor uw organisatie zijn ingeschakeld (voorkeur `OPENSEARCH_ENABLED`); zie [Fulltext & Vector Zoekfuncties](../fulltext-search-functions.md).
{% endhint %}

## Wat doet dit script?

Zoekt documenten waarvan de inhoud vrijwel identiek is aan het huidige document en toont een **hint** bij het factuurnummer. De hint helpt een persoon beslissen of het document een opnieuw verstuurde kopie is van een factuur die al is verwerkt.

{% hint style="warning" %}
**Waarom dit slechts een hint is:** Facturen van dezelfde leverancier gebruiken meestal dezelfde lay-out en vergelijkbare bewoordingen, dus zelfs verschillende facturen kunnen sterk op elkaar lijken. Een hoge gelijkenis alleen is daarom geen bewijs van een duplicaat of van fraude. Gebruik een hoge drempel (bijvoorbeeld 98 % of meer) en laat een persoon beslissen in de controlestap. Voor een exacte duplicaatcontrole gebruikt u [Dubbele Factuur Detectie](duplicate-invoice-detection.md).
{% endhint %}

## Trigger

`AFTER_FORMATTING` op documenttype **INVOICE**. De trigger kiest u bij het aanmaken van het script; zie [Voorbeeldscripts](README.md#triggers).

## Volledig Script

```python
doc_id = document_json["doc_id"]
similar = vector_search(doc_id, k=5)

for doc in similar:
    if doc["similarity_percent"] >= 98:
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Sterk vergelijkbaar met: {doc['name']} ({doc['similarity_percent']}%) - controleer op een duplicaat"
        )
        break
```

## Stapsgewijze Uitleg

1. **Het huidige document-ID ophalen** uit `document_json`.
2. **Vergelijkbare documenten vinden** met `vector_search()`, die de 5 dichtstbijzijnde documenten teruggeeft.
3. **Een hoge drempel toepassen**: alleen een document met een gelijkenis van 98 % of meer activeert de hint.
4. **De hint tonen** bij het factuurnummer met de naam van het vergelijkbare document, zodat de controleur het kan openen en vergelijken.

## Hoe vectorzoeken werkt

Wanneer een document wordt geïndexeerd, wordt de tekst omgezet in een numerieke vingerafdruk. `vector_search()` geeft de documenten terug waarvan de vingerafdruk het dichtstbij ligt, dus documenten met vergelijkbare inhoud, ook als de exacte woorden verschillen. De gelijkenis wordt als percentage getoond.

## Gebruikte Functies

- [vector\_search()](../fulltext-search-functions.md#vector\_search) — Semantisch vergelijkbare documenten vinden
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Een validatiemelding tonen
