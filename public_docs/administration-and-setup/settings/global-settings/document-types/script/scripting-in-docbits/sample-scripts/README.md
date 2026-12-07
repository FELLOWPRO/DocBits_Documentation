# Voorbeeldscripts

Deze voorbeelden tonen typische scripttaken voor documentverwerking. Elk voorbeeld heeft een korte beschrijving, de trigger waarvoor het is bedoeld, het volledige script, een uitleg en de gebruikte functies.

{% hint style="warning" %}
**Pas aan voordat u ze gebruikt.** De voorbeelden zijn uitgangspunten, geen kant-en-klare oplossingen. Veldnamen (bijvoorbeeld `supplier_id`, `purchase_order`, `net_amount`), tabel- en kolomnamen, opzoektabellen, gebruikersgroepen, drempelwaarden, valuta en belastingcodes zijn plaatsaanduidingen die u moet afstemmen op uw eigen documenttype en organisatie. Test elk script in een testorganisatie met representatieve documenten voordat u het voor live documenten activeert.
{% endhint %}

## Waar scripts worden aangemaakt

Scripts horen bij een documenttype. Open **Instellingen → Documenttypen** (groep **Documentverwerking**), selecteer **Scripts** bij het documenttype en gebruik **New**. De **Trigger** die u daar kiest, bepaalt wanneer het script draait. Zie [Scripts activeren en beheren](../../script-activation-and-management.md) en [Scripts testen](../../testing-scripts.md).

## Triggers

De onderstaande triggernamen zijn die welke de scripteditor aanbiedt, met één uitzondering: `ON_AUTO_LOOKUP_POPULATION` wordt door het systeem gestart wanneer een opzoeking velden vult en **kan niet worden geselecteerd** in de editor. De voorbeelden gebruiken vooral `AFTER_FORMATTING` en `ON_FIELD_CHANGE`.

| Trigger | Wanneer het script draait |
| --- | --- |
| `AFTER_EXTRACTION` | Nadat de waarden uit het document zijn geëxtraheerd. |
| `BEFORE_TRANSFORMATION`, `AFTER_TRANSFORMATION` | Vóór of na de transformatiestap. |
| `BEFORE_PO_MATCHING` | Vóór de PO-matching. |
| `BEFORE_VALIDATION`, `AFTER_VALIDATION` | Vóór of na de validatiestap. |
| `BEFORE_FORMATTING`, `AFTER_FORMATTING` | Vóór of na het opmaken van de waarden (datums, bedragen). `AFTER_FORMATTING` is de gebruikelijke keuze voor controles en berekeningen op net verwerkte documenten; hij draait één keer per verwerkingsrun. |
| `ON_FIELD_CHANGE` | Telkens wanneer een gebruiker op het validatiescherm een veld wijzigt, zodat regels zoals "verplicht als" actueel blijven terwijl mensen werken. |
| `ON_TABLE_CHANGE` | Telkens wanneer een gebruiker een tabel wijzigt. |
| `ON_AUTO_LOOKUP_POPULATION` | Wanneer een opzoeking automatisch velden vult. Niet selecteerbaar in de editor. |
| `ON_SAVE` | Wanneer een gebruiker het document opslaat. |
| `APPROVAL` | In de goedkeuringsstap. |
| `ALL` | Bij de meeste triggermomenten, en altijd na de scripts van de specifieke trigger. Gebruik met zorg, want het script draait dan zeer vaak. |

## Voorbeelden per toepassing

### Datavalidatie
- [Leverancier Lookup Validatie](lookup-supplier-validation.md) — Leverancier valideren tegen stamgegevens
- [Tabelsom Validatie](table-sum-validation.md) — Controleren of regeltotalen overeenkomen met het nettobedrag

### Automatisering
- [Automatische PO-Matching](auto-po-matching.md) — Automatische PO-matching starten
- [Auto-Export op Basis van Voorwaarden](status-auto-export.md) — Validatie overslaan voor laagrisicofacturen (met zorg gebruiken)
- [Vervaldatumberekening](due-date-calculation.md) — Betalingstermijnen berekenen met weekendoverslag

### Bedrijfsregels
- [Belastingcode Detectie](tax-code-detection.md) — Een belastingcode afleiden uit de documenttekst en bedragen
- [Taak bij Hoog Factuurbedrag](task-high-amount.md) — Goedkeuringstaak aanmaken voor grote facturen
- [Dynamische Verplichte Velden](dynamic-required-fields.md) — Verplichte velden aanpassen op basis van de valuta

### Fulltext en vectorzoeken
Voor deze voorbeelden moet full-text search voor uw organisatie zijn ingeschakeld (zie [Fulltext & Vector Zoekfuncties](../fulltext-search-functions.md)).
- [Dubbele Factuur Detectie](duplicate-invoice-detection.md) — Mogelijke dubbele facturen vinden
- [Vergelijkbare Documenten Detectie](similar-document-detection.md) — Een hint tonen bij sterk gelijkende documenten
- [Compliance Tekstzoeken](compliance-text-search.md) — Het archief gebruiken om leveranciers te vinden die eerder een compliancezin gebruikten
- [ERP Leverancier Validatie](erp-vendor-validation.md) — De leverancier valideren tegen ERP-stamgegevens
- [Ontbrekende Velden Invullen uit Historie](fill-missing-fields-from-history.md) — Een leveranciersnaam voorstellen op basis van eerdere documenten

### Meer voorbeelden
- [Totale Kosten Berekenen](calculating-total-charges-script-for-docbits-1.md) — Vracht- en verpakkingsbedragen optellen
- [Lege Regels Verwijderen](delete-lines-with-empty-quantity-and-amount.md) — Lege rijen verwijderen en het nettobedrag controleren
- [Velden formatteren en combineren](more-examples.md) — Referentienummers aanvullen, uitgebreide factuurnummers opbouwen
- [USD als Standaardvaluta](usd-as-default-currency.md) — Een standaardvaluta instellen en controleren
