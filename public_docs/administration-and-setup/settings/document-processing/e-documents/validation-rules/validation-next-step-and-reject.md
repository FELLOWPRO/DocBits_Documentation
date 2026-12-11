# Volgende stap en een document afwijzen

Bij handmatig afwijzen slaat DocBits de reden op zonder een e-mail te versturen. Controleer of de automatische validatie al een melding heeft verstuurd voordat u de leverancier benadert. [Notificatierouting](../notification-routing.md)

## Wat u hierna doet

<figure><img src="../../../../../.gitbook/assets/einvoice-report-next-step-nl.png" alt="Beoordeling, volgende stap en rapportacties."><figcaption><p>Beoordeling, volgende stap en rapportacties.</p></figcaption></figure>

Het blok **Assessment** zegt in één zin of de factuur conform is. Het blok **Next step** vertelt u wat u moet doen:

| Resultaat | Volgende stap |
| --- | --- |
| Minstens één **fout** | Start de verwerking opnieuw als u een instelling hebt gewijzigd. Verwerk een gecorrigeerde factuur van de leverancier als een nieuw document. |
| Alleen **waarschuwingen** | Bekijk bij een onvolledige controle eerst de code voordat u om een correctie vraagt. Een waarschuwing kan betekenen dat er regels ontbreken. [Codes in het validatierapport](validation-findings.md) |

De knoppen aan het einde van het rapport:

* **Reject document**: opent het dialoogvenster om af te wijzen (zie hieronder).
* **Report (HTML)** en **Report (XML)**: download het rapport, bijvoorbeeld om het naar de leverancier te sturen.
* **Close** (of **Back to document**): keer terug naar het document.

## Een document afwijzen

<figure><img src="../../../../../.gitbook/assets/einvoice-reject-dialog-nl.png" alt="De reden wordt ingevuld vanuit de fouten in het rapport. U kunt haar bewerken."><figcaption><p>De reden wordt ingevuld vanuit de fouten in het rapport. U kunt haar bewerken.</p></figcaption></figure>

1. Selecteer in het rapport **Reject document**.
2. Controleer de **Reason**. DocBits vult ze in vanuit de fouten in het rapport. U kunt de tekst bewerken.
3. Selecteer **Reject document** om te bevestigen. De status verandert in **Rejected**. De reden wordt als notitie opgeslagen en het rapport blijft bij het document.

Selecteer **Cancel** om het document ongewijzigd te laten.

> Alleen gebruikers die documenten mogen bewerken, zien **Reject document**. De knop is verborgen wanneer het document al is afgewezen of voltooid.

## Afwijzen vanaf het foutscherm

Het [foutscherm](validation-error-screen.md) biedt dezelfde actie als **Reject** in het vak **Next step**. Het dialoogvenster noemt het bestand, de verkoper en het factuurnummer en vertelt u dat het document de status **Rejected** krijgt met een notitie in de geschiedenis en dat de leverancier niet wordt ingelicht. Het vraagt om een reden en bevestigt met **Reject now**. Als er iets misgaat, verschijnt de melding in het dialoogvenster en kunt u het opnieuw proberen. Het vak biedt ook **Download invoice XML** (het bestand zoals ontvangen, bijvoorbeeld om het naar de leverancier terug te sturen) en **Print report**.
