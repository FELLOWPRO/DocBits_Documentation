# Het foutscherm voor een afgewezen e-factuur

Zoek de code in het rapport en open de aangegeven regel in het XML-bestand. Los leesfouten eerst op, want die kunnen verdere controles verhinderen. [Codes in het validatierapport](validation-findings.md)

Een e-factuur die de validator heeft afgewezen, draagt zijn eigen e-factuurvalidatiestatus in plaats van een gewone **Error**. De statusbadge op het dashboard voegt een tooltip toe die zegt waarom het document stopte, zodat u een afgewezen factuur bij het filteren van de documentlijst van andere fouten kunt onderscheiden. Het foutscherm en het rapport hieronder zijn voor beide gevallen gelijk.

## Voorbeeld 1: het XML-bestand is beschadigd

Een leverancier stuurt een XML-bestand waarin een sluittag niet overeenkomt met de openingstag. Het bestand kan niet worden gelezen, dus DocBits stopt bij de eerste controle, **L1 · Well-formedness**.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-xml-malformed-nl.png" alt="Het foutscherm voor een beschadigd XML-bestand. De foutieve regel is in de XML gemarkeerd."><figcaption><p>Foutscherm van een fictief XML-bestand met een bewust beschadigde sluittag.</p></figcaption></figure>

Het scherm heeft twee kanten:

* **Links: het XML-bestand.** DocBits toont het bestand met regelnummers. De regel met het probleem is rood gemarkeerd. Met de knoppen boven het bestand kopieert u de XML of opent u die in een nieuw tabblad.
* `XML-PARSE`. Controleer regel en kolom. Laat de afzender een onjuiste XML-tag corrigeren.

Selecteer **View validation details** om het volledige [validatierapport](validation-report.md) te openen.

<figure><img src="../../../../../.gitbook/assets/einvoice-report-xml-malformed-nl.png" alt="Het rapport van het beschadigde bestand: één fout op niveau 1 Syntaxis, met het technische bericht en de positie"><figcaption><p>Rapport van het beschadigde bestand: één fout op niveau 1 Syntaxis, met het technische bericht en de positie</p></figcaption></figure>

Het rapport noemt de exacte positie (hier regel 5, kolom 4081) en geeft het technische bericht van de XML-parser. Selecteer **Show in XML** om naar die regel te springen. De hint **How to fix** zegt dat u de afzender om een gecorrigeerd bestand moet vragen.

## Voorbeeld 2: de factuur schendt een bedrijfsregel

De XML is in orde, maar een verplicht veld ontbreekt. De verkoper kan bijvoorbeeld niet worden geïdentificeerd omdat de factuur geen verkopersidentificatie, geen registratie-identificatie en geen btw-nummer bevat (regel `BR-CO-26`). De oplossing is de leverancier om een factuur te vragen die minstens een van deze gegevens bevat.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-view-nl.png" alt="Het foutscherm bij een bedrijfsregelfout: de laag L3 · Business Rules, de regelcode en een volgende stap"><figcaption><p>Foutscherm van een volledig fictieve voorbeeldfactuur: de laag L3 · Business Rules, de regelcode en een volgende stap</p></figcaption></figure>

De kaart noemt de laag **L3 · Business Rules** en de code `BR-CO-26`. Het rapport somt alle bevindingen van de factuur op, zie [Validatierapport](validation-report.md).

## Wanneer DocBits het document niet kon controleren

Niet elke fout is een afwijzing. Kan de validator het bestand helemaal niet lezen, dan begint de melding met _could not check this document_ en noemt de controle die het stopte, bijvoorbeeld `XML-PARSE` voor een beschadigd XML-bestand of `PDF-UNREADABLE` voor een PDF die niet kan worden geopend. DocBits toont dezelfde uitlegkaart als bij een afgewezen factuur, met de naam van de controle, de code en de technische melding.

Dit is een technische fout, geen oordeel over de factuur:

* DocBits markeert het document niet als afgewezen.
* Start de verwerking opnieuw bij een vermoedelijk tijdelijke storing. Vraag bij een beschadigd bestand om een nieuwe kopie.

## Het vak Next step en de knoppen

Bij een ongeldige e-factuur begint de pagina met een vak **Next step** met de actie die in dit geval helpt. **Reject**, de downloads en het afdrukken worden beschreven op [Volgende stap en een document afwijzen](validation-next-step-and-reject.md).

Onder het vak staan deze knoppen:

| Knop | Wat hij doet |
| --- | --- |
| **Restart Processing** | Voert de verwerking van het document opnieuw uit, bijvoorbeeld nadat u een instelling hebt gewijzigd; de controle gebruikt de huidige instellingen. Een herstart van een ongewijzigd bestand mislukt op dezelfde manier. |
| **View DocFlow** | Toont de workflow van het document. |
| **Copy Details** | Kopieert de foutgegevens, bijvoorbeeld voor een bericht aan uw beheerder. |
| **Create ticket** | Opent een supportticket met de foutgegevens. |

Selecteer **Show technical details** op de kaart voor de ruwe technische informatie.

## Wat u daarna doet

* Start de verwerking opnieuw als u een instelling hebt gewijzigd. Verwerk een gecorrigeerde factuur van de leverancier als een nieuw document.
* Bekijk bij een onvolledige controle eerst de code voordat u om een correctie vraagt. Een waarschuwing kan betekenen dat er regels ontbreken.

## Gerelateerde pagina's

* [Validatierapport](validation-report.md): alle bevindingen, niveau voor niveau.
* [Volgende stap en een document afwijzen](validation-next-step-and-reject.md)
* [Validatie voor elk documenttype](validation-per-document-type.md): schakel validatie in en stel blokkeren in.
