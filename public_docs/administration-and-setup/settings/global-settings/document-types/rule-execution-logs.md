# Regeluitvoeringslogboeken

De **Regeluitvoeringslogboeken** (Rule Execution Logs) tonen wat uw regels met een document hebben gedaan. Bij elke evaluatie van een regel die haar uitvoering vastlegt, bewaart het logboek de uitkomst, het document, de regel en de reden. Gebruik het om te achterhalen waarom een validatieregel afging of juist zweeg, waarom een transformatieregel een waarde wijzigde of werd overgeslagen, en waarom een lay-outselectieregel een lay-out koos of niet.

Dezelfde pagina bedient drie soorten regels:

* [Aangepaste validatieregels](custom-validation-rules.md)
* [Transformatieregels](transformation-rules/README.md)
* [Lay-outselectieregels](layout-manager/layout-selection-rules.md)

## Wanneer een regel wordt gelogd

Een regel schrijft alleen logitems weg als de optie **Log execution** is ingeschakeld. De optie wordt per regel ingesteld en staat **standaard uit**, dus een nieuwe regel laat geen sporen na totdat u haar inschakelt. Zodra de optie aan staat, wordt elke evaluatie van die regel vastgelegd, ook de evaluaties waarin de regel niet van toepassing was. Bij regels die per tabelrij draaien kan per rij één item worden weggeschreven.

{% hint style="warning" %}
Schakel **Log execution** in terwijl u een regel analyseert en schakel de optie daarna weer uit. De logtabel blijft met elke evaluatie groeien. We hebben geen automatische bewaartermijn of opschoning voor deze items gevonden en de pagina biedt geen manier om ze te verwijderen. Een regel die permanent wordt gelogd op een documenttype met een groot volume levert een groot aantal items op.
{% endhint %}

## De logboeken openen

1. Open **Instellingen → Documentverwerking → Documenttypen**.
2. Selecteer op de kaart van het documenttype **Logs**.

De link **Logs** verschijnt alleen op de kaart wanneer voor het documenttype minstens een van de regelfuncties actief is: Manage Layouts, Aangepaste validatieregels of Transformatieregels. Schakel ze in via **Meer Instellingen** van het documenttype (tandwielpictogram). De logboeken horen altijd bij één documenttype: elke zoekopdracht is beperkt tot het documenttype van de pagina.

Beheerders hebben een tweede ingang vanuit het **Dashboard**. De rijactie **Rule Execution Logs** van een document opent dezelfde lijst in een volledig scherm. Het document en het bijbehorende documenttype zijn al ingevuld, de zoekopdracht staat op **Document** en het regeltype op **Validation**; wijzig het regeltype om de andere regels voor hetzelfde document te zien. De actie wordt alleen getoond wanneer voor het documenttype een van de regelfuncties actief is.

De pagina is alleen-lezen. Items exporteren, wijzigen of verwijderen is niet mogelijk.

## Zoeken en filteren

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-page-20261207-nl.png" alt="De pagina Logboeken van regeluitvoering met de zoekfilters Zoek via, Regeltype, Resultaat, Uitgevoerd, Vanaf datum en Tot nu toe boven de tabel met logitems"><figcaption><p>De pagina Logboeken van regeluitvoering: filters bovenaan, één rij per evaluatie eronder. Zolang u niet zoekt, vertelt de tabel wat u moet invoeren.</p></figcaption></figure>

De kop toont de titel, het documenttype en, na een geldige zoekopdracht, het aantal logitems. Met de verversknop laadt u de lijst opnieuw.

DocBits toont niet alle items van een documenttype in één keer. U geeft eerst aan waarnaar u zoekt.

| Filter | Wat het doet |
| --- | --- |
| **Find by** | Kiest hoe u zoekt: **Rule key**, **Rule ID** of **Document**. |
| Zoekveld | Voer de waarde in. Het label volgt **Find by** (rule key, rule ID of document-ID). De zoekopdracht start kort nadat u bent gestopt met typen. Een waarde is verplicht. |
| **Rule Type** | **All**, **Validation**, **Transformation** of **Layout selection**. Wanneer u op **Document** zoekt, is **Rule Type** verplicht. |
| **Outcome** | Beperkt de lijst tot één resultaat, bijvoorbeeld **failed**. Zie de tabel met uitkomsten hieronder. |
| **Executed** | **All**, **Executed** of **Not executed**. |
| **From Date** / **To Date** | Beperkt de lijst op het tijdstip van de evaluatie. Beide dagen worden volledig meegenomen, van 00:00:00 tot 23:59:59 UTC. Ligt **From Date** na **To Date**, dan toont de pagina een foutmelding. |

Zolang u geen waarde hebt ingevoerd, toont de tabel wat er ontbreekt, bijvoorbeeld *Search for a rule key, rule ID or document* of *Choose a rule type*. Komt er niets overeen, dan toont ze *No rule execution logs found*.

## Uitkomsten

De **Outcome** hangt af van het soort regel. Het filter biedt alle waarden aan, ongeacht het regeltype.

| Regeltype | Uitkomsten |
| --- | --- |
| Validatie | **passed**, **failed**, **skipped** |
| Transformatie | **applied**, **no_change**, **skipped** |
| Lay-outselectie | **matched**, **not_matched** |

**Executed** geeft aan of de logica van de regel is uitgevoerd. Een regel waarvan de voorwaarde **Applies when** het document uitsluit, wordt als niet uitgevoerd gelogd.

## De tabel

De nieuwste items staan bovenaan. De tabel is niet sorteerbaar en heeft geen kolomfilters. U kunt 10, 25 (standaard) of 50 items per pagina tonen.

| Kolom | Betekenis |
| --- | --- |
| **Executed At** | Wanneer de regel werd geëvalueerd. |
| **Outcome** | Het resultaat, getoond als gekleurd label. |
| **Rule** | De rule key en het regeltype. |
| **Scope** | Waar de regel werkt, bijvoorbeeld een headerveld of een tabelkolom. |
| **Document ID** | Het document en het bijbehorende documenttype. Verborgen wanneer u op document zoekt, omdat elke rij bij hetzelfde document hoort. |
| **Row** | De tabelrij, voor regels die per rij draaien. |
| **Severity** | De ernst van de regel, bij validatieregels. |

## Details van een item

Selecteer een rij om rechts op de pagina de details te openen.

<figure><img src="../../../../.gitbook/assets/rule-execution-log-detail.png" alt="De details van een logitem van een overgeslagen transformatieregel, met het voorwaardespoor in de Log Details"><figcaption><p>De details van een item. Het spoor toont dat de regel <code>abcd</code> verwachtte en <code>911892112</code> in het document vond.</p></figcaption></figure>

De details tonen deze velden: **outcome**, **executed**, **rule_type**, **rule_key**, **rule_id**, **doc_id**, **doc_type**, **scope**, **target_field**, **row_index**, **severity**, **created_on** en **created_by**. Items die de regelengine zelf heeft weggeschreven, tonen **Rule engine** als maker.

**Log Details** toont het volledige record als JSON. Heeft de regel een voorwaarde **Applies when**, dan bevat het record het **voorwaardespoor**: één item per voorwaarderegel met de operator, het veld, de verwachte waarde, de werkelijke waarde van het document en of de regel slaagde. Hoe u het leest, staat beschreven onder [Het voorwaardespoor in de logboeken lezen](rule-conditions-applies-when.md#het-voorwaardespoor-in-de-logboeken-lezen).

## Typische vragen

| Vraag | Zo vindt u het antwoord |
| --- | --- |
| Waarom werd een validatiefout op een document getoond? | Zoek op **Document**, kies bij **Rule Type** **Validation**, filter **Outcome** op **failed** en open het item. |
| Waarom was een regel niet van toepassing? | Filter **Executed** op **Not executed** of **Outcome** op **skipped** en lees het voorwaardespoor. |
| Heeft mijn transformatie iets gewijzigd? | Zoek op **Rule key** en vergelijk **applied** en **no_change**. |
| Welke lay-out is gekozen? | Kies bij **Rule Type** **Layout selection** en kijk welke regel **matched** toont. |

## Gerelateerde pagina's

* [Aangepaste validatieregels](custom-validation-rules.md)
* [Transformatieregels](transformation-rules/README.md)
* [Regelvoorwaarden (Applies when)](rule-conditions-applies-when.md)
* [Lay-outselectieregels](layout-manager/layout-selection-rules.md)

**Welke regel markeerde het veld?** · [Foutanalyse](../../../../practice/50-cases.md#set-6) · [Senior consultant · een regel controleren](../../../../practice/50-cases.md#chat-3)
