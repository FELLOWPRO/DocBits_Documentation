# M3-kostenelementen importeren voor tabelextractie

Als DocBits bij het openen van een document de melding **"Costing elements are not properly configured"** toont, vraag dan een beheerder om zowel de geïmporteerde kostenelementgegevens als de instelling voor tabelextractie te controleren. Deze handleiding laat zien waar u de gegevens voorbereidt en waar u ze in DocBits controleert.

## 1. De M3-export voorbereiden

1. Open in uw M3-omgeving **PPS280** en selecteer de kostenelementregels die uw organisatie nodig heeft. De menu's en beschikbare regels hangen af van uw M3-tenant en uw rechten.
2. Biedt uw M3-scherm **Tools → Export to Excel**, exporteer dan de geselecteerde regels of alle benodigde regels. Controleer vóór het exporteren de omvang: het hieronder getoonde historische dialoogvenster heeft een maximaal aantal rijen.
3. Bewaar de oorspronkelijke export. Werk op een kopie, zodat u elke gekoppelde kolom met de M3-bron kunt vergelijken.

<figure><img src="../../../.gitbook/assets/image (431).png" alt="Historisch M3-voorbeeld van PPS280 met het geopende menu Tools voor een Excel-export"><figcaption><p>Historisch M3-voorbeeld: zoek de exportactie in uw eigen tenant.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (432).png" alt="Historisch M3-dialoogvenster Export to Excel met opties voor geselecteerde rijen, alle rijen en gegevensformaat"><figcaption><p>Historisch M3-voorbeeld: kies de rijen en het formaat bewust.</p></figcaption></figure>

## 2. Een CSV-bestand voor DocBits voorbereiden

Koppel de export aan deze kolomnamen voordat u het bestand als CSV opslaat. Controleer de betekenis van elke bronkolom bij uw M3-beheerder; de letterposities in een Excel-export zijn geen stabiele interface.

| DocBits-kolom | Waarde om in de M3-export te controleren |
| --- | --- |
| `costing_element` | Code van het kostenelement |
| `description` | Leesbare naam van het element |
| `charge_operator` | Operator van de toeslag |
| `charge_type` | Type toeslag |
| `distribution_method` | Verdelingsmethode |
| `distribution_type` | Verdelingstype |
| `charge_sequence_number` | Volgnummer, indien door uw configuratie geleverd |

Verwijder niet-relevante kolommen uit de CSV-kopie. Controleer vóór het importeren enkele rijen, ook met speciale tekens en lege waarden. De onderstaande schermafbeelding is een **ouder M3-spreadsheetvoorbeeld**, geen importsjabloon van DocBits.

<figure><img src="../../../.gitbook/assets/image (106).png" alt="Historische M3-spreadsheet met kostenelementcodes, namen en extra bronkolommen vóór de koppeling"><figcaption><p>Gebruik de spreadsheet alleen om de brongegevens te herkennen; koppel de kolommen op basis van hun betekenis.</p></figcaption></figure>

## 3. Importeren in DocBits

1. Open **Instellingen → Documentverwerking → Stamgegevens opzoeken**.
2. Selecteer onder **Imported** de knop **plus**. Hiermee opent **Upload CSV**.
3. Voer `costing_element` in bij **Data Type** en selecteer uw CSV-bestand bij **File**.
4. Stel **Delimiter** in op het scheidingsteken dat uw bestand gebruikt. Het huidige dialoogvenster toont mogelijk eerst `;`; ga er niet van uit dat het bestand een komma gebruikt.
5. Controleer **On Conflict**, **Replace All** en **Auto Generate Id** samen met uw beheerder voordat u uploadt. Deze keuzes kunnen bestaande geïmporteerde gegevens wijzigen. **Cancel** sluit het dialoogvenster zonder te importeren; **Upload** start de import nadat het CSV-bestand en de opties zijn gecontroleerd.
6. Open na de import het nieuwe item onder **Imported** en controleer of de verwachte kostenelementcodes en omschrijvingen zichtbaar zijn.

<figure><img src="../../../.gitbook/assets/dbdc160-lookup-master-data-en.png" alt="Actueel Engelstalig DocBits-scherm Lookup Master Data met de groep Imported en de plusknop"><figcaption><p><em>Afbeelding · Engels</em> — De plusknop naast Imported opent het uploaddialoogvenster voor CSV-bestanden.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc160-upload-csv-en.png" alt="Actueel Engelstalig dialoogvenster Upload CSV met Data Type, File, Delimiter, On Conflict, Replace All en Auto Generate Id"><figcaption><p><em>Afbeelding · Engels</em> — Stem het scheidingsteken af op uw bestand en controleer de vervangingsopties voordat u uploadt.</p></figcaption></figure>

## 4. De extractie-instelling controleren

Open **Instellingen → Documentverwerking → Classificatie en extractie → Extractie** en zoek **Table extraction for costing element**. Controleer of de instelling is geconfigureerd voor het documenttype dat u test. Open daarna een geschikt document opnieuw en controleer of de oorspronkelijke configuratiefout is verdwenen. Blijft de fout bestaan, geef uw beheerder dan het documenttype, de code van het kostenelement en de exacte tekst van de foutmelding.

<figure><img src="../../../.gitbook/assets/table-extraction-costing-element-20261207.png" alt="Actueel DocBits-scherm Classificatie en extractie, sectie Extractie, met de instelling Table extraction for costing element"><figcaption><p>De instelling staat in de sectie Extractie van Classificatie en extractie.</p></figcaption></figure>

De Sandbox-schermafbeeldingen van de dialoogvensters Lookup Master Data en Upload CSV tonen de huidige bedieningselementen in de synthetische organisatie **DocBits Documentation Test A**. Bij het opstellen van deze handleiding is geen M3-export of CSV-bestand geüpload; controleer het resultaat van de import daarom in uw eigen omgeving.

**Gerelateerde handleidingen** · [M3](README.md) · [Veldmappings](../field-mappings.md)
