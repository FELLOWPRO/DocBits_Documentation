# Velden formatteren en combineren

Twee korte voorbeelden voor veldwaarden die een vaste opmaak moeten volgen. Beide gebruiken de trigger `AFTER_FORMATTING`; zie [Voorbeeldscripts](README.md#triggers) voor de plek waar u die selecteert. De veldnamen zijn voorbeelden; vervang ze door de velden van uw documenttype.

## Referentienummers met voorloopnullen aanvullen

**Doel:** Sommige externe systemen of autoriteiten verwachten referentienummers van een vaste lengte, bijvoorbeeld 10 tekens. Het script vult kortere nummers links aan met nullen, bijvoorbeeld wordt `12345` `0000012345`. Het is bedoeld voor een documenttype met het veld `reference_number`, zoals een exportcertificaat.

```python
ref_number = get_field_value(document_data, "reference_number", "")

# Aanvullen tot een minimumlengte van 10 tekens
if ref_number and len(ref_number) < 10:
    set_field_value(document_data, "reference_number", ref_number.zfill(10))
```

Een leeg veld blijft ongewijzigd. Controleer de vereiste lengte bij het ontvangende systeem voordat u het script gebruikt.

## Een uitgebreid factuurnummer samenstellen

**Doel:** Combineert het factuurnummer en het inkoopordernummer tot één identificatie, bijvoorbeeld `INV-1001-PO-77`, zodat documenten beter te traceren zijn. Het resultaat wordt geschreven naar het veld `invoice_extended_number`, dat wordt aangemaakt als het niet bestaat.

```python
invoice_id = get_field_value(document_data, "invoice_id", "")
purchase_order = get_field_value(document_data, "purchase_order", "")

# Voeg de aanwezige delen samen, gescheiden door een koppelteken
extended_number = "-".join(part for part in [invoice_id, purchase_order] if part)

if extended_number:
    set_field_value(document_data, "invoice_extended_number", extended_number)
```

Ontbreekt een deel, dan wordt alleen het beschikbare deel gebruikt. Ontbreken beide, dan wordt het veld niet gewijzigd.

## Gebruikte functies

- [get\_field\_value()](../field-functions.md#get\_field\_value) — veldwaarde lezen
- [set\_field\_value()](../field-functions.md#set\_field\_value) — veldwaarde schrijven; maakt het veld zo nodig aan
