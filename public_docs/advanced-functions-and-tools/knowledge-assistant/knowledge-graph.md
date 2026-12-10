# Kennisgrafiek: wat ze doet en wanneer u ze inschakelt

Een **kennisgrafiek** is een kaart van de dingen in uw documenten en hoe ze met elkaar verbonden zijn. Terwijl Company Brain een document leest, kan het **entiteiten** (bedrijven, personen, contracten, bestellingen, producten) en de **verbindingen** daartussen herkennen, bijvoorbeeld "leverancier stelt factuur uit" of "bedrijf staat borg voor contract". Wanneer u een vraag stelt, kan de assistent deze verbindingen volgen om gerelateerde passages in andere documenten te vinden die een gewone tekstzoekopdracht niet zou bereiken.

De schakelaar heet **Entiteit-relatie-extractie inschakelen** (Enable Entity-Relationship Extraction) en staat in de instellingen van een kennisbank. Deze pagina legt uit wat hij doet, wat hij kost en hoe u het resultaat gebruikt.

{% hint style="info" %}
Alle voorbeelden op deze pagina gebruiken **verzonnen demogegevens**: fictieve bedrijven, contractnummers en personen. Het zijn geen klantgegevens.
{% endhint %}

## Wanneer het helpt

De grafiek is de moeite waard om in te schakelen wanneer uw vragen gaan over **verbanden tussen documenten**:

* Welke contracten heeft een partij, en wie staat er borg voor?
* Welke dochterondernemingen zijn betrokken bij een overeenkomst?
* Welke rapporten verwijzen naar deze vrachtbrief?

Het helpt weinig bij vragen die om één waarde in één document vragen ("Wat is de opzegtermijn in contract LV-2607-9239?"). De gewone zoekopdracht beantwoordt die zonder grafiek, sneller en met minder inspanning. Het is ook geen rapport: totalen en filters over veel documenten ("alle openstaande facturen boven EUR 10.000") komen nog steeds uit het DocBits-dashboard.

{% hint style="warning" %}
**De grafiek kost tijd en modelcapaciteit.** Wanneer ze is ingeschakeld, doet Company Brain voor elke tekstpassage die het leest één extra modelaanroep. Het importeren van documenten duurt langer en gebruikt meer van uw modelquotum. Schakel ze in voor kennisbanken waar verbindingen ertoe doen, niet voor elke kennisbank.
{% endhint %}

## Twee schakelaars, twee personen

Twee instellingen moeten aan staan voordat een kennisbank een grafiek opbouwt:

| Instelling | Wie | Waar |
| --- | --- | --- |
| **Knowledge graph** (functie voor de hele organisatie) | Beheerder | **Settings** → **Module** → **Document Integration**, kaart **Company Brain**, **Functions**. Standaard uitgeschakeld. Zie [Taken en waar u ze vindt](tasks-and-where-to-find-them.md#company-brain-inschakelen-beheerder). |
| **Entiteit-relatie-extractie inschakelen** (Enable Entity-Relationship Extraction, per kennisbank) | Iedereen die de kennisbank mag bewerken | Kennisbank > **instellingen** (tandwielsymbool) > **Knowledge Graph** |

Ontbreekt het gedeelte **Knowledge Graph** in de instellingen van een kennisbank, dan is de functie uitgeschakeld voor uw organisatie of is er geen grafiekopslag beschikbaar. Vraag het uw beheerder.

## Inschakelen voor een kennisbank

1. Open de kennisbank en kies de **instellingen** (tandwielsymbool naast de tabbladen **Documents** en **Graph**).
2. Open **Knowledge Graph**.
3. Schakel **Entiteit-relatie-extractie inschakelen** in.
4. Sla op.

Zodra de schakelaar aan staat, verschijnen er meer instellingen:

| Instelling | Wat ze doet |
| --- | --- |
| **Find new connection types automatically** | De assistent stelt ook verbindingstypen voor die niemand vooraf had opgegeven. Voorstellen blijven verborgen totdat u ze goedkeurt. Zie [Verbindingstypen beoordelen](review-connection-types.md). |
| **Aanvullende extractie-instructies** (Additional Extraction Instructions) | Vertel de assistent in uw eigen woorden waarop hij moet letten, tot 4000 tekens. Bijvoorbeeld: "Focus op contractpartijen, bedragen, uitvoeringsdata en aansprakelijkheden." De assistent geeft zijn resultaat nog steeds in het vaste formaat, zodat uw tekst de extractie niet kan verstoren. |
| **Relatietypen** (Relationship Types) | De soorten verbindingen waarnaar moet worden gezocht, bijvoorbeeld `works_at` of `issues`. Voer ze zelf in of laat de assistent er enkele voorstellen. |
| **Voorbeeldtekst** (Sample Text) | Een korte eigen tekst om de instellingen op uit te proberen. **Start extractie** (Start Extraction) toont de entiteiten en verbindingen die de assistent erin vindt. Gebruik dit om uw instructies te controleren voordat u veel documenten leest. |

Als u de extractie **uitschakelt**, worden de voorbeeldtekst en de lijst met relatietypen gewist. Uw aanvullende instructies blijven bewaard voor de volgende keer.

## Wat er gebeurt met documenten die er al zijn

De instelling geldt voor documenten die **vanaf nu** worden gelezen. Wanneer u ze wijzigt in een kennisbank die al documenten bevat, vraagt DocBits of u **de index opnieuw wilt opbouwen** (Index opnieuw opbouwen): alle bestaande documenten worden dan opnieuw gelezen met de nieuwe instelling. Kies **Bevestigen** (Confirm) om te starten, of **Annuleren** (Cancel) om de documenten te laten zoals ze zijn. Als u annuleert, kunt u de heropbouw later starten vanuit **Gegevensbronnen** (Data Sources).

Een heropbouw leest elk document opnieuw. Bij veel documenten duurt dat een tijdje en gebruikt het modelcapaciteit op dezelfde manier als de eerste import.

{% hint style="info" %}
De **Indexing Strategy** met de opties **RAG Search** en **Wiki Knowledge Base** kan niet meer worden gewijzigd zodra een kennisbank documenten bevat, omdat alle documenten dan opnieuw zouden moeten worden geïndexeerd. De kennisgrafiek is een aparte instelling en biedt de hierboven getoonde heropbouw.
{% endhint %}

## Het resultaat gebruiken

* **Tabblad Graph.** Open het tabblad **Graph** van de kennisbank om de entiteiten en hun verbindingen als afbeelding te zien.
* **Chat.** De zoekopdracht volgt verbindingen automatisch. Kies voor vragen over relaties de agent **Knowledge Graph Expert**. Die zoekt de entiteit op in de grafiek en controleert daarna elke naam, elk nummer en elke datum aan de hand van de oorspronkelijke passages. Zie [De juiste agent kiezen](choose-the-right-agent.md).
* **Beoordelen.** Controleer voorgestelde verbindingstypen en de bronnen van verbindingen zoals beschreven in [Verbindingstypen beoordelen](review-connection-types.md) en [Kiezen waar een verbinding vandaan komt](set-connection-source.md).

## Verwar het niet met de Wiki-grafiek

De **Wiki** van een kennisbank heeft een eigen afbeelding die laat zien welke Wiki-pagina's naar elkaar verwijzen. Dat is een linkkaart tussen pagina's. De kennisgrafiek op deze pagina toont entiteiten en verbindingen die de assistent **in uw documenten heeft gevonden**. De twee zijn niet van elkaar afhankelijk.

## Grenzen

* De grafiek is zo goed als de extractie. De assistent kan een verbinding missen of een entiteit in twee documenten verschillend noemen. Controleer altijd de bronpassage voordat u op een verbinding vertrouwt.
* Zonder grafiek valt **Knowledge Graph Expert** terug op een tekstzoekopdracht en meldt dat.
* De grafiek geeft geen juridisch advies en neemt geen beslissingen over goedkeuring, betaling of compliance.

## Veelgestelde vragen

| Vraag | Antwoord |
| --- | --- |
| Ik zie **Knowledge Graph** niet in de instellingen. | De functie **Knowledge graph** is uitgeschakeld voor uw organisatie, of er is geen grafiekopslag beschikbaar. Vraag het uw beheerder. |
| Ik heb het ingeschakeld, maar het tabblad Graph is leeg. | De instelling geldt voor documenten die vanaf nu worden gelezen. Upload nieuwe documenten of accepteer de heropbouw voor de bestaande. Wacht tot de status van de documenten **Completed** is. |
| Waarom duurt het importeren nu langer? | De assistent doet voor elke tekstpassage een extra modelaanroep. Schakel de extractie uit voor kennisbanken waar u geen verbindingen nodig hebt. |
| Kan ik **RAG Search** of **Wiki Knowledge Base** later wijzigen? | Niet zodra de kennisbank documenten bevat. Maak een nieuwe kennisbank aan, of maak de bestaande eerst leeg. |
| Vervangt de grafiek het dashboard? | Nee. Totalen en filters over veel documenten komen uit het DocBits-dashboard. |

Zie ook [Taken en waar u ze vindt](tasks-and-where-to-find-them.md) en [Modellen, grenzen en verklarende woordenlijst](models-limits-glossary.md).
