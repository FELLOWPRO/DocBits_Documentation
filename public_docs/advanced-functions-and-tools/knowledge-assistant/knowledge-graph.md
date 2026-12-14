# Kennisgrafiek: wat ze doet en wanneer u haar inschakelt

[De kennisgraaf inschakelen](choose-the-right-agent/knowledge-graph-expert.md)

Een **kennisgrafiek** is een kaart van de dingen in uw documenten en hoe ze samenhangen. Terwijl Company Brain een document leest, kan het **entiteiten** (bedrijven, personen, contracten, orders, producten) en de **verbindingen** daartussen herkennen, bijvoorbeeld "leverancier stuurt factuur" of "bedrijf staat borg voor contract". Stelt u een vraag, dan kan de assistent deze verbindingen volgen om verwante passages in andere documenten te vinden die een gewone tekstzoekopdracht niet bereikt.

De schakelaar heet **Enable Entity-Relationship Extraction** in de instellingen van een kennisbank. Deze pagina legt uit wat hij doet, wat hij kost en hoe u het resultaat gebruikt.

{% hint style="info" %}
Alle voorbeelden op deze pagina gebruiken **verzonnen demogegevens**: fictieve bedrijven, contractnummers en personen. Het zijn geen klantgegevens.
{% endhint %}

## Wanneer ze helpt

De grafiek is de moeite waard wanneer uw vragen gaan over **relaties tussen documenten**:

* Welke contracten heeft een partij, en wie staat er borg voor?
* Welke dochterondernemingen zijn bij een overeenkomst betrokken?
* Welke rapporten verwijzen naar deze vrachtbrief?

Ze doet weinig voor vragen naar één waarde in één document ("Wat is de opzegtermijn in contract LV-2607-9239?"). De gewone zoekopdracht beantwoordt die zonder grafiek, sneller en met minder inspanning. Ze is ook geen rapport: totalen en filters over veel documenten ("alle openstaande facturen boven EUR 10.000") komen nog steeds uit het DocBits-dashboard.

{% hint style="warning" %}
**De grafiek kost tijd en modelcapaciteit.** Wanneer ze aan staat, doet Company Brain voor elke tekstpassage die het leest één extra modelaanroep. Het importeren van documenten duurt dan langer en verbruikt meer van uw modelquotum. Schakel haar in voor kennisbanken waar verbanden ertoe doen, niet voor elke kennisbank.
{% endhint %}

## Twee schakelaars, twee personen

Twee instellingen moeten aan staan voordat een kennisbank een grafiek bouwt:

| Instelling | Wie | Waar |
| --- | --- | --- |
| **Knowledge graph** (functie voor de hele organisatie) | Beheerder | **Company Brain** → **Settings** → **Organisation** → **Functions**. Standaard uit. Zie [Taken en waar u ze vindt](tasks-and-where-to-find-them.md#company-brain-inschakelen-beheerder). |
| **Enable Entity-Relationship Extraction** (per kennisbank) | Iedereen die de kennisbank mag bewerken | Kennisbank > **settings** (tandwielpictogram) > **Knowledge Graph** |

Ontbreekt de sectie **Knowledge Graph** in de instellingen van een kennisbank, dan staat de functie voor uw organisatie uit, of is er geen grafiekopslag beschikbaar. Vraag het uw beheerder.

## Voor een kennisbank inschakelen

1. Open de kennisbank en kies haar **settings** (tandwielpictogram naast de tabbladen **Documents** en **Graph**).
2. Open **Knowledge Graph**.
3. Schakel **Enable Entity-Relationship Extraction** in.
4. Sla op.

Zodra ze aan staat, verschijnen verdere instellingen:

| Instelling | Wat ze doet |
| --- | --- |
| **Find new connection types automatically** | De assistent stelt ook verbindingstypen voor die niemand vooraf heeft genoemd. Voorstellen blijven verborgen totdat u ze goedkeurt. Zie [Verbindingstypen beoordelen](review-connection-types.md). |
| **Additional Extraction Instructions** | Zeg de assistent in uw eigen woorden waarop hij moet letten, tot 4000 tekens. Bijvoorbeeld: "Richt je op contractpartijen, bedragen, uitvoeringsdata en aansprakelijkheden." De assistent geeft zijn resultaat nog steeds in het vaste formaat, dus uw tekst kan de extractie niet breken. |
| **Relationship Types** | De soorten verbindingen waarnaar wordt gezocht, bijvoorbeeld `works_at` of `issues`. Voer ze zelf in of laat de assistent er enkele voorstellen. |
| **Sample Text** | Een korte eigen tekst om de instellingen op uit te proberen. **Start Extraction** toont de entiteiten en verbindingen die de assistent erin vindt. Gebruik dit om uw instructies te controleren voordat u veel documenten leest. |

Schakelt u de extractie **uit**, dan worden de voorbeeldtekst en de lijst met relatietypen gewist. Uw aanvullende instructies blijven bewaard voor de volgende keer.

## Wat er gebeurt met documenten die er al zijn

De instelling geldt voor documenten die **vanaf nu** worden gelezen. Wijzigt u haar in een kennisbank die al documenten bevat, dan vraagt DocBits of u **de index opnieuw wilt opbouwen**: alle bestaande documenten worden met de nieuwe instelling opnieuw gelezen. Kies **Confirm** om te starten, of **Cancel** om de documenten te laten zoals ze zijn. Annuleert u, dan kunt u de herbouw later starten vanuit **Data Sources**.

Een herbouw leest elk document opnieuw. Bij veel documenten duurt dat een tijd en verbruikt het modelcapaciteit op dezelfde manier als de eerste import.

{% hint style="info" %}
De **Indexing Strategy** met de opties **RAG-zoekopdracht** en **Wiki-kennisbank** kunt u niet meer wijzigen zodra een kennisbank documenten bevat, omdat alle documenten opnieuw zouden moeten worden geïndexeerd. De kennisgrafiek is een aparte instelling en biedt de hierboven getoonde herbouw aan.
{% endhint %}

## Het resultaat gebruiken

* **Tabblad Graph.** Open het tabblad **Graph** van de kennisbank om de entiteiten en hun verbindingen als afbeelding te zien.
* **Chat.** De zoekopdracht volgt verbindingen automatisch. Kies voor vragen over relaties de agent **Kennisgrafiek-expert**. Hij zoekt de entiteit op in de grafiek en controleert daarna elke naam, elk nummer en elke datum aan de hand van de oorspronkelijke passages. Zie [De juiste agent kiezen](choose-the-right-agent.md).
* **Beoordelen.** Controleer voorgestelde verbindingstypen en de bronnen van verbindingen zoals beschreven in [Verbindingstypen beoordelen](review-connection-types.md) en [Kiezen waar een verbinding vandaan komt](set-connection-source.md).

## Verwar haar niet met de Wiki-grafiek

De **Wiki** van een kennisbank heeft een eigen afbeelding die toont welke Wiki-pagina's naar elkaar verwijzen. Dat is een linkkaart tussen pagina's. De kennisgrafiek op deze pagina toont entiteiten en verbindingen die de assistent **in uw documenten heeft gevonden**. De twee zijn niet van elkaar afhankelijk.

## Beperkingen

* De grafiek is zo goed als de extractie. De assistent kan een verbinding missen of een entiteit in twee documenten anders noemen. Controleer altijd de bronpassage voordat u op een verbinding vertrouwt.
* Zonder grafiek valt **Kennisgrafiek-expert** terug op een tekstzoekopdracht en zegt hij dat.
* De grafiek geeft geen juridisch advies en neemt geen goedkeurings-, betalings- of compliancebeslissing.

## Typische vragen

| Vraag | Antwoord |
| --- | --- |
| Ik zie **Knowledge Graph** niet in de instellingen. | De functie **Knowledge graph** staat voor uw organisatie uit, of er is geen grafiekopslag beschikbaar. Vraag het uw beheerder. |
| Ik heb haar ingeschakeld, maar het tabblad Graph is leeg. | De instelling geldt voor documenten die vanaf nu worden gelezen. Upload nieuwe documenten, of accepteer de herbouw voor de bestaande. Wacht tot de status van de documenten **Completed** is. |
| Waarom is importeren nu trager? | De assistent doet voor elke tekstpassage een extra modelaanroep. Schakel de extractie uit voor kennisbanken waar u geen verbindingen nodig hebt. |
| Kan ik **RAG-zoekopdracht** of **Wiki-kennisbank** later wijzigen? | Niet zodra de kennisbank documenten bevat. Maak een nieuwe kennisbank aan, of maak de bestaande eerst leeg. |
| Vervangt de grafiek het dashboard? | Nee. Totalen en filters over veel documenten komen uit het DocBits-dashboard. |

Zie ook [Taken en waar u ze vindt](tasks-and-where-to-find-them.md) en [Modellen, grenzen en verklarende woordenlijst](models-limits-glossary.md).
