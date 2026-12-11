# Validatie van elektronische facturen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/nl.mp4" %}

Gaat de verwerking door terwijl het rapport een fout vermeldt? Controleer **Blokkeren** voor het documenttype. Als deze optie uitstaat, slaat DocBits de fout op en gaat de factuur verder.

[Validatie voor elk documenttype](validation-per-document-type.md) · [Codes in het validatierapport](validation-findings.md)

## E-facturen controleren met de regels van KoSIT

Bij een XRechnung controleert DocBits het XML-bestand in UBL of CII met de schema’s en regels van [KoSIT](https://github.com/itplr-kosit/validator-configuration-xrechnung). Naast de Europese norm EN 16931 gelden Duitse eisen, zoals de referentie van de koper (`BR-DE-15`).

Bij ZUGFeRD en Factur-X controleert DocBits ook het PDF-formaat en hoe het XML-bestand is ingesloten. Een gescande PDF zonder factuur-XML volgt de gewone PDF-verwerking. Uw organisatie kan ook controles instellen voor IBAN en afronding.

**Instellingen → Documentverwerking → E-documenten → Validatie van elektronische facturen**

Probeer in een testomgeving een correcte factuur en een kopie met een fout voordat u de blokkering inschakelt. Schakel meldingen aan leveranciers uit voor de test. Vergelijk de rapporten en controleer welke versie van de regels is gebruikt.

[De twaalf vragen van de validatiewizard](validation-questions.md) · [Notificatierouting](../notification-routing.md)

Zoek bij `BR-CO-26` de identificatie van de verkoper in het XML-bestand. Staat die alleen op de PDF, vraag de leverancier dan de gegevens aan de XML toe te voegen en de factuur opnieuw te sturen.

[Validatierapport](validation-report.md)

De pagina heeft twee tabbladen: **Regels en beleid** (alle instellingen) en **Wijzigingslogboek** (wie wat heeft gewijzigd). Alleen organisatiebeheerders wijzigen deze instellingen.

> Deze pagina gaat over **e-facturen** (XRechnung, ZUGFeRD, Factur-X). Het is niet hetzelfde als **Data Validation Rules**, die geëxtraheerde documentvelden controleren.

## Wat er op deze pagina staat

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-nl.png" alt="Pagina Validatie van elektronische facturen, tabblad Regels en beleid, met de tabel Validatie voor elk documenttype en de schakelaars Ingeschakeld en Blokkeren"><figcaption><p>Validatie en blokkering per documenttype.</p></figcaption></figure>

Het tabblad **Regels en beleid** bevat van boven naar beneden: de tabel **Validatie voor elk documenttype**, de kaart **Validatie-instellingen**, de kaarten **Geaccepteerde XRechnung-versies** en **Geaccepteerde ZUGFeRD / Factur-X profielen**, de uitleg **Wat betekenen deze ernstgraden?** en de regeltabel met alle regels.

| Onderwerp | Wat het doet | Voor wie |
| --- | --- | --- |
| [Validatie-instellingen en geaccepteerde versies](validation-setup.md) | De installatiewizard, de geaccepteerde XRechnung-versies, de geaccepteerde profielen en wat elk ernstniveau betekent. | Organisatiebeheerders |
| [Ernst van regels](validation-rule-severities.md) | De regeltabel: de ernst van elke regel voor uw organisatie wijzigen. | Organisatiebeheerders |
| [Validatie voor elk documenttype](validation-per-document-type.md) | Validatie inschakelen (**Ingeschakeld**) en bepalen of een mislukte controle het document tegenhoudt (**Blokkeren**). Elke wijziging vraagt om een bevestiging. | Organisatiebeheerders |
| [Wijzigingslogboek](validation-change-log.md) | Elke wijziging van de instellingen: wanneer, wie, welke regel, van → naar. | Organisatiebeheerders |
| [Het foutscherm voor een afgewezen e-factuur](validation-error-screen.md) | Wat u ziet wanneer u een onjuiste XML uploadt: de uitleg, de foutieve regel en de volgende stap. | Iedereen die facturen verwerkt |
| [Validatierapport](validation-report.md) | Wat een gebruiker ziet wanneer een factuur mislukt: de bevindingen in begrijpelijke taal. Het opent vanuit het document, niet vanaf deze pagina. | Iedereen die facturen verwerkt |
| [Volgende stap en een document afwijzen](validation-next-step-and-reject.md) | Wat u doet nadat u het rapport hebt gelezen, downloads van het rapport en **Reject document**. | Iedereen die facturen verwerkt |
