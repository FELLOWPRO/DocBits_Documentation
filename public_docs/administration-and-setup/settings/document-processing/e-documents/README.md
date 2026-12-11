# E-documenten

DocBits valideert binnenkomende elektronische facturen (e-facturen) aan de hand van de officiële standaarden — **XRechnung**, **ZUGFeRD** en **Factur-X** — en stuurt eventuele gevonden problemen door naar de juiste afhandelaar. Deze standaarden beschrijven de gestructureerde gegevens in een factuurbestand, zodat de factuur zonder handmatig overtypen kan worden verwerkt. De instellingengroep **E-documenten** (**Instellingen → Documentverwerking → E-documenten**) heeft deze pagina's:

* [**Validatie van elektronische facturen**](validation-rules/) — kies welke e-factuurversies en -profielen u accepteert en stel de ernst van elke validatieregel in voor uw organisatie.
* [**Validatierapport**](validation-rules/validation-report.md) — wat een gebruiker ziet wanneer een factuur de validatie niet doorstaat: de bevindingen in begrijpelijke taal, de volgende stap en de mogelijkheid om het document af te wijzen.
* [**Validatie voor elk documenttype**](validation-rules/validation-per-document-type.md) — voor beheerders: schakel validatie in en bepaal per documenttype of ze blokkeert, met een wijzigingslogboek.
* [**Notificatierouting**](notification-routing.md) — in de zijbalk weergegeven als **Acties**; bepaal welke bevindingen naar welke afhandelaar (een geautomatiseerde agent) worden doorgestuurd voor opvolging.
* [**Toewijzing van belastingcodes**](tax-code-mapping.md) — koppel btw-categorieën van e-facturen vóór de export aan de belastingcodes van uw ERP.

Samen bepaalt u hiermee **wat als een probleem geldt** op een binnenkomende e-factuur en **wie het afhandelt**.

## E-factuurvalidatie in- of uitschakelen

De pagina's van E-documenten werken pas zodra de **e-factuurvalidatie is ingeschakeld voor het documenttype**. De hoofdschakelaar staat op het documenttype zelf.

Ga naar **Instellingen → Documentverwerking → Documenttypen**, selecteer het tandwielpictogram (**More Settings**) op de kaart **Invoice** en open de kaart **E-Invoice Validation**.

<figure><img src="../../../../.gitbook/assets/einvoice-enable-toggle-nl.png" alt="De schakelaars voor e-factuurvalidatie op het documenttype Factuur"><figcaption><p>Schakel e-factuurvalidatie per documenttype in of uit, met optionele leveranciersnotificatie</p></figcaption></figure>

* **Valideer binnenkomende e-facturen**

  Gaat de verwerking door terwijl het rapport een fout vermeldt? Controleer **Blokkeren** voor het documenttype. Als deze optie uitstaat, slaat DocBits de fout op en gaat de factuur verder. [E-facturen controleren met de regels van KoSIT](validation-rules/)
* **Informeer de leverancier over de afwijzing**

  Controleer deze optie ook als blokkering uitstaat. Kies onder **Acties** welke agent de melding behandelt. Bij handmatig afwijzen slaat DocBits de reden op zonder een e-mail te versturen. Controleer of de automatische validatie al een melding heeft verstuurd voordat u de leverancier benadert. [Notificatierouting](notification-routing.md)

> De hier beschreven schakelaar is beschikbaar voor het documenttype **Invoice**. De tabel [Validatie voor elk documenttype](validation-rules/validation-per-document-type.md) op de pagina Validatie van elektronische facturen toont de validatiestatus per documenttype en laat beheerders ook bepalen of een mislukte controle het document blokkeert.

U kunt ook direct hierheen springen met de **globale snelzoekfunctie**: druk op <kbd>Cmd</kbd> + <kbd>K</kbd> (<kbd>Ctrl</kbd> + <kbd>K</kbd> op Windows en Linux) ergens in DocBits en typ *e-invoice*.

<figure><img src="../../../../.gitbook/assets/einvoice-quicksearch-nl.png" alt="De globale snelzoekfunctie springt naar de e-factuurvalidatie"><figcaption><p>Typ "e-invoice" in de snelzoekfunctie om direct naar de schakelaar te springen.</p></figcaption></figure>

Voor de omzetting van belastingcodes naar uw ERP, zie [Btw-categorieën van e-facturen aan ERP-belastingcodes koppelen](tax-code-mapping.md).
