# M3-export met een TOML-toewijzing

Met een TOML-toewijzing vertelt u DocBits **welke factuurgegevens M3 moet ontvangen en hoe deze worden voorbereid**. U kunt bijvoorbeeld factuurnummer, valuta en orderregels aan M3-velden koppelen. Het bestand kan ook regels bevatten voor bepaalde verschillen tussen een factuur en de inkooporder.

TOML bevat instructies; het verstuurt zelf geen factuur. DocBits gebruikt het via een actieve exportconfiguratie **Infor IDM + M3 (TOML)** voor het document.

## Wat kan ik met TOML doen?

| Uw doel | Instelling | Voorbeeld |
| --- | --- | --- |
| Factuurgegevens versturen | Een DocBits-veld aan een M3-kopveld koppelen. | Factuurnummer naar `SINO`. |
| Ordergegevens versturen | Waarden van iedere voorbereide ontvangstregel koppelen. | Ordernummer van de regel naar `PUNO`. |
| Bedragen en extra regels versturen | Aanwezige belasting-, kosten- en toeslagregels toewijzen. | Een kostenbedrag op een M3-kostenregel. |
| Verschillen met de order behandelen | Criteria en acties instellen voor ondersteunde situaties. | Bepalen wat er gebeurt met een prijs buiten tolerantie. |
| Debet- of creditnota's behandelen | Afzonderlijke toewijzingen instellen wanneer het proces deze nota's maakt. | Kop en regels van de gemaakte nota. |

Uw M3-inrichting bepaalt welke velden verplicht zijn. Stem regels en boekhoudkundige gevolgen af met de verantwoordelijken voor M3 en financiën. Niet iedere factuur levert ieder regeltype op.

## Eén factuur door de export volgen

Neem een testfactuur **INV-1001** met een orderregel:

1. DocBits leest de factuur en de geëxtraheerde velden.
2. Als de factuur met een order wordt vergeleken, bepalen ingestelde regels mede welke regels en waarden worden voorbereid.
3. TOML zet de waarden in M3-velden: hier het factuurnummer in `SINO` en het ordernummer van iedere ontvangstregel in `PUNO`.
4. De actieve TOML-exportconfiguratie verstuurt de gegevens naar het ingestelde doel. Controleer het resultaat in DocBits en bevestig ontvangst en boeking in M3.

Een voorbeeldweergave of actieve configuratie bewijst op zichzelf geen ontvangst of boeking. Het voorbeeld betekent ook niet dat iedere export orderregels maakt of automatisch boekt.

## Stap 1: Een veilige test voorbereiden

1. Bepaal de organisatie, het documenttype en eventuele suborganisatie.
2. Vraag een goedgekeurd TOML-sjabloon en de juiste Infor-verbindings- en IDM-toewijzingsbestanden op. Het verbindingsbestand kan inloggegevens bevatten; behandel het veilig.
3. Bewaar een kopie van de werkende toewijzing. Bereid een representatieve factuur en een M3-**testdoel** voor, inclusief relevante order- en verschilgevallen.

## Stap 2: De gegevens voor M3 kiezen

Open **Instellingen → Documentverwerking → Stamgegevens opzoeken → Regelbeheer** en de betreffende regelset. Dupliceer eerst een alleen-lezen **Default**-sjabloon. Het TOML-bestandspaneel toont de toewijzing; de regellijst toont wat de voorbereide gegevens kan beïnvloeden.

Zoek de factuurkop en ontvangstregels. Dit fragment is een voorbeeld, **geen volledig bestand**:

```toml
[export_configuration.header.fields]
SINO = "[invoice_id]"

[export_configuration.receipt_lines.fields]
PUNO = "[[purchase_order]]"
```

Lees `SINO = "[invoice_id]"` als volgt:

1. `SINO` is het doelveld in M3.
2. `[invoice_id]` is het DocBits-documentveld dat wordt gelezen.
3. Bevat dit `INV-1001`, dan is dat de bedoelde waarde voor `SINO`.

`[[purchase_order]]` leest het ordernummer van de **huidige regel**. In deze voorbeelden betekenen enkele haken binnen aanhalingstekens een documentveld en dubbele haken een regelwaarde. Tekst zonder haken is een vaste waarde. Haken om een sectietitel geven een onderdeel van het TOML-bestand aan en hebben een andere functie.

Controleer bron- en doelveld met uw integratiebeheerder. Behoud aanhalingstekens en haken bij wijzigingen en sla de regelset op. Geldig TOML kan nog steeds verkeerde waarden opleveren bij een verkeerde veldnaam of een verkeerd regeltype.

### Andere onderdelen van het bestand

| Sectie | Doel |
| --- | --- |
| `metadata` | Beschrijft bestand en versie; activeert geen export. |
| `export_configuration.header.fields` | Wijst gegevens voor de hele factuur toe. |
| `export_configuration.receipt_lines.fields` | Wijst iedere voorbereide ontvangstregel toe. |
| `tax_lines`, `cost_lines`, `order_header_charges`, `order_line_charges` | Wijzen aanwezige belasting-, kosten- en toeslagregels toe. |
| `debit_note`, `credit_note` | Afzonderlijke toewijzingen voor door het proces gemaakte nota's. |
| `conflict_resolution.rule` | Regels met actieve status, criteria en acties. |
| `enums` | Benoemde opties; activeert deze niet automatisch als regels. |

[Regelbeheer](../../../administration-and-setup/settings/document-processing/rule-manager/README.md) legt criteria en acties uit. Test een geval dat aan de voorwaarde voldoet en een geval dat er niet aan voldoet; het juiste resultaat hangt af van de afgesproken regel.

## Stap 3: TOML aan de export koppelen

<figure><img src="../../../.gitbook/assets/prior-u024-nl.png" alt="Exportconfiguratie naar Infor IDM + M3 met TOML"><figcaption><p>Exportconfiguratie naar Infor IDM + M3 met TOML</p></figcaption></figure>

1. Open **Instellingen → Exporteren** in de bedoelde organisatie. Maak of open een configuratie die u mag beheren.
2. Kies **Documenttype** en eventueel **Suborganisatie**.
3. Kies **Infor** voor de export en **Infor IDM + M3 (TOML)** als Infor-type. In de afbeelding heet dat veld **Informatietype**.
4. Voeg de vereiste verbindings- en IDM-bestanden toe. Upload het goedgekeurde TOML-bestand of kies de opgeslagen regelset met de TOML-selectie. De afgebeelde knop heet **Selecteer Toml-monster**; daarmee kiest u een TOML-voorbeeld. Andere versies gebruiken **Select Toml Sample** of **Select TOML**. Het `.properties`-bestand van de andere M3-variant is een ander bestand.
5. Controleer documenttype, bereik en bestanden vóór het opslaan. Open de configuratie opnieuw en controleer de gekoppelde TOML. Volg uw goedkeuringsproces bij activeren of wijzigen.

## Stap 4: De actieve TOML-export controleren

Zoek in de exportlijst de juiste rij voor documenttype en suborganisatie:

1. De configuratie is **actief**, met een groene indicator.
2. **Exportmethode** is `infor-m3-toml-cloud`. `infor-m3-cloud` hoort bij de andere M3-toewijzingsvariant.
3. Open de configuratie en controleer het bedoelde TOML-bestand of de regelset. De titel is vrij te kiezen en identificeert de methode niet op zichzelf.

Dit toont de huidige configuratie. Het bewijst niet welk bestand een eerdere export gebruikte of dat M3 een factuur heeft ontvangen.

## Stap 5: Waarden en overdracht testen

1. Sla de regelset in een niet-productieomgeving op en wijs deze toe aan de betreffende exportconfiguratie. Open **Test Export Json** in Regelbeheer, voer de testdocument-ID in en kies **Test**. De opgeslagen en gekoppelde configuratie wordt gebruikt; niet-opgeslagen wijzigingen niet.
2. Vergelijk factuurnummer, leverancier, valuta, datums en totaal met het document. Controleer daarna alle toepasselijke ontvangst-, belasting-, kosten- en toeslagregels. In het voorbeeld moet `SINO` de waarde `INV-1001` bevatten.
3. Test de relevante order- en verschilgevallen. Een juiste kop valideert niet automatisch regels of regelacties.
4. Voer de afgesproken volledige test naar een toegestaan testdoel uit. Controleer DocBits en laat de M3-verantwoordelijke **ontvangst en boeking afzonderlijk** bevestigen. Een geaccepteerd verzoek bevestigt geen boeking.

## Als het resultaat afwijkt

| Waarneming | Eerst controleren |
| --- | --- |
| Leeg of verkeerd veld | DocBits-veld-ID, haken, regeltype en opgeslagen TOML van de actieve configuratie. |
| Ontbrekende regel of ander bedrag | Brondocument, voorbereide regels en regelresultaat vóór wijziging van de toewijzing. |
| M3 weigert de overdracht | Antwoord, doelveldvereisten en verbinding. Controleer vóór opnieuw versturen of het document al is ontvangen. |

Zie ook de [M3-integratie](README.md).
