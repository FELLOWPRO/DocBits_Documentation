# E-documenten

DocBits valideert binnenkomende elektronische facturen (e-facturen) aan de hand van de officiële standaarden — **XRechnung**, **ZUGFeRD** en **Factur-X** — en routeert eventuele gevonden problemen naar de juiste verwerker. Deze standaarden beschrijven de gestructureerde gegevens in een factuurbestand, zodat de factuur zonder handmatig overtypen kan worden verwerkt. De instellingengroep **E-documenten** (**Settings → Document Processing → E-Documents**) heeft deze pagina's:

* **[Validatie van elektronische facturen](validation-rules/README.md)** — kies welke e-factuurversies en -profielen u accepteert en stel de ernst van elke validatieregel in voor uw organisatie.
* **[Validatierapport](validation-rules/validation-report.md)** — wat een gebruiker ziet wanneer een factuur de validatie niet doorstaat: de bevindingen in begrijpelijke taal, de volgende stap en de mogelijkheid om het document af te wijzen.
* **[Validatie voor elk documenttype](validation-rules/validation-per-document-type.md)** — voor beheerders: schakel validatie in en bepaal of ze blokkeert, per documenttype, met een wijzigingslogboek.
* **[Notificatierouting](notification-routing.md)** — bepaal welke bevindingen naar welke verwerker (een geautomatiseerde agent) worden doorgestuurd voor opvolging.

Samen bepaalt u hiermee **wat als een probleem geldt** op een binnenkomende e-factuur en **wie het afhandelt**.

## E-factuurvalidatie in- of uitschakelen

De pagina's van E-documenten werken pas zodra de **e-factuurvalidatie is ingeschakeld voor het documenttype**. De hoofdschakelaar staat op het documenttype zelf.

Ga naar **Settings → Document Processing → Document Types**, selecteer het tandwielpictogram (**More Settings**) op de kaart **Invoice** en open de kaart **E-Invoice Validation**.

<figure><img src="../../../../.gitbook/assets/einvoice-enable-toggle-nl.png" alt="De schakelaars voor e-factuurvalidatie op het documenttype Factuur"><figcaption><p>Schakel e-factuurvalidatie per documenttype in of uit, met optionele leveranciersnotificatie</p></figcaption></figure>

* **Binnenkomende e-facturen valideren** — de hoofdschakelaar. Wanneer **ingeschakeld** wordt elke geüploade factuur gecontroleerd aan de hand van de officiële XRechnung-regels (de KoSIT-regelset), de PDF/A-3-formaateisen van het ingesloten factuurbestand en controles van IBAN en btw-nummer, met de ernstniveaus die u op de pagina [Validatie van elektronische facturen](validation-rules/README.md) hebt ingesteld. Ongeldige facturen worden geblokkeerd. Wanneer **uitgeschakeld** slaan facturen de e-factuurvalidatie volledig over en hebben de pagina's Validatie van elektronische facturen en Notificatierouting geen effect.
* **Leverancier melden bij afwijzing** — verschijnt zodra validatie is ingeschakeld. Wanneer **ingeschakeld** stuurt een afgewezen factuur een e-mail naar de leverancier met de ontbrekende of onjuiste velden, zodat hij de factuur opnieuw kan uitgeven. Wie elke bevinding ontvangt en afhandelt, configureert u op de pagina [Notificatierouting](notification-routing.md).

> De hier beschreven schakelaar is beschikbaar voor het documenttype **Invoice**. De tabel [Validatie voor elk documenttype](validation-rules/validation-per-document-type.md) op de pagina E-Invoice Validation toont de validatiestatus per documenttype en laat beheerders ook bepalen of een mislukte controle het document blokkeert.

U kunt ook direct hierheen springen met de **globale snelzoekfunctie**: druk op <kbd>Cmd</kbd> + <kbd>K</kbd> (<kbd>Ctrl</kbd> + <kbd>K</kbd> op Windows en Linux) ergens in DocBits en typ *e-invoice*.

<figure><img src="../../../../.gitbook/assets/einvoice-quicksearch-nl.png" alt="Globale snelzoekfunctie springt naar E-factuurvalidatie"><figcaption><p>Typ "e-invoice" in de snelzoekfunctie om direct naar de schakelaar te springen.</p></figcaption></figure>
