# Codes in het validatierapport

Zoek de code in het rapport en open de aangegeven regel in het XML-bestand. Los leesfouten eerst op, want die kunnen verdere controles verhinderen.

[Validatierapport](validation-report.md)

## Bestand en XML-bijlage

| Code | Wat u kunt doen |
| --- | --- |
| `PDF-UNREADABLE` | Open de oorspronkelijke PDF. Vraag een nieuwe kopie als het bestand beschadigd is. |
| `PDFA-NOT-A3` | Controleer de PDF/A-versie. Vraag zo nodig een nieuwe export als PDF/A-3. |
| `FX-AF-MISSING` | Vraag de leverancier de PDF opnieuw te maken met het XML-bestand van de factuur erin. |
| `XML-PARSE` | Controleer regel en kolom. Laat de afzender een onjuiste XML-tag corrigeren. |
| `XSD-VALIDATION-ERROR` | De structuur wijkt af van het schema. Geef de leverancier de naam van het element en het XML-pad. |

## Versie en uitgevoerde controles

| Code | Wat u kunt doen |
| --- | --- |
| `VAL-VERSION-NOT-ALLOWED` | Vergelijk de opgegeven versie met de toegestane versies voor dit documenttype. |
| `VAL-PROFILE-NOT-ALLOWED` | Controleer het ZUGFeRD- of Factur-X-profiel met uw beheerder. |
| `VAL-VERSION-NO-BUNDLE` | Voor deze versie ontbreken de regels. DocBits kon het schema en de bedrijfsregels niet controleren. Dit kan voorkomen bij XRechnung 4.0 Preview. |
| `VAL-FORMAT-UNSUPPORTED` | Er zijn geen passende regels voor dit formaat. Deze melding alleen blokkeert de factuur niet. Raadpleeg uw beheerder. |
| `VAL-RULES-NOT-CHECKED` | Er zijn geen bedrijfsregels toegepast. Geef de beheerder het formaat, het profiel en het tijdstip van de controle. |

## Identificatie en bedragen

| Code | Wat u kunt doen |
| --- | --- |
| `BR-CO-26` | Vraag om ten minste één identificatie van de verkoper in de XML (BT-29, BT-30 of BT-31). |
| `BR-DE-15` | De referentie van de koper (BT-10) ontbreekt. Geef de leverancier de afgesproken referentie. |
| `VAL-BUYER-REFERENCE-MISSING` | Uw organisatie vereist de referentie voor dit formaat. Controleer de instelling in de wizard. |
| `VAL-AMOUNT-SUM-MISMATCH` | Vergelijk het totaal met het berekende bedrag en controleer de afrondingsmarge. |

## Bankgegevens en btw

| Code | Wat u kunt doen |
| --- | --- |
| `VAL-IBAN-CHECKSUM` | Het controlegetal klopt niet. Vraag de leverancier het IBAN te controleren. |
| `VAL-IBAN-COUNTRY-NOT-ALLOWED` | Vergelijk de landcode van het IBAN met het toegestane land. |
| `VAL-BIC-MISSING` | De verplichte BIC voor de overschrijving ontbreekt. Controleer de betaalwijze. |
| `VAL-BIC-INVALID` | Vraag de leverancier de opbouw van de BIC te controleren. |
| `VAL-VAT-REVERSE-CHARGE-NOT-ACCEPTED` | Ga na of u verlegde btw (`AE`) accepteert. |
| `VAL-VAT-INTRA-COMMUNITY-NOT-ACCEPTED` | Controleer de instelling voor intracommunautaire leveringen (`K`). |

Start de verwerking opnieuw als u een instelling hebt gewijzigd. Verwerk een gecorrigeerde factuur van de leverancier als een nieuw document.

[Volgende stap en een document afwijzen](validation-next-step-and-reject.md)
