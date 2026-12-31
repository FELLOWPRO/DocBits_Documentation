# Transformatieregels

## Van geëxtraheerde waarde naar controle in de keten

<figure><img src="../../../../../.gitbook/assets/process-transformation-en-20261103.png" alt="How transformation rules work: An extracted value becomes a specifically processed value."><figcaption><p><em>Afbeelding · Engels</em> — Een geëxtraheerde waarde wordt een specifiek bewerkte waarde. Het diagram is schematisch; de actieve instellingen van uw organisatie bepalen het werkelijke gedrag.</p></figcaption></figure>

Een transformatie wijzigt bestaande gegevens; zij voert niet opnieuw OCR uit. Zij leest een invoer, controleert de voorwaarde, voert de geconfigureerde stappen uit en schrijft het resultaat terug. Als de voorwaarde niet is vervuld, wordt de regel overgeslagen.

**Voorbeeld:** Een cel van een gegevenstabel bevat `STK`. Een waardetoewijzing die voor de leverancier geldt, schrijft `PCE`. De daaropvolgende PO matching gebruikt dan de genormaliseerde eenheidscode. Test ook een waarde die al genormaliseerd is en een waarde waarop de regel niet van toepassing zou moeten zijn.

1. **Aanleiding:** Regels lopen na de extractie en opnieuw telkens wanneer het document wordt opgeslagen met gewijzigde extractiegegevens. De optie **Also run after master data lookup** voegt een extra doorgang toe na de stamgegevenslookup en vóór de PO-matching.
2. **Volgorde:** Binnen één run worden de scopes in deze volgorde verwerkt: **Header field**- en **Field group**-regels samen (op prioriteit) → **Routing** → **Table rows** → **Table column**. Binnen een scope bepalen prioriteit en rule key de volgorde. Alle passende regels lopen, na elkaar; er is geen "eerste treffer wint" (zie [Als meerdere regels hetzelfde doel schrijven](#als-meerdere-regels-hetzelfde-doel-schrijven)).
3. **Effect:** Een regel op een gegevenstabel kan regelitems wijzigen of verwijderen. Daardoor kunnen het aantal rijen en de voorwaarden voor purchase order matching veranderen. Het vervangen van rijen die al gematcht zijn, kan een bestaande toewijzing verwijderen.
4. **Controle:** Vergelijk invoer, voorbeeld en opgeslagen resultaat. Wanneer uitvoeringslogging is ingeschakeld, toont het conditiespoor waarom een regel is toegepast of overgeslagen.

**Controleer op herhalingen:** Een regel mag zijn al voorbereide waarde niet bij elke opslag opnieuw wijzigen. Gebruik geschikte idempotente stappen, een ongewijzigde bron of de bedoelde eenmalige uitvoering. De details en voorbeelden volgen hieronder; [PO matching rules](../more-settings/purchase-order/purchase-order-matching-rules.md) leggen de verdere toewijzing uit.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules/v1/nl.mp4" %}

## Praktijkvoorbeeld

[Een OCR-fout in een PO-nummer corrigeren](correct-po-number-ocr-error.md): wijzig het betrokken voorvoegsel `060` in `06O`, behoud de overige tekens en controleer waarden die niet geraakt mogen worden.

## Overzicht

**Scope:** Een regel geldt voor een van de volgende zaken:

* een **header field** (factuurnummer, valuta, btw-nummer van de leverancier …),
* een **veldgroep**: een veld in een herhaalbare groep van de lay-out, eenmaal per exemplaar van de groep verwerkt,
* een **kolom** in elke rij van een gegevenstabel (eenheid, artikelnummer, prijsbasis …),
* de **rijen** van een gegevenstabel (ze wissen, een rij toevoegen),
* een **attribuut van het document** — momenteel de sub-organisatie waartoe het behoort (**Routing**).

Elke regel **leest** een waarde, stuurt die door een korte **pijplijn** van stappen en **schrijft** het resultaat terug. Regels lopen vóór purchase order matching; zie [Wanneer regels lopen](#wanneer-regels-lopen) voor de exacte doorgangen. Moet een regel in een vaste volgorde ten opzichte van validatie of scripts lopen, controleer dan eerst het uitvoeringslogboek.

Transformation rules vervangen het grootste deel van de kleine scripts die organisaties vroeger schreven voor "dit formulierveld altijd trimmen", "de eenheidscodes van deze leverancier toewijzen", "het voorvoegsel toevoegen dat ons ERP verwacht" of "de regels van deze leverancier samenvoegen tot één totaalregel" — met een formulier, een live voorbeeld en zonder code.

### Problemen die ze oplossen

| Vereiste                                                                                     | Regel                                                                                              |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Een leverancier drukt het factuurnummer af zonder het voorvoegsel `INV-` dat ons ERP verwacht | Header field _Invoice Number_, alleen voor die leverancier: Trim → UPPERCASE → Affix: add prefix `INV-` |
| Leveranciers sturen Duitse eenheidscodes (`STK`, `Std`), het ERP verwacht UN/ECE-codes (`PCE`, `HUR`) | Table column _UNIT_: Map values `STK → PCE`, `KG → KGM`, `Std → HUR`                               |
| Artikelnummers komen met een voorvoegsel zoals `Art.-Nr. 4711`                               | Table column _ITEM\_NUMBER_: Affix: strip prefix `Art.-Nr.`                                        |
| Btw-nummers bevatten spaties en punten                                                       | Header field _Supplier Tax ID_: Sanitise, keep alphanumeric                                        |
| Een leverancier wordt op het totaal gematcht, niet op de regels                              | Table rows: Clear all rows → Add a row with het nettobedrag                                         |
| Alle documenten van bepaalde leveranciers horen bij een sub-organisatie                     | Routing: de sub-organisatie instellen wanneer _Supplier ID is one of …_                           |
| Datums moeten in een vast formaat in een vrij tekstveld worden geschreven                   | Header field: Reformat date `%d.%m.%Y`                                                             |
| Het PO-nummer staat in het verkeerde formulierveld (bijvoorbeeld in _Invoice Number_)        | Header field _Purchase Order_: read from _Invoice Number_, alleen wanneer _Purchase Order is empty_ |
| Het PO-nummer heeft voorloopnullen of een voorvoegsel dat de purchase order niet heeft       | Header field _Purchase Order_: Trim `0` aan de linkerkant, of Affix: strip prefix                  |
| Artikelnummers verschillen van de purchase order-regels in hoofdletters, spaties of voorvoegsels | Table column _ITEM\_NUMBER_: Affix: strip prefix → Sanitise → UPPERCASE                            |

## Transformatiregels inschakelen

Transformation rules worden **per documenttype** ingeschakeld door een **organisatiebeheerder**. De schakelaar staat **standaard uit**: zolang hij voor een documenttype uit staat, loopt geen van de regels ervan, ook al bestaan er regels.

1. Ga naar **Instellingen → Documentverwerking → Documenttypen**.
2. Klik op het pictogram **settings** (tandwiel) op de workflowkaart van het documenttype.
3. Open **Transformation Rules** en zet de schakelaar aan (hij staat uit totdat u dat doet). Klik op **Manage transformation rules** om de lijst te openen.

<figure><img src="../../../../../.gitbook/assets/doc-type-rule-toggles-20261207-nl.png" alt="De regelschakelaars in de aanvullende instellingen van een documenttype: Lay-outs beheren, Aangepaste validatieregels en Transformatieregels"><figcaption><p>De schakelaar Transformatieregels in de aanvullende instellingen van een documenttype</p></figcaption></figure>

De workflowkaart van het documenttype toont nu een link **Transformation Rules** en een link **Logs** voor de uitvoeringslogs.

## De regellijst

De lijst toont alle regels van het documenttype, gesorteerd op **prioriteit** en daarna op naam. Dit is **niet** de volgorde waarin de regels lopen: wanneer een document wordt verwerkt, komt eerst de scope (zie [Wanneer regels lopen](#wanneer-regels-lopen)); de prioriteit bepaalt alleen de volgorde binnen een scope.

### Wat een regelkaart toont

* **Rangnummer en sleepgreep** links (zie [De volgorde wijzigen](#de-volgorde-wijzigen)).
* De **naam** van de regel en de samenvatting van één zin van wat hij doet.
* **Chips**: de scope (**Header**, **Table rows**, **Table column**, **Field group**, **Routing**), het aantal stappen, **once per doc** (Run only once per document), **after lookup** (Also run after master data lookup), de bron van de regel (zie hieronder), **created via assistant/MCP** (de regel is gemaakt door de Settings-assistent of via de MCP-interface, niet in de bouwer) en **Log execution** wanneer logging aan staat.
* Wie de regel wanneer heeft gewijzigd.
* Een schakelaar **Active**. Een regel uitschakelen bewaart hem maar stopt hem met lopen. Een **System default**-regel in- of uitschakelen maakt een eigen kopie ervan.
* Een menu **⋮** met **Customize** (system default-regels), **Duplicate**, **Reset to default** (aangepaste systeemregels) en **Delete**.

Boven de lijst kunt u zoeken, filteren op scope (**All**, **Header**, **Table**, **Column**, **Group**, **Routing**) en op **Active / Inactive**, en **Export**, **Import** en **New rule** gebruiken.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-list-20261207-nl.png" alt="De lijst met transformatieregels met rangnummers, scopefilters, de knoppen Exporteren en Importeren en het geopende rijmenu van een regel"><figcaption><p>De regellijst: rang, scopechips en filters bovenaan, Exporteren en Importeren in de werkbalk en het rijmenu van een regel.</p></figcaption></figure>

Regels komen uit drie bronnen, net als bij validation rules, weergegeven in drie kleuren met een legenda: **System default**-regels die met DocBits worden meegeleverd (gebruik **Customize** voor een bewerkbare kopie), **Customized** systeemregels (**Reset to default** herstelt het origineel) en **Custom** regels die u zelf hebt gemaakt.

### De volgorde wijzigen

Sleep een regelkaart aan zijn greep naar een nieuwe positie. DocBits slaat de nieuwe volgorde op als **prioriteit** van de regels (0, 1, 2 …); regels met een lager nummer lopen binnen hun scope eerder. Alleen regels waarvan de positie is veranderd, worden opgeslagen. Slepen is alleen beschikbaar zolang geen zoekopdracht of filter actief is. Verplaatst u een **System default**-regel, dan maakt DocBits eerst een eigen kopie ervan.

Gebruik de volgorde bewust wanneer twee regels hetzelfde doel schrijven (zie hieronder).

### Regels exporteren en importeren

**Export** opent een keuzelijst waarin u de te exporteren regels kiest; DocBits downloadt ze als één JSON-bestand (`transformation_rules_<documenttype>_<datum>.json`). **Import** neemt zo'n bestand aan via slepen en neerzetten of bestandsselectie. Bestaat er al een regel met dezelfde key, dan kiest u hoe het conflict wordt afgehandeld:

* **Skip**: de bestaande regel behouden en de geïmporteerde negeren.
* **Rename**: de regel onder een nieuwe key importeren naast de bestaande.

<figure><img src="../../../../../.gitbook/assets/transformation-export-picker-20261207-nl.png" alt="De exportkeuzelijst van de transformatieregels om de te exporteren regels te kiezen"><figcaption><p>De exportkeuzelijst: kies de regels die in het JSON-bestand komen.</p></figcaption></figure>

Wanneer de import klaar is, toont een resultaatlijst per regel of hij **created**, **revived**, **renamed**, **skipped** of **failed** is. Gebruik export en import om regels tussen documenttypen of omgevingen te verplaatsen. Controleer de geïmporteerde regels in de live preview voordat u erop vertrouwt.

Regels komen uit drie bronnen, net als bij validation rules: **System default**-regels die met DocBits worden meegeleverd (klik op **Customize** voor een bewerkbare kopie), **Customized** systeemregels (**Reset to Default** herstelt het origineel) en **Custom** regels die u zelf hebt gemaakt.

## Een regel aanmaken

Klik op **New rule**. De builder heeft drie stappen aan de linkerkant en een **Live preview** aan de rechterkant. Bovenaan vat hij de regel in één zin samen terwijl u hem opbouwt.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-scope-20261207-nl.png" alt="De scopekaarten van de regelbouwer: header field, table rows, table column, field group en routing"><figcaption><p>De scopekaarten van de regelbouwer, met als vijfde kaart <strong>Field group</strong>.</p></figcaption></figure>

### Stap 1 — Wat & waar

**Wat wijzigt deze regel?** — de scope:

| Scope            | Wijzigingen                                                | Doel                                                | Loopt             |
| ---------------- | ---------------------------------------------------------- | --------------------------------------------------- | ----------------- |
| **Header field** | één waarde per document                                    | een header field, bijv. _Invoice Number_            | eenmalig per document |
| **Table rows**   | hele regelitem-rijen — ze wissen of rijen toevoegen        | een gegevenstabel, bijv. `INVOICE_TABLE`            | eenmalig per document |
| **Table column** | een waarde in elke regelitem-rij                           | een gegevenstabel en een kolom, bijv. `INVOICE_TABLE` / `UNIT` | eenmalig per rij |
| **Routing**      | een attribuut van het document — momenteel de sub-organisatie | _sub-organisatie_                                  | eenmalig per document |
| **Field group** | een veld in een herhaalbare groep van de lay-out (subgroep) | een veldgroep en het veld erin; de bron kan een ander veld van dezelfde groep zijn | eenmalig per exemplaar van de groep |

Bij **Field group** kiest u ook de groep onder **Field group**; de keuzelijst is leeg wanneer geen lay-out van het documenttype een herhaalbare groep heeft. Voer daarna de **Rule Name** in (de **Rule key** wordt daarvan afgeleid), kies het **Target field** / **Table name** / **Target column** en optioneel een **Description**. **Log execution** schrijft één logboekregel per toepassing — handig terwijl u een regel afstelt.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-field-group-20261207-nl.png" alt="Stap 1 van een transformatieregel met de scope Field group en de keuzelijst Veldgroep"><figcaption><p>Stap 1 met de scope Field group: kies de groep en daarna het doelveld erin.</p></figcaption></figure>

### Stap 2 — Wanneer hij loopt

* **Always** — de regel loopt op elk document van het type.
* **Only when…** — de regel loopt alleen als een voorwaarde waar is, bijvoorbeeld _Supplier ID is HP0000278_. Voor **Table column**-regels kan de voorwaarde de kolommen van de huidige rij gebruiken en wordt rij voor rij gecontroleerd. Zie [Regelvoorwaarden (Applies when)](../rule-conditions-applies-when.md) voor alle velden, operators en voorbeelden. Een voorwaarde kan ook naar de tekst op het document zelf kijken (**Document text**-velden zoals _Document Content_ en _First Page Content_, gemarkeerd als **Slower**) — zie [Document text](../rule-conditions-applies-when.md#document-text-doc).

Twee opties bepalen hoe vaak de regel geldt:

| Optie                                             | Effect                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Run only once per document**                    | Normaal lopen regels bij elke opslag opnieuw. Met deze optie past de regel **hoogstens één keer** toe op een document en is daarna klaar met dat document. Een doorgang waarin de voorwaarden niet kloppen, telt niet, dus de regel kan bij een latere opslag alsnog toegepast worden. Nodig voor stappen die de waarde bij elke opslag opnieuw zouden wijzigen (zie [Idempotentie](.#eenmalig-lopen-en-idempotentie)) en voor gegevenstabelregels die de regels niet opnieuw mogen opbouwen. |
| **Also run after master data lookup** | Voert de regel uit in een extra doorgang nadat de lookupgegevens (bijvoorbeeld stamgegevens van leveranciers) zijn ingevuld, en vóór purchase order matching. Gebruik dit wanneer de regel een waarde nodig heeft die een lookup levert. De regel loopt ook op de gebruikelijke fasen. Een eenmalige regel met deze optie wordt tijdens de doorgang na de extractie tegengehouden; als de lookup wordt overgeslagen, kan een latere doorgang hem alsnog toepassen. |

### Stap 3 — De pijplijn

<figure><img src="../../../../../.gitbook/assets/s150-transformation-rule-pipeline.png" alt="Processing steps of a transformation rule in the English editor."><figcaption><p>Verwerkingsstappen van een transformatieregel in de Engelse editor.</p></figcaption></figure>

* **Read from** — **het formulierveld (of de kolom) zelf**, of **een ander formulierveld**. Lezen uit een ander formulierveld laat u een formulierveld vullen vanuit een ander, bijvoorbeeld het purchase order-nummer overnemen uit een vrij tekstveld.
* **Steps** — de waarde gaat **van boven naar beneden** door de stappen; de uitvoer van de ene stap is de invoer van de volgende. Voeg stappen toe met **+ Add a step**, herschik ze met de pijlen, verwijder ze met **✕**. Elke stap toont rechts de tussenwaarde van het voorbeeld.
* **Write to** — het doel uit stap 1. DocBits schrijft de opgeslagen waarde en vernieuwt daarna automatisch de weergegeven waarde.

### De stappen

In de voorbeelden hieronder markeert `·` één spatie, zodat voorloop-, volg- en herhaalde spaties zichtbaar blijven. Voer in DocBits een echte spatie in, niet het teken `·`.

<figure><img src="../../../../../.gitbook/assets/transformation-step-menu-20261207-nl.png" alt="The step menu"><figcaption><p>Alle stappen, gegroepeerd naar doel</p></figcaption></figure>

| Stap               | Instellingen                                                                              | Voorbeeld invoer → uitvoer                                                                 |
| ------------------ | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| **Change case**    | UPPERCASE, lowercase, Title Case, Capitalise first                                        | `inv-4711` → `INV-4711`                                                                    |
| **Trim**           | side (both, left, right); tekens (leeg = witruimte)                                      | `··4711·` → `4711`; met tekens `0` en side left: `004711` → `4711`                        |
| **Pad**            | length, fill character, side                                                                   | lengte 10, `0`, left: `4711` → `0000004711`                                                |
| **Truncate**       | maximale lengte                                                                           | 10: `ABCDEFGHIJKL` → `ABCDEFGHIJ`                                                          |
| **Affix**          | add prefix, add suffix, strip prefix, strip suffix; tekst                                 | add prefix `INV-`: `4711` → `INV-4711`; strip prefix `Art.-Nr.` : `Art.-Nr. 4711` → `4711` |
| **Sanitise**       | alleen behouden (alphanumeric, letters, digits, alphanumeric + space) of opgegeven tekens verwijderen | keep alphanumeric: `DE 123.456.789` → `DE123456789`                                        |
| **Take a slice**   | start, lengte of einde                                                                    | start 0, lengte 4: `2026-09-29` → `2026`                                                   |
| **Extract**        | patroon, capture group                                                                    | patroon `PO[- ]?(\d+)`, group 1: `Order PO-45001234` → `45001234`                          |
| **Find & replace** | patroon, replace with, aantal (0 = alles)                                                 | patroon `\s+`, vervangen door één spatie: `ACME····GmbH` → `ACME·GmbH`                     |
| **Map values**     | toewijzingen (van → naar), waarde als niets matcht (leeg = invoer behouden), ignore case  | `STK → PCE`: `stk` → `PCE`                                                                 |
| **Reformat date**  | uitvoerpatroon (`%d.%m.%Y`, `%m/%d/%Y`, `%Y-%m-%d`, `%d %b %Y`)                            | `%d.%m.%Y`: `2026-09-29` → `29.09.2026`                                                    |
| **Format number**  | locale (de\_DE, en\_US, en\_GB, fr\_FR), min. en max. decimalen                            | de\_DE, 2 decimals: `1234.5` → `1234,50`                                                  |
| **Fix value**      | de waarde                                                                                 | schrijft altijd de waarde, ongeacht wat het formulierveld bevatte                          |
| **Clear**          | –                                                                                         | maakt het formulierveld leeg                                                               |

**Capitalise first** maakt van `hELLO wORLD` `Hello world`; **Title Case** maakt er `Hello World` van. Beide modi zetten de overige letters om naar kleine letters.

**Table rows**-regels gebruiken twee andere stappen, die op rijen werken in plaats van op waarden:

| Stap               | Effect                                                                                                                                                                                          |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Clear all rows** | verwijdert elke geëxtraheerde rij. Rijen die een latere stap toevoegt, blijven bestaan.                                                                                                         |
| **Add a row**      | voegt één rij toe **na de laatste rij** of **vóór de eerste rij**. Kies per kolom **Value** (een vaste waarde) of **Field** (de waarde van een header field). Kolommen die u weglaat, blijven leeg. |

{% hint style="info" %}
**Reformat date** verwacht de datum zoals DocBits die intern opslaat (`YYYY-MM-DD`). Pas hem toe op het formulierveld zelf, niet op een tekst die al een geformatteerde datum bevat.
{% endhint %}

### Live voorbeeld

Het live voorbeeld voert de regel uit op een voorbeeld terwijl u hem opbouwt:

* **Sample input** — typ een waarde zoals die uit het document zou komen. Voer voor gegevenstabelregels het aantal geëxtraheerde rijen in (**Sample table**) en waarden voor de formuliervelden die nieuwe rijen lezen (**Row source values**).
* **Condition values** — typ voor regels met een voorwaarde de waarden van de voorwaardenvelden. Het voorbeeld toont **Conditions match — rule runs** of **Conditions do not match — rule is skipped**.
* Daaronder ziet u de waarde na **elke stap** en het uiteindelijke resultaat dat zou worden geschreven ("invoice\_id → INV-230620-03A", of "unchanged").

**Spaties in voorbeeldwaarden:** `·` hieronder staat voor één gewone spatie. De markeringen maken de invoer leesbaar; voer in **Sample input** echte spaties in.

| Stap                                 | Voorbeeldinvoer (spaties als `·`)  | Resultaat   |
| ------------------------------------ | ---------------------------------- | ----------- |
| Trim, both sides                     | `··4711·`                          | `4711`      |
| Find & replace: `\s+` with one space | `ACME····GmbH`                     | `ACME·GmbH` |

Trim verwijdert witruimte aan de uiteinden; het voegt spaties tussen woorden niet samen. Voer voor Find & replace één echte spatie in bij **Replace with**.

Er wordt niets opgeslagen terwijl u het voorbeeld gebruikt. Klik op **Save** om de regel te bewaren.

## Voorbeelden

### Het factuurnummer van een leverancier opschonen

Header field **Invoice Number** · alleen wanneer _Supplier ID is HP0000278_ · Trim → Change case UPPERCASE → Affix add prefix `INV-`. Voorbeeld `··230620-03a·` → `INV-230620-03A` (`·` = één spatie). Zie de schermafbeelding van de pijplijn hierboven.

### Eenheidscodes toewijzen

Table column **INVOICE\_TABLE / UNIT** · altijd · Trim → Map values `STK → PCE`, `KG → KGM`, `Std → HUR`, **Ignore case when matching** aan, waarde bij geen match leeg (invoer behouden).

<figure><img src="../../../../../.gitbook/assets/s150-transformation-column-value-map.png" alt="Value mapping for a table column in the transformation editor."><figcaption><p>Waardetoewijzing voor een kolom van een gegevenstabel in de transformatie-editor.</p></figcaption></figure>

### Eén totaalregel voor een leverancier die op het totaal wordt gematcht

Table rows **INVOICE\_TABLE** · alleen wanneer _Supplier ID is HP0000278_ · Clear all rows → Add a row with `POSITION` = value `001`, `QUANTITY` = value `1`, `NET_AMOUNT` = field _Total Net Amount_.

<figure><img src="../../../../../.gitbook/assets/s150-transformation-add-row-columns.png" alt="Unsaved transformation step to add a table row."><figcaption><p>Niet-opgeslagen transformatiestap om een rij aan een gegevenstabel toe te voegen.</p></figcaption></figure>

Volgorde is belangrijk: **Clear all rows** moet **vóór** **Add a row** komen. De builder waarschuwt u als dat niet zo is ("Clear all rows runs after Add a row …"), en hij waarschuwt ook als een stap **Add a row** niet wordt voorafgegaan door **Clear all rows**, omdat de regel dan bij elke opslag nog een kopie van de rij zou toevoegen. Combineer deze regel met een purchase order matching-regel op het totaal die actief is voor documenten met één regel.

### De purchase order vullen vanuit het formulierveld voor het factuurnummer

Header field **Purchase Order** · alleen wanneer _Purchase Order is empty_ · **Read from** _Invoice Number_ → Trim → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-po-from-invoice-number.png" alt="The rule builder for the rule that fills Purchase Order from Invoice Number, with the live preview"><figcaption><p>De regel en zijn live voorbeeld: <code>po-4711</code> wordt <code>PO-4711</code> in <code>purchase_order</code>. Voorbeeldregel op een testdocumenttype.</p></figcaption></figure>

Sommige leveranciers drukken het ordernummer af waar de extractie het factuurnummer verwacht. Dan staat in **Invoice Number** het PO-nummer en is **Purchase Order** leeg, en vindt de purchase order matcher niets om te matchen. Deze regel kopieert de waarde voordat het matchen begint. Een document met precies dit probleem kan van _not matched_ naar _fully matched_ gaan zodra het met de regel wordt opgeslagen. De regel loopt alleen zolang **Purchase Order** leeg is, dus hij overschrijft nooit een nummer dat correct is geëxtraheerd.

### Artikelnummers vergelijkbaar maken voor purchase order matching

Table column **INVOICE\_TABLE / ITEM\_NUMBER** · altijd · Affix: strip prefix `Art.-Nr.` → Sanitise: keep alphanumeric → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-item-number-compare.png" alt="The rule builder for the item number rule with the live preview"><figcaption><p>Het live voorbeeld toont elke stap: <code>Art.-Nr. ab-12/3</code> wordt <code>AB123</code></p></figcaption></figure>

Als de factuur `Art.-Nr. ab-12/3` schrijft en de purchase order `AB123` heeft, matchen de regels niet. De regel brengt de factuurwaarde in de vorm van de purchase order. Controleer de vorm die uw purchase orders gebruiken en pas de stappen aan.

### Meer voorbeelden

| Doel                                             | Scope                                            | Voorwaarde                                | Stappen                                                 |
| ------------------------------------------------ | ------------------------------------------------ | ----------------------------------------- | ------------------------------------------------------- |
| Spaties en punten uit het btw-nummer verwijderen | Header _Supplier Tax ID_                         | altijd                                    | Sanitise: keep alphanumeric                             |
| Het artikelvoorvoegsel verwijderen               | Column _ITEM\_NUMBER_                            | altijd                                    | Affix: strip prefix `Art.-Nr.`                          |
| Leveranciersnummers van 10 cijfers               | Header _Supplier ID_                             | altijd                                    | Trim → Pad length 10 with `0`, left                      |
| Het PO-nummer uit een referentietekst halen      | Header _Purchase Order_, read from another field | alleen wanneer _Purchase Order is empty_  | Extract `PO[- ]?(\d+)`, group 1                         |
| Altijd één valuta voor een leverancier gebruiken | Header _Currency_                                | alleen wanneer _Supplier ID is 10040_     | Fix value `CHF`                                         |
| Een verkeerd geëxtraheerde waarde verwijderen    | Header _Discount Term_                           | alleen wanneer _Supplier ID is 20723_     | Clear                                                   |
| Prijsbasis per eenheid                           | Column _UNIT\_PRICE\_PER_                        | alleen wanneer _row.UNIT\_PRICE\_PER is empty_ | Fix value `1`                                       |
| Leveranciers naar een sub-organisatie routeren   | Routing                                          | _Supplier ID is one of_ `10040, 10041`    | een vaste sub-organisatie toewijzen                     |
| Voorloopnullen uit het PO-nummer verwijderen     | Header _Purchase Order_                          | altijd                                    | Trim characters `0`, side left                          |
| Alleen de cijfers van het PO-nummer behouden     | Header _Purchase Order_                          | altijd                                    | Sanitise: keep digits only (`PO-45001234` → `45001234`) |
| Een te lange PO-referentie afkappen               | Header _Purchase Order_                          | alleen wanneer _Supplier ID is 20723_     | Truncate to 10 characters                               |
| Het voorvoegsel toevoegen dat uw ERP van het PO-nummer verwacht | Header _Purchase Order_            | alleen wanneer _Supplier ID is 10040_     | Affix: add prefix `4500`                                |
| Bedragen schrijven zoals uw ERP ze leest         | Header _Total Amount_                            | altijd                                    | Format number, locale `de_DE`, 2 decimals               |
| Spaties binnen artikelnummers verwijderen        | Column _ITEM\_NUMBER_                            | altijd                                    | Sanitise: strip the characters (space)                  |
| Hoofdletters gebruiken voor artikelnummers       | Column _ITEM\_NUMBER_                            | altijd                                    | Change case UPPERCASE                                   |
| PO's van één vestiging naar een sub-organisatie sturen | Routing                                    | _Purchase Order starts with_ `4500`       | een vaste sub-organisatie toewijzen                     |

## Routingregels (sub-organisatie)

Een **Routing**-regel wijzigt geen formulierveld. Hij stempelt een attribuut op het document wanneer de voorwaarden kloppen — vandaag de **sub-organisatie**. Kies **Assign a fixed sub-organisation** en selecteer die uit de lijst, of **Map from a field** om waarden van een geëxtraheerd formulierveld toe te wijzen aan sub-organisaties. Het document hoort daarna bij die sub-organisatie, met haar gebruikers, rechten en instellingen. Een waarde die geen geldige sub-organisatie is, wordt nooit geschreven.

## Wanneer regels lopen

* **Tijdens de verwerking**, na de extractie, met een extra doorgang na de stamgegevenslookup voor regels waarbij **Also run after master data lookup** aan staat. Een eenmalige regel met die optie wordt tijdens de doorgang na de extractie tegengehouden; als de lookup wordt overgeslagen, kan een latere doorgang hem alsnog toepassen. De relatieve volgorde van scripts hangt af van hun trigger.
* Bij **elke opslag** van het document waarin de geëxtraheerde gegevens zijn gewijzigd. Regels zonder **Run only once per document** worden elke keer opnieuw toegepast.
* Binnen één doorgang lopen regels in deze volgorde: **Header**- en **Field group**-regels samen (op prioriteit) → **Routing** → **Table rows** → **Table column**. Een kolomregel geldt dus ook voor rijen die een gegevenstabelregel net heeft toegevoegd. Binnen een scope lopen regels op prioriteit en dan op rule key. De volgorde van de lijst op de instellingenpagina (prioriteit over alle scopes heen) is dus niet de uitvoervolgorde over scopes heen.

### Als meerdere regels hetzelfde doel schrijven

DocBits stopt niet bij de eerste passende regel. **Elke regel waarvan de voorwaarde klopt, loopt**, na elkaar, en elke regel schrijft zijn doel. Schrijven twee regels hetzelfde veld, dan overschrijft de regel die later loopt het resultaat van de eerdere. Geef de voorkeur aan één regel per doel, of stel de prioriteit in (slepen en neerzetten) zodat de regel die moet winnen als laatste loopt.

### Fouten

* Als de voorwaarde van een regel niet kan worden geëvalueerd, geldt de regel als **niet passend** en wordt hij overgeslagen; de fout wordt naar de logs geschreven.
* Als een reguliere expressie in een stap **Extract** of **Find & replace** te lang duurt, stopt DocBits haar en laat de waarde **ongewijzigd**.

### Eenmalig lopen en idempotentie

De meeste stappen geven hetzelfde resultaat wanneer ze op hun eigen uitvoer lopen — een getrimde waarde trimmen, `PCE` opnieuw toewijzen, een voorvoegsel toevoegen dat er al staat. Deze regels kunnen veilig bij elke opslag lopen.

De huidige editor behandelt **Take a slice**, **Extract** en **Find & replace** als positieafhankelijke stappen en vereist **Read from another field**, zodat hun invoer gescheiden blijft van het doel. **Run only once per document** heft die beperking niet op. Waar de eis een voorwaardelijke vervanging van een voorvoegsel is, gebruikt u de [twee Affix-stappen in het PO-voorvoegselvoorbeeld](correct-po-number-ocr-error.md).

## Transformatiregels en purchase order matching

Regels lopen **vóór** purchase order matching, zodat ze precies kunnen voorbereiden wat de matcher leest:

| De matcher leest                        | Een regel kan                                                                         | Voorbeeld                                                                                                         |
| --------------------------------------- | ------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Het purchase order-nummer in de header  | het uit een ander formulierveld kopiëren, uit een tekst extraheren, voorvoegsels en voorloopnullen verwijderen | [De purchase order vullen vanuit het formulierveld voor het factuurnummer](.#de-purchase-order-vullen-vanuit-het-formulierveld-voor-het-factuurnummer) |
| De artikelnummers van de regels         | voorvoegsels verwijderen, speciale tekens verwijderen, de schrijfwijze gelijktrekken  | [Artikelnummers vergelijkbaar maken](.#artikelnummers-vergelijkbaar-maken-voor-purchase-order-matching)               |
| De eenheidscodes                        | de codes van de leverancier aan de uwe toewijzen                                      | [Eenheidscodes toewijzen](.#eenheidscodes-toewijzen)                                                                     |
| Het aantal regels                       | de regels samenvoegen tot één totaalregel                                             | [Eén totaalregel](.#een-totaalregel-voor-een-leverancier-die-op-het-totaal-wordt-gematcht)                                        |

Regels op gegevenstabellen en kolomregels wijzigen wat de PO-matcher ziet:

* Een gegevenstabelregel die regels **opnieuw opbouwt** (bijvoorbeeld alle rijen wissen en één totaalregel toevoegen) behoudt een bestaande purchase order-match zolang hij **dezelfde regels opnieuw** oplevert — waarden worden op betekenis vergeleken, dus `1.0` en `1.00` zijn dezelfde regel. De regels behouden hun identiteit en de match overleeft elke opslag.
* Als een regel **gematchte regels vervangt of verwijdert**, kan de match niet worden behouden. Het document legt dan vast welke regel de match heeft laten vallen, het scherm Purchase Order Matching toont dit als reden ("_The PO match could not be saved: the transformation rule \"…\" rebuilt the table_") en beheerders krijgen een link naar de regel. De **matchinggeschiedenis** van het document toont een stap _Transformation rules_ vóór de eerste matchingfase met de regels die gelopen hebben.
* Het aantal regels na de regels is wat de [activeringsvoorwaarden](../more-settings/purchase-order/purchase-order-matching-rules.md#activatievoorwaarden) van de matchingregels tellen. Een regel die een factuur samenvoegt tot **één** regel heeft alleen zin samen met een match-on-total-regel die actief is voor documenten met één regel (`[[count(table_lines)]] >= 1`).

## Logs

Met **Log execution** aan wordt elke toepassing van de regel geschreven naar **Document Types → (document type) → Logs**, met de uitkomst (toegepast, geen wijziging, overgeslagen), het document en — voor overgeslagen regels — het conditiespoor dat uitlegt waarom. Zie [Regeluitvoeringslogboeken](../rule-execution-logs.md) en [Het conditiespoor lezen](../rule-conditions-applies-when.md#het-voorwaardespoor-in-de-logboeken-lezen).

## Best practices

* **Eén doel per regel.** "Factuurnummer opschonen" en "Eenheidscodes toewijzen" zijn twee regels, niet één.
* **Bouw met het live voorbeeld**, met echte waarden die uit documenten zijn gekopieerd, ook afwijkende (spaties, kleine letters, voorvoegsels).
* **Beperk leverancierspecifieke regels met een voorwaarde** in plaats van ze op alles te laten lopen.
* **Geef de voorkeur aan idempotente stappen.** Gebruik eenmalig lopen alleen waar u het nodig hebt.
* **Let op de purchase order-match** na het toevoegen van gegevenstabelregels; controleer de matchinggeschiedenis van een paar documenten.
* **Zet Log execution uit** zodra de regel werkt.

## Problemen oplossen

| Symptoom                                                                 | Wat te controleren                                                                                                                                                                                                                  |
| ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| De regel heeft niets gewijzigd                                           | Is hij actief, en is de functie ingeschakeld voor het documenttype? Is de voorwaarde waar voor dit document (exacte waarde, inclusief spaties en hoofdletters)? Is al een **run once**-regel op het document toegepast? Controleer het logspoor. |
| De waarde wijzigt opnieuw bij elke opslag                                | Controleer de stappen en hun voorwaarden. Positieafhankelijke stappen vereisen in de huidige editor een apart bronformulierveld; Run only once heft die beperking niet op.                                                        |
| Een gegevenstabel krijgt bij elke opslag één rij meer                    | Een stap **Add a row** zonder **Clear all rows** ervoor. Voeg eerst de wisstap toe, of schakel run once in.                                                                                                                         |
| De purchase order-match gaat verloren na opslaan                         | Een gegevenstabelregel heeft de gematchte regels vervangen. De reden op het document noemt de regel; laat de regel dezelfde regels reproduceren, of zet hem op eenmalig lopen.                                                      |
| Een matchingregel loopt nooit na de transformatie                         | De regel heeft het aantal regels gewijzigd; pas de activeringsvoorwaarde van de matchingregel aan.                                                                                                                                  |
| De regel heeft een waarde uit stamgegevens van leveranciers nodig, maar die is nog leeg | Schakel **Also run after master data lookup** in. |
| Een veld heeft een andere waarde dan de regel zou moeten schrijven | Mogelijk schrijft een andere regel later hetzelfde doel. Controleer de volgorde in de lijst (rangnummer) en de uitvoervolgorde per scope; de latere regel wint. |
| Een datum wordt niet geherformatteerd                                    | Reformat date verwacht `YYYY-MM-DD` als invoer.                                                                                                                                                                                      |

## Gerelateerd

* [Regelvoorwaarden (Applies when)](../rule-conditions-applies-when.md) — voorwaarden in detail
* [Aangepaste Validation Rules](../custom-validation-rules.md) — de getransformeerde waarden controleren
* [Layout Selection Rules](../layout-manager/layout-selection-rules.md) — kies de lay-out die een document gebruikt
* [Purchase Order Matching Rules](../more-settings/purchase-order/purchase-order-matching-rules.md)

## Uitgebreide praktijktraining

[Transformatieregels: uitgewerkte voorbeelden](complete-practical-guide.md) verzamelt geteste invoer en resultaten per stap, tegenvoorbeelden, de beperkingen van het voorbeeld en negen korte videohandleidingen.
