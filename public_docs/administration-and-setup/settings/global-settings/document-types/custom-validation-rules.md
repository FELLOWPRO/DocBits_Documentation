# Aangepaste validatieregels

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/custom-validation-rules/v1/nl.mp4" %}

## Overzicht

Met aangepaste validatieregels kan een beheerder **eigen controles** definiëren op de gegevens die DocBits uit een document extraheert — zonder een script te schrijven en zonder te wachten op een productwijziging.

Een regel beantwoordt drie vragen:

1. **Waar** wordt het probleem getoond? Op een headerveld of op een cel van een tabelrij.
2. **Wanneer** is de regel van toepassing? Altijd, of alleen voor documenten (of rijen) die aan een voorwaarde voldoen — zie [Regelvoorwaarden (Applies when)](rule-conditions-applies-when.md).
3. **Wat** moet waar zijn? Een veld moet gevuld zijn, een formaat volgen, binnen een bereik liggen, overeenkomen met een lijst, correct vergelijken met een ander veld of optellen.

Als de controle mislukt, markeert DocBits het veld of de cel op het **validatiescherm** en toont uw bericht — precies zoals bij een ingebouwde controle. Bij de ernst **Fout** kan het document niet worden gevalideerd totdat het probleem is opgelost. Bij **Waarschuwing** wordt het document ook tegengehouden, maar de gebruiker kan het vrijgeven door de melding op het veld te bevestigen zonder de waarde te wijzigen — zie [Een waarschuwing bevestigen op het validatiescherm](custom-validation-rules.md#een-waarschuwing-bevestigen-op-het-validatiescherm).

Regels worden per **documenttype** gedefinieerd en worden uitgevoerd op elk document van dat type: tijdens de verwerking en telkens wanneer het document wordt opgeslagen.

Iedereen die de instellingen kan openen, kan de regels lezen en testen. Het aanmaken, bewerken, activeren, importeren en verwijderen van regels vereist een **organisatiebeheerder**; andere gebruikers krijgen de foutmelding "organization administrator required".

### Problemen die ze oplossen

| Zakelijke eis                                                   | Zonder aangepaste regels               | Met een aangepaste regel                                                                             |
| --------------------------------------------------------------- | -------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Duitse facturen boven 250 EUR moeten het btw-nummer van de leverancier vermelden | een script, of gebruikers moeten eraan denken | **Vereist** op Supplier Tax ID, _applies when_ de herkomst DE is en het totaalbedrag groter is dan 250 |
| De factuurnummers van een leverancier zien er altijd uit als `INV-123456` | typefouten bereiken het ERP           | **Patroon** `^INV-\d{6}$` op Invoice Number voor die leverancier                                    |
| Elke artikelregel heeft een hoeveelheid groter dan nul nodig    | regels met hoeveelheid 0 worden geëxporteerd | **Bereik** (minimum 0.01) op de kolom Quantity                                                        |
| De vervaldatum mag niet vóór de factuurdatum liggen             | verkeerde betaalruns                   | **Vergelijk velden**: Due Date op of na Invoice Date                                                   |
| De regels moeten optellen tot het nettobedrag                   | alleen de vaste ingebouwde controle    | **Formule** `sum(row.NET_AMOUNT) == header.total_net_amount` met uw eigen tolerantie                 |
| Alleen valuta's die uw ERP kent zijn toegestaan                 | exportfouten in het ERP                | **Lijst met waarden** op Currency                                                                       |
| Ongebruikelijke waarden markeren zonder een correctie af te dwingen | een script, of gebruikers moeten eraan denken | elke regel met de ernst **Waarschuwing** — de gebruiker bevestigt de waarde met **Acknowledge**    |

## Aangepaste validatieregels inschakelen

Aangepaste validatieregels worden **per documenttype** ingeschakeld. Er is geen schakelaar voor de hele organisatie.

1. Ga naar **Instellingen → Documentverwerking → Documenttypen**.
2. Klik op de kaart van het documenttype op het tandwiel.
3. Open het gedeelte **Aangepaste validatieregels** en zet de schakelaar aan.
4. Klik op **Validatieregels beheren** om de regellijst te openen.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207-nl.png" alt="Schakelaars voor lay-outs, aangepaste validatieregels en transformatieregels"><figcaption><p>Schakel Aangepaste validatieregels in en klik op Validatieregels beheren om de regels voor dit documenttype te bekijken.</p></figcaption></figure>

Vanaf nu toont de kaart van het documenttype ook een link **Validation Rules**, en een link **Logs** voor de uitvoeringslogboeken.

<figure><img src="../../../../.gitbook/assets/doc-types-rules-links.png" alt="The document type card with the Validation Rules link"><figcaption><p>De links op de kaart van het documenttype</p></figcaption></figure>

{% hint style="warning" %}
**De schakelaar verandert hoe de bedragcontroles worden uitgevoerd.** Zolang aangepaste validatieregels voor een documenttype zijn ingeschakeld, worden de bedragcontroles door regels uitgevoerd: de totaalcontrole ("totaalbedrag = nettobedrag + btw-bedrag") komt terug als een **actieve systeemstandaardregel** (`totals_sum_check_us` / `totals_sum_check_eu`), dus u hoeft die niet opnieuw aan te maken. De controles op regelbedrag en korting (`line_total_math*`) zijn systeemstandaarden die standaard **inactief** zijn; activeer degene die bij uw documenten past als u erop vertrouwt. Zie [Systeemstandaardregels](custom-validation-rules.md#catalogus-van-systeemstandaardregels). Alle andere veldvalidaties (verplichte velden, formaten, stamgegevens) blijven gewoon draaien.
{% endhint %}

## De regellijst

**Document Types → (document type) → Validation Rules** toont alle regels van het documenttype.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207.png" alt="The Custom Validation Rules list with the Field group level filter, the Import and Export buttons and the open row menu of a rule"><figcaption><p>De regellijst: filter op niveau en status, Import en Export in de werkbalk, en het rijmenu met Edit, Duplicate, Export en Delete.</p></figcaption></figure>

Elke kaart toont de naam en beschrijving van de regel en de badges voor het **niveau** (Header / Line / Table / Field group), de **ernst** (Error / Warning), het **veld** waaraan de fout is gekoppeld en de **bron**. Gebruik de schakelaar rechts om een regel te activeren of te deactiveren en het menu **⋮** om de regel te bewerken, te dupliceren, te exporteren of te verwijderen. Filter de lijst op niveau (**All / Header / Line / Table / Field group**) en op status (**All / Active / Inactive**), of doorzoek hem. Elke kaart toont ook wie de regel het laatst heeft gewijzigd en wanneer. De schakelaar wordt direct opgeslagen.

De werkbalk heeft de knoppen **Import** en **Export**. Export schrijft de regels van het documenttype naar een bestand; Import leest zo'n bestand in voor hetzelfde of een ander documenttype of een andere organisatie. Het menu **⋮** van een regel biedt ook **Export** voor die ene regel. Controleer geïmporteerde regels met **Testregel** voordat u erop vertrouwt.

### Systeemstandaard-, Customized- en Custom-regels

| Bron               | Wat het is                                                           | Wat u kunt doen                                                                                                                                                                                                 |
| ------------------ | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **System default** | Een regel die met DocBits wordt meegeleverd voor alle organisaties.  | Kan niet rechtstreeks worden bewerkt — de builder toont "This is a system default rule and cannot be edited." Klik op **Customize** om uw eigen bewerkbare kopie te maken, of schakel de regel uit om hem voor uw organisatie te stoppen. |
| **Customized**     | Een systeemstandaard die uw organisatie heeft gewijzigd of uitgeschakeld. | Bewerk hem zoals uw eigen regel. **Reset to Default** verwijdert uw kopie en brengt het origineel terug.                                                                                                   |
| **Custom**         | Een regel die uw organisatie heeft aangemaakt.                      | Bewerken, **Duplicate**, **Delete**.                                                                                                                                                                            |

Wijzigingen aan systeemstandaarden hebben nooit invloed op andere organisaties.

### Catalogus van systeemstandaardregels

DocBits levert deze systeemstandaardregels mee voor het documenttype Invoice (verscheidene zijn ook beschikbaar voor andere documenttypen zoals creditnota's). Schakel in wat u nodig hebt; Active betekent dat de regel draait zonder dat u iets hoeft te doen.

| Regelsleutel | Controleert | Standaardstatus |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Totaalbedrag = nettobedrag + btw-bedrag (tolerantie 0.05 / 0.10; overgeslagen voor elektronische documenten) | **Active** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Regeltotaal = hoeveelheid × eenheidsprijs, met de kortingsvarianten | Inactive |
| `lines_sum_matches_net` | Regels tellen op tot het nettobedrag (Warning) | Inactive |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | Formaat van het Duitse btw-nummer, SEPA-IBAN-formaat, toegestane Duitse btw-tarieven | Inactive |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Plausibiliteit van datums | Inactive |
| `line_quantity_positive` | Hoeveelheid groter dan nul op regels | Inactive |

## Een regel aanmaken

Klik op **Nieuwe regel**. De builder heeft drie stappen. **Testregel** en **Opslaan** staan rechtsboven. **Opslaan** slaat de regel op en activeert hem meteen; zet hem in de lijst uit als hij nog niet moet draaien.

### Stap 1 — Naam en bereik

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207-nl.png" alt="Eerste stap van een nieuwe validatieregel voor een koptekstveld"><figcaption><p>Kies het regelniveau en de ernst. Het niveau bepaalt welke waarden de regel kan lezen en waar de melding verschijnt.</p></figcaption></figure>

| Instelling                         | Wat het doet                                                                                                                                                                      |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Regelniveau**                     | Waar de regel naar kijkt en waar de fout wordt getoond — zie [Regelniveaus](custom-validation-rules.md#regelniveaus).                                                             |
| **Ernst**                       | **Fout** markeert het veld als ongeldig en blokkeert de validatie totdat de waarde is gecorrigeerd. **Waarschuwing** houdt het document ook tegen, maar de gebruiker kan het op het validatiescherm met **Acknowledge** vrijgeven zonder de waarde te wijzigen. |
| **Rule Name**                      | Wordt getoond in de lijst, in de logboeken en aan beheerders. Laat de naam de regel beschrijven ("Btw-nummer leverancier verplicht voor Duitse facturen").                      |
| **Rule key**                       | Een technische sleutel die uit de naam wordt gegenereerd. Hij blijft gelijk wanneer u de regel later hernoemt. Klik op het potlood om vóór de eerste keer opslaan een eigen sleutel te kiezen; daarna staat hij vast. |
| **Description**                    | Optionele toelichting voor andere beheerders.                                                                                                                                     |
| **Table name**                     | _Alleen bij Table line._ De tabel waarvan de rijen worden gecontroleerd, bijvoorbeeld `INVOICE_TABLE`.                                                                            |
| **Attach error to field / column** | Het veld (of, bij Table line-regels, de kolom) dat de fout op het validatiescherm toont.                                                                                         |
| **Log execution**                  | Schrijft per evaluatie één logvermelding, inclusief waarom de regel wel of niet van toepassing was. Zie [Uitvoeringslogboeken van regels](rule-execution-logs.md).                 |

#### Regelniveaus

| Niveau             | Wordt uitgevoerd                                | Fout wordt getoond op       | Kan lezen                                                                        | Typische regel                                      |
| ------------------ | ----------------------------------------------- | --------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------- |
| **Koptekstveld**   | eenmaal per document                            | een headerveld              | `header.*`, `doc.*`                                                              | "Het btw-nummer van de leverancier is verplicht voor Duitse facturen" |
| **Tabellijn**     | eenmaal voor elke rij van de geselecteerde tabel | de cel van de mislukte rij | `row.*` (de huidige rij), `header.*`, `doc.*`                                    | "De hoeveelheid moet groter zijn dan nul"            |
| **Hele tabel**    | eenmaal per document, waarbij alle rijen samen worden bekeken | een headerveld | totalen over de rijen (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | "De nettobedragen van de regels moeten optellen tot het nettobedrag" |
| **Veldgroep**    | eenmaal voor elke instantie van een veldgroep   | de instantie van de veldgroep | de velden van de groep (`group.*`), `header.*`, `doc.*`                          | een controle die geldt voor elke instantie van een herhaalde veldgroep |

Regels voor **Hele tabel** bieden alleen de controle **Formule**; de andere controles zijn op dit niveau niet beschikbaar. Voor een regel voor **Veldgroep** toont stap 1 een keuzelijst **Veldgroep** (de regel wordt in de lijst getoond met de badge *Field group · naam*).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207-nl.png" alt="Regelniveau Veldgroep met een lege keuzelijst voor de veldgroep"><figcaption><p>De lijst blijft leeg als geen enkele lay-out van dit documenttype een herhaalbare veldgroep bevat.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207-nl.png" alt="Validatieregel voor de kolom QUANTITY van een factuurtabel"><figcaption><p>Selecteer de tabel en vervolgens de kolom waarin de foutmelding moet verschijnen. Hier is dat de kolom voor de hoeveelheid.</p></figcaption></figure>

### Stap 2 — Van toepassing wanneer <a id="stap-2-applies-when"></a>

Bepaal of de regel voor elk document wordt uitgevoerd of alleen voor sommige. Laat het veld leeg om elk document te controleren. Voeg anders voorwaarderegels toe — bijvoorbeeld "Document Origin is Deutsch" en "Total Amount greater than 250" — en combineer ze met **All** / **ANY** en geneste groepen.

<figure><img src="../../../../.gitbook/assets/applies-when-nested-example.png" alt="An Applies when condition"><figcaption><p>De controle wordt alleen uitgevoerd voor Duitse documenten boven 250 met EUR of zonder valuta</p></figcaption></figure>

Voor regels op tabelregels kan de voorwaarde ook de kolommen van de huidige rij gebruiken, en hij wordt **rij voor rij** geëvalueerd: rijen die niet overeenkomen worden eenvoudigweg niet gecontroleerd.

<figure><img src="../../../../.gitbook/assets/applies-when-row-condition.png" alt="A row condition"><figcaption><p>Alleen artikelregels (rijen met een artikelnummer) worden gecontroleerd</p></figcaption></figure>

Voorwaarden worden uitgebreid uitgelegd — elk veld, elke operator en elke vergelijkingsregel, met veel voorbeelden — op [Regelvoorwaarden (Applies when)](rule-conditions-applies-when.md). Een voorwaarde op de header of de hele tabel kan ook naar de tekst op het document zelf kijken (**Document text**-velden zoals _Document Content_ en _First Page Content_, gemarkeerd als **Slower**) — zie [Documenttekst](rule-conditions-applies-when.md#document-text-doc).

### Stap 3 — Controle: wat moet waar zijn

Kies één controle. De instellingen onder de kaarten veranderen met de controle die u kiest.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207-nl.png" alt="Zeven soorten controles met Vereist geselecteerd"><figcaption><p>Kies Vereist om te controleren of het veld een waarde bevat. Hiervoor hoeft u geen extra opties in te stellen.</p></figcaption></figure>

#### Vereist — veld moet een waarde hebben <a id="required-veld-moet-een-waarde-hebben"></a>

Mislukt wanneer het veld leeg is (ontbreekt of bevat alleen spaties). Geen verdere instellingen.

Gebruik het samen met **Applies when** om een veld **voorwaardelijk** verplicht te maken. Een veld dat altijd gevuld moet zijn, configureert u beter als verplicht veld in de veldinstellingen.

> _Btw-nummer leverancier is verplicht_ — applies when _Document Origin is Deutsch_ en _Total Amount greater than 250_.

#### Formule — bedragen moeten optellen <a id="formula-bedragen-moeten-optellen"></a>

Een rekenkundige vergelijking. De expressie bevat precies **één** vergelijking (`==`, `!=`, `>`, `>=`, `<`, `<=`); beide zijden mogen `+ - * /`, getallen, haakjes en veldverwijzingen gebruiken.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207-nl.png" alt="Formule die de som van de nettobedragen vergelijkt met het nettobedrag in de koptekst"><figcaption><p>De tolerantie is hier 0,05. Bij een grotere afwijking toont de foutmelding het berekende bedrag op de plaats van {actual} en het verwachte bedrag op de plaats van {expected}.</p></figcaption></figure>

* Klik op de chips onder de expressie om functies en veldvoorvoegsels in te voegen: `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. Terwijl u een veldnaam typt, opent zich een lijst met passende velden.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` werken over alle rijen en zijn alleen beschikbaar op het niveau **Hele tabel**. `count()` telt de rijen waarin de kolom gevuld is.
* `default(header.discount, 0)` gebruikt `0` wanneer het veld leeg is; `coalesce(header.a, header.b, 0)` gebruikt de eerste gevulde waarde.
* **Tolerantie**: bij `==` en `!=` gelden verschillen tot dit bedrag als gelijk. Gebruik `0.01` of `0.05` om afrondingen op te vangen. Het heeft geen effect op `<`, `>`, `<=` en `>=`.
* Lege of onleesbare bedragen tellen als `0`. Een deling door nul slaat de regel over in plaats van een fout te veroorzaken.
* In de foutmelding wordt `{actual}` vervangen door het resultaat van de linkerzijde en `{expected}` door het resultaat van de rechterzijde.

Voorbeelden:

| Doel                                       | Niveau       | Expressie                                                                  | Tolerantie |
| ------------------------------------------ | ------------ | -------------------------------------------------------------------------- | ---------- |
| Headertotalen zijn consistent              | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01       |
| Regels tellen op tot het nettobedrag       | Whole table  | `sum(row.NET_AMOUNT) == header.total_net_amount`                           | 0.05       |
| Regelbedrag = hoeveelheid × eenheidsprijs  | Table line   | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`                          | 0.01       |
| Btw niet hoger dan 19 % van het nettobedrag | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19`                | –          |
| Minstens één regel                         | Whole table  | `count(row.ITEM_NUMBER) >= 1`                                              | 0          |

#### Patroon — formaat / regex controleren <a id="pattern-formaat-regex-controleren"></a>

De waarde moet overeenkomen met een **reguliere expressie**. De expressie zoekt in de waarde, dus veranker haar met `^` (begin) en `$` (einde) wanneer de hele waarde moet overeenkomen. Vink **Case-insensitive match** aan als hoofdletters er niet toe doen.

| Formaat                                             | Reguliere expressie              |
| --------------------------------------------------- | -------------------------------- |
| `INV-` gevolgd door zes cijfers                     | `^INV-\d{6}$`                    |
| Duits btw-nummer                                    | `^DE\d{9}$`                      |
| Inkooporder die met 45 begint en 10 cijfers lang is | `^45\d{8}$`                      |
| Alleen cijfers                                      | `^\d+$`                          |
| IBAN (grove controle)                               | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

#### Bereik — tussen minimum en maximum <a id="range-tussen-minimum-en-maximum"></a>

De waarde moet een getal zijn tussen **Minimum** en **Maximum** (beide inbegrepen). Vul er één of beide in. Een waarde die geen getal is, mislukt. Opgemaakte bedragen zoals `1.234,56` worden begrepen.

De grenzen zelf voert u in als gewone getallen: een optioneel teken en cijfers, waarbij een komma als decimaalteken wordt geaccepteerd (`0,5`). Duizendscheidingstekens, exponenten en woorden worden bij het opslaan geweigerd, met de melding dat de grens geen getal is. Vul minstens één grens in, want een bereik zonder minimum en maximum wordt niet opgeslagen, en houd het minimum gelijk aan of lager dan het maximum.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207-nl.png" alt="Bereik voor de hoeveelheid met een minimum van 0,01 en zonder maximum"><figcaption><p>DocBits controleert elke rij. Een hoeveelheid onder 0,01 levert een foutmelding op.</p></figcaption></figure>

#### Vergelijk velden — bijv. vervaldatum ≥ factuurdatum <a id="compare-fields-bijv.-vervaldatum-factuurdatum"></a>

Vergelijkt de waarde van een veld met een ander veld, met **vandaag** of met een vaste waarde, met _gelijk aan_, _niet gelijk aan_, _groter dan_, _kleiner dan_, _op of na (≥)_ of _op of vóór (≤)_. Getallen worden als getallen vergeleken en datums als datums.

* Vervaldatum **op of na (≥)** Factuurdatum
* Invoice Date **op of vóór (≤)** vandaag — geen facturen met een datum in de toekomst
* Discount **kleiner dan** 100

#### Toegestane waarden — uit een vaste lijst <a id="allowed-values-uit-een-vaste-lijst"></a>

De waarde moet een van de door u getypte waarden zijn, **één waarde per regel**. Optioneel hoofdletterongevoelig. Geschikt voor korte, stabiele lijsten (`EUR`, `CHF`, `USD`).

#### Lijst met waarden — uit een benoemde LOV <a id="list-of-values-uit-een-benoemde-lov"></a>

Zoals _Toegestane waarden_, maar de waarden komen uit een gedeelde **Lijst met waarden** die u beheert onder **Instellingen → Documentverwerking → Lijst met waarden**. Kies de lijst in plaats van haar opnieuw te typen; wanneer de lijst verandert, gebruikt de regel de nieuwe waarden (na een korte cachevertraging). Alleen de waarden van de lijstitems tellen, niet hun labels.

{% hint style="info" %}
Behalve **Vereist** **slaagt elke controle wanneer de waarde leeg is**. Een Pattern-regel op de inkooporder klaagt niet over facturen zonder inkooporder. Als een lege waarde ook een probleem is, voeg dan een Required-regel toe of beperk de regel met _Applies when … is not empty_.
{% endhint %}

#### Foutmelding en foutcode <a id="error-message-and-error-code"></a>

* **Error message shown to the processing user** — de tekst op het validatiescherm. Zeg wat er mis is **en** wat te doen: "Btw-nummer leverancier ontbreekt. Duitse facturen boven 250 EUR moeten het vermelden."
* **Error code** — een korte technische code, bijvoorbeeld `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. Hij verschijnt in exports en logboeken en laat u fouten groeperen.

#### Wanneer opslaan een veld overslaat

Een validatieregel heeft een positie op de documentpagina nodig. Als een veld een waarde heeft maar geen positie op de pagina, kan er geen regel aan worden gekoppeld — en bij opslaan wordt dan geen gewone succesmelding gegeven: DocBits noemt elk overgeslagen veld en meldt dat de regel daarvoor niet is opgeslagen.

Geef het veld een positie in de sjabloon of in de mapping en sla de regel dan opnieuw op.

## Regel testen <a id="test-rule"></a>

Klik op **Testregel** om de huidige versie van de regel — opgeslagen of niet — uit te voeren op een document. Voer een **Document ID** in, of schakel over naar **By Document JSON** en plak geëxtraheerde gegevens. **Nothing is saved**, en het document wordt niet gewijzigd.

Het resultaat is een van drie uitkomsten:

| Uitkomst                             | Betekenis                                                                                                            |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------- |
| **Rule failed — error raised**       | De voorwaarde kwam overeen en de controle mislukte. Het bericht wordt precies getoond zoals de gebruiker het zou zien. |
| **Rule passed**                      | De voorwaarde kwam overeen en de controle slaagde. Table line-regels tonen het resultaat per rij ("4 of 4 checked rows passed"). |
| **Rule skipped — scope not matched** | De voorwaarde _Applies when_ was onwaar voor dit document, dus er is niets gecontroleerd en er is geen fout gemeld.  |

<figure><img src="../../../../.gitbook/assets/validation-rule-test-failed-20261207.png" alt="Test rule dialog showing Rule failed with the configured error message"><figcaption><p>Het testdocument heeft geen inkoopordernummer: de regel mislukt en toont het geconfigureerde bericht.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped-20261207.png" alt="Test rule dialog showing Rule skipped, scope not matched"><figcaption><p>De voorwaarde Applies when komt niet overeen met het testdocument, dus wordt de regel overgeslagen en wordt er geen fout gemeld.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test rule: per-row results"><figcaption><p>Een Table line-regel rapporteert elke gecontroleerde rij</p></figcaption></figure>

Test elke nieuwe regel op minstens één document dat moet mislukken, één dat moet slagen en één dat moet worden overgeslagen.

## Wanneer regels worden uitgevoerd

* **During processing**, samen met de andere validaties, na extractie en transformatieregels.
* **On every save** van het document op het validatiescherm.
* **After a rule change** worden bestaande documenten **niet** allemaal tegelijk opnieuw gecontroleerd. Elk document wordt met de nieuwe regels opnieuw gecontroleerd zodra het de volgende keer wordt opgeslagen of opnieuw wordt verwerkt. Documenten die al zijn geëxporteerd worden niet beïnvloed.
* Regels met de ernst Error worden vóór regels met de ernst Warning uitgevoerd; binnen elke groep ligt de volgorde vast via de regelsleutel. Er is geen prioriteitsinstelling. Een veld toont **één** fout: als twee regels op hetzelfde veld mislukken, wint de eerste; latere regels overschrijven die niet.
* Waarschuwingen worden afzonderlijk verzameld en verbergen nooit een fout: een veld dat ook op een harde regel mislukt, toont alleen de fout, en daar valt niets te bevestigen.
* Als een regel niet kan worden geëvalueerd — bijvoorbeeld door een deling door nul in een formule — wordt hij overgeslagen. Een kapotte regel markeert een document nooit per ongeluk als ongeldig.

## Een waarschuwing bevestigen op het validatiescherm

Een mislukte regel met de ernst **Waarschuwing** houdt het document op dezelfde manier tegen als een fout: totdat het veld is bevestigd, kan het document niet worden gevalideerd. Het verschil is wat de gebruiker moet doen.

Op het validatiescherm verschijnt het bericht van de regel onder het veld, samen met de knop **Acknowledge**. Eén klik bevestigt alle waarschuwingen op dat veld zonder de waarde te wijzigen. Het bericht wordt dan vervangen door de melding **Acknowledged. Changing the value asks again.**

De bevestiging hoort bij de waarde waarvoor zij is gegeven. Wijzigt de gebruiker de waarde, leest hij haar opnieuw uit of wordt het veld met een ander resultaat opnieuw gecontroleerd, dan komt de waarschuwing terug en moet zij opnieuw worden bevestigd. Een veld dat in plaats daarvan een harde fout toont, kan niet worden bevestigd — corrigeer daar de waarde.

Op een alleen-lezen document wordt de knop niet getoond; een waarschuwing moet daar worden opgelost door iemand die het veld kan bewerken.

De knop **Acknowledge** wordt aangeboden voor headervelden.

## Logs

Schakel **Log execution** in bij een regel om de uitvoeringen ervan vast te leggen. De optie staat standaard uit. Elke evaluatie verschijnt dan onder **Document Types → (document type) → Logs**, met de uitkomst (**passed**, **failed** of **skipped**), het document en het conditiespoor dat uitlegt waarom. Dezelfde pagina toont ook de logboeken van de transformatie- en layoutselectieregels.

Zoek op regelsleutel, regel-ID of document en verfijn de lijst op regeltype, uitkomst, of de regel is uitgevoerd en een datumbereik. Zie [Uitvoeringslogboeken van regels](rule-execution-logs.md) voor de filters, de kolommen, de details van een vermelding en de opmerkingen over de groei van de tabel. Zet **Log execution** weer uit wanneer u klaar bent met het analyseren van de regel.

## Recepten

Kopieer deze regels als uitgangspunt. De veld- en kolomsleutels zijn die van het standaarddocumenttype **Invoice**; pas ze aan uw documenttypen aan.

**1. Btw-nummer van de leverancier voor Duitse facturen boven 250 EUR** Header field · Error · koppelen aan _Supplier Tax ID_ · Applies when **All**: _Document Origin_ is _Deutsch_, _Total Amount_ groter dan _250_ · Controle **Vereist** · Bericht "Btw-nummer leverancier ontbreekt. Duitse facturen boven 250 EUR moeten het vermelden." · Code `REQUIRED_CONDITIONAL`.

**2. Headertotalen tellen op** (een strengere variant van de actieve systeemstandaard `totals_sum_check_*`) Header field · Error · koppelen aan _Total Amount_ · altijd · **Formule** `header.total_amount == header.total_net_amount + header.total_tax_amount`, tolerantie `0.01` · Bericht "Totaal {actual} is niet gelijk aan netto plus btw ({expected})."

**3. Regels tellen op tot het nettobedrag** (vergelijkbaar met de inactieve systeemstandaard `lines_sum_matches_net`) Whole table · Error · koppelen aan _Total Net Amount_ · altijd · **Formule** `sum(row.NET_AMOUNT) == header.total_net_amount`, tolerantie `0.05` · Bericht "De nettobedragen van de regels tellen op tot {actual}, maar het nettobedrag van de factuur is {expected}." · Code `LINES_HEADER_MISMATCH`.

**4. Hoeveelheid moet positief zijn op artikelregels** Table line · Error · tabel `INVOICE_TABLE`, kolom `QUANTITY` · Applies when _row.ITEM\_NUMBER_ niet leeg is · **Bereik** minimum `0.01` · Code `OUT_OF_RANGE`.

**5. Regelbedrag = hoeveelheid × eenheidsprijs** Table line · Warning · kolom `NET_AMOUNT` · altijd · **Formule** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, tolerantie `0.01`.

**6. Factuurnummerformaat van één leverancier** Header field · Error · _Invoice Number_ · Applies when _Supplier ID_ is _20723_ · **Patroon** `^INV-\d{6}$`.

**7. Vervaldatum niet vóór factuurdatum** Header field · Error · _Due Date_ · altijd · **Vergelijk velden** Due Date _op of na (≥)_ Invoice Date · Code `DATE_ORDER`.

**8. Geen facturen met een datum in de toekomst** Header field · Error · _Invoice Date_ · altijd · **Vergelijk velden** Invoice Date _op of vóór (≤)_ vandaag.

**9. Alleen goedgekeurde valuta's (bevestigen in plaats van corrigeren)** Header field · **Waarschuwing** · _Currency_ · altijd · **Lijst met waarden** _approved\_currencies_ · Code `VALUE_NOT_ALLOWED`. De gebruiker moet de waarschuwing bevestigen voordat het document kan worden gevalideerd.

**10. Inkooporder verplicht boven 5,000** Header field · Error · _Purchase Order_ · Applies when _Total Amount_ groter dan _5000_ · **Vereist**.

## Aanbevolen werkwijzen

* **Begin als waarschuwing.** Omdat opslaan een regel direct activeert, kiest u voor een nieuwe regel de ernst **Waarschuwing**, volgt u haar een paar dagen (Test rule, logboeken) en zet haar daarna om naar **Fout**. Gebruikers hoeven de waarde niet te corrigeren, maar worden tegengehouden totdat ze elke treffer hebben bevestigd.
* **Eén regel, één bericht.** Meerdere kleine regels met duidelijke berichten zijn gemakkelijker te begrijpen dan één grote formule.
* **Gebruik Applies when in plaats van kopieën.** Eén regel met een voorwaarde is beter dan vijf kopieën voor vijf leveranciers.
* **Wees tolerant met geld.** Geef bedragformules altijd een tolerantie.
* **Noem regels naar de bedrijfsregel**, niet naar de techniek ("Vervaldatum niet vóór factuurdatum", niet "Vergelijkingsregel 3").
* **Schakel Log execution uit** wanneer een regel goed werkt; hij schrijft bij elke keer opslaan een vermelding.

## Probleemoplossing

| Symptoom                                    | Wat te controleren                                                                                                                                  |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| De regel meldt nooit een fout              | Is de functie ingeschakeld voor het documenttype en is de regel **Active**? Voer **Testregel** uit op het document: "skipped" betekent dat _Applies when_ onwaar was. |
| Een leeg veld wordt niet gemeld             | Alleen **Vereist** meldt lege waarden. Voeg een Required-regel toe.                                                                               |
| De controles op regelbedragen draaien niet | De systeemstandaarden `line_total_math*` zijn standaard inactief. Activeer degene die past, of maak een Formula-regel (recept 5). De totaalcontrole is een actieve systeemstandaard. |
| Een gewijzigde regel heeft geen effect op een document | Documenten worden bij hun volgende keer opslaan opnieuw gecontroleerd. Sla het document op of verwerk het opnieuw.                      |
| Een Pattern komt overeen met waarden die dat niet zouden moeten | Patronen zoeken binnen de waarde. Veranker met `^` en `$`.                                                                             |
| Van twee fouten wordt er maar één op een veld getoond | Een veld toont alleen de eerste mislukte regel (fouten vóór waarschuwingen). Koppel een van de regels aan een ander veld of voeg ze samen tot één regel. |
| Tabelkolommen ontbreken in _Applies when_  | Ze zijn alleen beschikbaar op het niveau **Tabellijn**.                                                                                           |
| De systeemstandaardregel kan niet worden gewijzigd | Klik op **Customize** om uw eigen kopie te maken.                                                                                          |

## Gerelateerd

* [Regelvoorwaarden (Applies when)](rule-conditions-applies-when.md) — voorwaarden in detail
* [Transformatieregels](transformation-rules) — waarden corrigeren voordat ze worden gevalideerd
* [Lay-outselectieregels](layout-manager/layout-selection-rules.md) — de lay-out kiezen die een document gebruikt
* [Validatie en matchscore instellen](fields/setting-validation-and-match-score.md) — validatie-instellingen per veld

**Hoe maak ik het factuurnummer verplicht?** · [Velden en regels](../../../../practice/50-cases.md#set-3)
