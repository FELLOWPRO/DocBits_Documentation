# Volgende stap en een document afwijzen

> Sommige interfaceteksten zijn in deze versie nog Engels of onjuist vertaald. De handleiding legt de betekenis uit; de schermafbeeldingen tonen de ongewijzigde interface.

Nadat u het [validatierapport](validation-report.md) hebt gelezen, vertelt het rapport u wat u moet doen. U kunt het document ook afwijzen.

## Wat u hierna doet

<figure><img src="../../../../../.gitbook/assets/einvoice-report-next-step-nl.png" alt="Beoordeling, volgende stap en rapportacties."><figcaption><p>Beoordeling, volgende stap en rapportacties.</p></figcaption></figure>

Het blok **Assessment** zegt in één zin of de factuur conform is. Het blok **Next step** vertelt u wat u moet doen:

| Resultaat | Volgende stap |
| --- | --- |
| Minstens één **fout** | Vraag de afzender om een gecorrigeerde factuur, of wijs het document af. Een gecorrigeerde factuur is een nieuw document. |
| Alleen **waarschuwingen** | U kunt met het document doorgaan. |

De knoppen aan het einde van het rapport:

* **Reject document**: opent het dialoogvenster om af te wijzen (zie hieronder).
* **Report (HTML)** en **Report (XML)**: download het rapport, bijvoorbeeld om het naar de leverancier te sturen.
* **Close** (of **Back to document**): keer terug naar het document.

## Een document afwijzen

<figure><img src="../../../../../.gitbook/assets/einvoice-reject-dialog-nl.png" alt="Dialoogvenster voor het afwijzen van de fictieve factuur. De afwijzing is geannuleerd."><figcaption><p>Dialoogvenster voor het afwijzen van de fictieve factuur. De afwijzing is geannuleerd.</p></figcaption></figure>

1. Selecteer in het rapport **Reject document**.
2. Controleer de **Reason**. DocBits vult ze in vanuit de fouten in het rapport. U kunt de tekst bewerken.
3. Selecteer **Reject document** om te bevestigen. De status verandert in **Rejected**. De reden wordt als notitie opgeslagen en het rapport blijft bij het document.

Selecteer **Cancel** om het document ongewijzigd te laten.

> Alleen gebruikers die documenten mogen bewerken, zien **Reject document**. De knop is verborgen wanneer het document al is afgewezen of voltooid.

## Afwijzen vanaf het foutscherm

Het [foutscherm](validation-error-screen.md) biedt dezelfde actie als **Reject** in het vak **Next step**. Het dialoogvenster noemt het bestand, de verkoper en het factuurnummer en vertelt u dat het document de status **Rejected** krijgt met een notitie in de geschiedenis en dat de leverancier niet wordt ingelicht. Het vraagt om een reden en bevestigt met **Reject now**. Als er iets misgaat, verschijnt de melding in het dialoogvenster en kunt u het opnieuw proberen. Het vak biedt ook **Download invoice XML** (het bestand zoals ontvangen, bijvoorbeeld om het naar de leverancier terug te sturen) en **Print report**.
