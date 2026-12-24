# Regelitems in de export

Wat er met de regelitemtabel gebeurt wanneer een document wordt goedgekeurd en geëxporteerd, hangt af van de exportmethode. Deze pagina legt uit welke kolommen DocBits verlaten, welke verplicht zijn en waarom een export minder regels kan tonen dan het validatiescherm.

## Twee soorten export

De exportmethoden in de tabel zijn de technische identificaties van de exporttypen die u onder [Exporteren](.) configureert. JSON/XML-methoden (webhook, SFTP) sturen de tabel zoals die is. De Infor-methoden sturen wat DocBits daaruit voor het ERP afleidt.

| Exportmethode | Wat er voor de tabel wordt verzonden |
|---|---|
| **webhook**, **watcher**, **sftp**, **infor_sftp** (JSON / XML) | De tabel zoals die op het validatiescherm staat: elke niet-verborgen [tabelkolom](../../global-settings/document-types/table-columns/README.md) van elke rij, met waarde, opgemaakte waarde en betrouwbaarheid. |
| **infor-m3-cloud**, **infor-m3-toml-cloud**, **infor-idm-***, **infor-gls840-onpremise**, **infor-m3-oc-charges-onpremise** (Infor ERP / SAP BODs) | Niet de ruwe tabel. DocBits bouwt hieruit **ontvangstregels** (receipt lines) en **kostenregels** (cost lines) (zie hieronder) en beeldt ze af op de BOD-velden met de mapping die is geconfigureerd onder [Exporteren naar Infor](../../../../infor-integration-and-configuration/exporting-to-infor/README.md). |

## Ontvangstregels en kostenregels (Infor-exports)

Een ERP-factuurregel is ofwel een **ontvangstregel** (receipt line), die een inkooporderontvangst afwikkelt, ofwel een **kostenregel** (cost line), die een bedrag op een grootboekrekening met dimensies boekt. DocBits beslist dit per factuurregel:

* **Ontvangstregels** komen uit de **PO-matching**. Elke factuurregel die aan een inkooporderregel is gematcht (Dashboard → PO Match, of automatisch met *PO auto match*) wordt een ontvangstregel met het inkoopordernummer, de inkooporderregel, de ontvangstregel en de gematchte hoeveelheid en het gematchte bedrag. Een factuur zonder PO-match heeft **geen ontvangstregels**; het exportvoorbeeld toont dan `receipt_lines: []`, wat correct is en geen bug.
* **Kostenregels** komen uit het **boekingsrecord** dat de kostenboekingsstap (of Auto Accounting) aanmaakt: grootboekrekening, dimensies, bedrag, hoeveelheid per regel. Een factuur zonder boekingsrecord heeft geen kostenregels.
* **Belastingregels** worden opgebouwd uit de belastingbedragen in de koptekst, niet uit de tabel.

Voor Infor-exports is de regelitemtabel dus de *invoer* voor PO-matching en boekhouding; wat het ERP ontvangt, is het resultaat van die twee stappen. Een regel die noch PO-gematcht noch geboekt is, bereikt het ERP niet.

{% hint style="warning" %}
Om PO-matching te laten werken, moet de tabel de standaardkolommen **item number, unit price, quantity and total amount** hebben. Als een daarvan verborgen is, toont het validatiescherm *Line Item Table is missing Mandatory column for PO* en kunnen er geen ontvangstregels worden opgebouwd.
{% endhint %}

## Verplichte kolommen en het goedkeuringsdialoogvenster

Voordat een document kan worden goedgekeurd, controleert DocBits de tabel:

1. Elke kolom met de markering **Is Required** (**Settings → Document Types → Table Columns**) moet in elke rij een waarde hebben.
2. Elke rij moet de **regeltotaalcontrole** doorstaan: `total = quantity × unit price + charges − discount` binnen de toegestane tolerantie. De meegeleverde validatieregels staan 0,02 toe; de ingebouwde controle, die wordt uitgevoerd wanneer de validatieregels zijn uitgeschakeld, staat standaard 0,05 toe. Rijen die niet slagen, worden gemarkeerd; de melding noemt de verwachte en de werkelijke waarde.
3. De **som van de regeltotalen** wordt vergeleken met het nettobedrag in de koptekst. Een verschil geeft een waarschuwing. Die houdt het document tegen totdat u **Erkennen** kiest.

Het goedkeuringsdialoogvenster toont wat er nog ontbreekt. Met **Tabelvalidatie overslaan** (Documenttypen → Meer instellingen) kan een beheerder de tabel van een documenttype als geldig laten behandelen; regeltotalen en verplichte kolommen blokkeren het document dan niet meer, maar hun meldingen kunnen nog in de rijen verschijnen. De koptekstcontroles blijven.

Details van de meldingen: [Tabel Extractie Probleemoplossing](../../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md#meldingen-op-de-tabel).

## Lege tabel

* **JSON / XML-exports** laten een tabel zonder rijen weg. Heeft het document geen andere tabel, dan bevat de standaard-JSON `tables: []`. Het ontvangende systeem moet met een ontbrekende tabel kunnen omgaan.
* **Infor-exports** zonder ontvangstregels en zonder kostenregels verzenden alleen de koptekst en de belastingregels. De meeste ERP's weigeren een factuur zonder regels; configureer Auto Accounting of een standaardkostenregel voor zulke documenttypen, of stuur ze naar een andere export.
* Een documenttype **zonder tabel** (geen tabel geconfigureerd) verzendt nooit regelgegevens; dat is normaal voor documenttypen zoals orderbevestigingen die op koptekstniveau worden gematcht.

## Controleren voordat u goedkeurt

Meldt het ERP ontbrekende regels, controleer dan eerst de twee bronnen: is de factuurregel aan een inkooporderregel gekoppeld, of bestaat er een boekingsrecord voor? Support of uw DocBits-partner kan ook de exportvoorvertoning van het document lezen.

Voor partners met API- of MCP-toegang: de MCP-tool `get_export_preview(doc_id)` geeft een samenvatting terug. Dit is niet het bestand dat naar het ERP wordt verzonden.

| Onderdeel van de voorvertoning | Inhoud |
| --- | --- |
| `fields` | De koptekstvelden met waarde en opgemaakte waarde |
| `invoice_data` → `receipt_lines`, `line_charges`, `tax_lines` | Worden alleen gevuld uit factuurregels die aan een inkooporder zijn gekoppeld. Zonder PO-match zijn alle drie leeg. |
| `invoice_data` → `header_charges` | Kosten op koptekstniveau die uit de inkooporderkoppeling voortkomen |
| `invoice_data` → `cost_lines` | De sleutel is aanwezig, maar voor de factuur altijd leeg. DocBits maakt de kostenregels tijdens de export op basis van het boekingsrecord. |
| `debit_note_data`, `credit_note_data` | Dezelfde structuur voor debet- en creditnota's. Hier kan `cost_lines` wel gevuld zijn, met verschillen uit de inkooporderkoppeling. |

Lege `cost_lines` in de voorvertoning bewijzen dus niet dat het boekingsrecord ontbreekt, en lege `tax_lines` bewijzen niet dat de export geen belastingregels heeft. De voorvertoning heeft geen onderdeel `tables`. Lees de tabel voor JSON- of XML-exports met `get_extracted_tables(doc_id)`.

## Gerelateerde pagina's

* [Exporteren](.): exportconfiguraties en -methoden
* [Tabelkolommen](../../global-settings/document-types/table-columns/README.md)
* [Exporteren naar Infor](../../../../infor-integration-and-configuration/exporting-to-infor/README.md): BOD-veldmappings voor ontvangst-, kosten- en belastingregels
