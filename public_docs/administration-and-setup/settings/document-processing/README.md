# Documentverwerking

De instellingen voor **Documentverwerking** bepalen hoe DocBits documenten leest, classificeert, verrijkt, valideert en exporteert, en hoe lang het ze bewaart. U vindt ze in **Instellingen** onder de groep **Documentverwerking**.

De meeste onderdelen wijzigen het gedrag voor **elk nieuw document** van de organisatie. Controleer een wijziging eerst met een testdocument en wijzig één onderdeel tegelijk, zodat u kunt zien welke wijziging welk effect had.

| Onderdeel | Waarvoor | Wanneer wijzigen |
| --- | --- | --- |
| [Documenttypen](../global-settings/document-types/README.md) | Velden, tabellen en opties per documenttype. | Wanneer een documenttype andere velden of ander gedrag nodig heeft. |
| [Importeren](import/README.md) | Automatische import via FTP/SFTP en e-mail. | Wanneer documenten automatisch moeten binnenkomen. |
| [OCR-instellingen](ocr-settings.md) | Hoe tekst uit documenten wordt gelezen. | Wanneer tekst ontbreekt of verkeerd wordt gelezen. |
| [Classificatie en extractie](classification-and-extraction/README.md) | Hoe het documenttype wordt herkend en waarden worden geëxtraheerd. | Wanneer documenten aan het verkeerde type worden toegewezen of waarden ontbreken. |
| [Stamgegevens opzoeken](master-data-lookup.md) | Vergelijkt geëxtraheerde waarden met uw stamgegevens. | Wanneer waarden moeten worden aangevuld of getoetst aan referentiegegevens. |
| [Waardenlijsten](list-of-values.md) | Lijsten met toegestane waarden voor velden. | Wanneer een veld alleen gedefinieerde waarden mag accepteren. |
| [Regelbeheer](rule-manager/README.md) | Regels om verschillen tussen factuur- en bestelordergegevens op te lossen. | Wanneer PO-matching of export eigen oplossingsregels nodig heeft. |
| [Beslissingsbomen](decision-trees/README.md) | Regelgebaseerde routering en beslissingen. | Wanneer documenten op basis van voorwaarden moeten worden gerouteerd of geprijsd. |
| [E-documenten](e-documents/README.md) | Validatie van elektronische facturen (bijvoorbeeld XRechnung, ZUGFeRD). | Wanneer binnenkomende elektronische facturen aan standaarden moeten worden getoetst. |
| [Vervaldatumberekening](due-date-calculation.md) | Hoe vervaldatums en kortingsdatums uit betalingsvoorwaarden worden afgeleid. | Wanneer vervaldatums afwijken van uw betalingsvoorwaarden. |
| [Exporteren](export/README.md) | Waarheen en hoe verwerkte documenten worden geëxporteerd. | Wanneer documenten DocBits op een andere manier moeten verlaten. |
| [Module](module/README.md) | Schakelaars voor optionele modules, bijvoorbeeld orders en financiën. | Wanneer een module moet worden in- of uitgeschakeld. |
| [Documentverval](documents-expiry.md) | Hoe lang documenten worden bewaard voordat ze worden verwijderd. | Wanneer bewaarregels veranderen. |

## Waar begint u als er iets niet klopt

| Wat u wilt controleren | Handleiding |
| --- | --- |
| Tekst ontbreekt of wordt verkeerd gelezen | [OCR-instellingen](ocr-settings.md) |
| Een waarde moet met referentiegegevens worden vergeleken | [Stamgegevens opzoeken](master-data-lookup.md) of [Waardenlijsten](list-of-values.md) |
| Een vervaldatum is onverwacht | [Vervaldatumberekening](due-date-calculation.md) |
| Een document moet DocBits verlaten | [Exporteren](export/README.md) |
| Een regel moet een document routeren of wijzigen | [Beslissingsbomen](decision-trees/README.md) |
