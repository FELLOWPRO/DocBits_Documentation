# Annotatiemodus

Met de annotatiemodus plaatst u tijdens de validatie notities rechtstreeks op een document. U kunt een notitie bewerken, verplaatsen of verwijderen voordat u een geannoteerde PDF downloadt. Uw beheerder moet de functie eerst voor de organisatie inschakelen. Bevat een document annotaties, dan worden ze meegestuurd bij het **exporteren naar IDM**.

## Annotatiemodus inschakelen

Een beheerder opent **Settings → Document Processing → Module → Document Integration → Document Type** en schakelt **Annotation Mode** in. Ziet u tijdens de validatie de annotatieknop niet, vraag dan een beheerder deze instelling en uw toegang te controleren.

<figure><img src="../../../../.gitbook/assets/dbdc-123-annotation-settings-en-20261101.png" alt="Huidige Engelse sectie Document Type met Workflow Builder en Annotation Mode ingeschakeld"><figcaption><p><em>Afbeelding · Engels</em> — De kaart Document Type onder Settings → Document Processing → Module → Document Integration. In dit voorbeeld is Annotation Mode ingeschakeld.</p></figcaption></figure>

{% embed url="https://youtu.be/ay0gGtwlqRE" %}
DocBits Annotation Mode Tutorial: Add Notes in Validation & Download With/Without Annotations
{% endembed %}

## Een notitie toevoegen tijdens de validatie

1. Open het document in het [validatiescherm](../../../../end-user-and-partner-section/end-user-section/validation-screen/README.md).
2. Selecteer de **spraakballon** in de werkbalk aan de rechterkant. De tooltip zegt **Activate annotation-mode**. Selecteer hem nogmaals om de annotatiemodus te verlaten.
3. Sleep over het deel van de PDF waar de notitie moet komen. Naast het geselecteerde gebied verschijnt een kleine werkbalk.
4. Selecteer de **pen** om **Create/Edit Annotation** te openen. Voer de notitie in bij **Annotation-Text**. U kunt lettertype en grootte kiezen, **vet** of *cursief* gebruiken en de **Text-Color** instellen. **Cancel** sluit de dialoog zonder de tekst toe te passen; **Save** past de tekst toe op de geselecteerde annotatie.
5. Gebruik de **diskette**-knop op de annotatiewerkbalk om uw wijziging op te slaan. Gebruik de **prullenbak**-knop om de annotatie te verwijderen als ze niet meer nodig is.

<figure><img src="../../../../.gitbook/assets/annotation-mode-toolbar-en.png" alt="Spraakballonknop in de validatiewerkbalk om de annotatiemodus te openen"><figcaption><p><em>Afbeelding · Engels</em> — Open de annotatiemodus via de validatiewerkbalk.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-edit-toolbar-en.png" alt="Annotatiewerkbalk met pen om te bewerken, diskette om op te slaan en prullenbak om te verwijderen"><figcaption><p><em>Afbeelding · Engels</em> — De werkbalk verschijnt nadat u een gebied op de PDF hebt geselecteerd.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-dialog-en.png" alt="Dialoog Create/Edit Annotation met lettertype, grootte, vet, cursief, tekstkleur, tekstvak, Cancel en Save"><figcaption><p><em>Afbeelding · Engels</em> — Schrijf en opmaak de notitie in de annotatiedialoog.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-dialog-filled-en.png" alt="Annotatiedialoog met de voorbeeldtekst Please check this amount entered before saving"><figcaption><p><em>Afbeelding · Engels</em> — Controleer de notitie voordat u Save selecteert.</p></figcaption></figure>

## Een bestaande notitie beheren

Selecteer in de annotatiemodus een notitie om de bijbehorende werkbalk te tonen. Gebruik de **pen** om tekst of opmaak te wijzigen, sleep de geselecteerde notitie om haar te verplaatsen of gebruik de **prullenbak** om haar te verwijderen. U kunt in hetzelfde document meerdere annotaties maken. Annotaties zijn alleen zichtbaar zolang de annotatiemodus is ingeschakeld en verschijnen op de PDF nadat ze zijn opgeslagen. De spraakballonknop laat niet zien of een document al notities heeft; schakel de annotatiemodus in om ze te zien.

<figure><img src="../../../../.gitbook/assets/annotation-mode-saved-en.png" alt="Opgeslagen Engelse voorbeeldnotitie op een synthetische factuur met knoppen voor bewerken, opslaan en verwijderen eronder"><figcaption><p><em>Afbeelding · Engels</em> — Een opgeslagen notitie blijft in de annotatiemodus zichtbaar op het document.</p></figcaption></figure>

Annotaties zijn ook beschikbaar tijdens de [documentgoedkeuring](../../global-settings/document-types/more-settings/approval/README.md), waar u ze kunt bekijken, toevoegen en wijzigen. Voor de uitvoer via Infor IDM, zie [Exporteren naar IDM](../../../../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md).

## De originele of geannoteerde PDF downloaden

Open op het **Dashboard** het actiemenu met de drie puntjes van het document. Kies **Download** voor de originele PDF of **Download annotated PDF** voor de versie met opgeslagen notities. De geannoteerde optie verschijnt nadat een annotatie is opgeslagen. Het menu biedt ook **Validate** (het validatiescherm openen), **Assign to** (een persoon kiezen), **Document flow** (de [documentstroom](../../../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) bekijken), **Restart** (het document opnieuw verwerken), **Document Logs** (activiteit bekijken) en **Delete** (het document verwijderen). Gebruik deze acties alleen als u het document wilt wijzigen of inspecteren. Alle opties, hun voorwaarden en effecten worden uitgelegd in [Rijacties](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md).

<figure><img src="../../../../.gitbook/assets/annotation-mode-download-menu-en.png" alt="Actiemenu op het dashboard met Download voor de originele PDF en Download annotated PDF voor de opgeslagen notities"><figcaption><p><em>Afbeelding · Engels</em> — Kies in het actiemenu van het document de PDF-versie die u nodig hebt.</p></figcaption></figure>
