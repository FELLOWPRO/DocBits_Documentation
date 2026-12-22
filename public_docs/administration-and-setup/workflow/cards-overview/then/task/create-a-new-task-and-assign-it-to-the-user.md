# Maak een nieuwe taak en wijs deze toe aan de gebruiker

<figure><img src="../../../../../.gitbook/assets/workflow_card_tasks_create_v1-nl-nl.png" alt="Maak een nieuwe taak en wijs deze toe aan de gebruiker, Versie 1" width="634"><figcaption><p>Versie 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_tasks_create_v2-nl-nl.png" alt="Maak een nieuwe taak en wijs deze toe aan de gebruiker, Versie 2" width="634"><figcaption><p>Versie 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_tasks_create_v3-nl-nl.png" alt="Maak een nieuwe taak en wijs deze toe aan de gebruiker, Versie 3" width="634"><figcaption><p>Versie 3</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_tasks_create_v4-nl-nl.png" alt="Maak een nieuwe taak en wijs deze toe aan de gebruiker, Versie 4" width="634"><figcaption><p>Versie 4</p></figcaption></figure>

## **Doel**

De workflow-kaart **"Taak of melding maken"** stroomlijnt taakbeheer en meldingen binnen workflows. Afhankelijk van de versie kan de kaart taken aanmaken, meldingen verzenden en aanvullende functionaliteit benutten, zoals beslisbomen voor dynamische verwerking.

## **Onderdelen van de kaart**

1. **Titel**
   * **Beschrijving**: Definieert de titel van de taak of melding die wordt aangemaakt.
   * **Details**: De titel biedt een duidelijke en beknopte identifier voor de taak of melding.
2. **Beschrijving**
   * **Beschrijving**: Biedt details over de taak of melding.
   * **Details**: Helpt het doel of de context van de taak of melding voor de toegewezen gebruiker te verduidelijken.
3. **Prioriteit**
   * **Beschrijving**: Stelt het urgentieniveau voor de taak in.
   * **Opties**:
     * **High**: Vereist onmiddellijke aandacht.
     * **Middelmatig**: Belangrijk maar niet urgent.
     * **Low**: Kan later worden afgehandeld.
4. **Toegewezen gebruiker**
   1. **Beschrijving**: Geeft de gebruiker op aan wie de taak wordt toegewezen.
   2. **Details**: Gebruikers worden geselecteerd uit een dropdownlijst van beschikbaar personeel.
5. **E-mailmelding**
   * **Beschrijving**: Bepaalt of de toegewezen gebruiker een e-mailmelding ontvangt.
   * **Opties**:
     * **True**: Verzendt een e-mailmelding naar de gebruiker.
     * **False**: Er wordt geen e-mailmelding verzonden.

## Aanvullende onderdelen **in Version 3 en Version 4**

1. **Beslissingsboom (alleen versie 3)**
   * **Beschrijving**: Maakt het gebruik van een beslisboom voor dynamische taakaanmaak mogelijk.
   * **Opties**:
     * **True**: Activeert verwerking via de beslisboom.
     * **False**: Schakelt verwerking via de beslisboom uit.
2. **Taak of melding (alleen versie 4)**
   * **Beschrijving**: Maakt de selectie mogelijk tussen het aanmaken van een taak of een melding.
   * **Opties**:
     * **Taak**: Maakt een taak aan.
     * **Notification**: Maakt een melding aan in plaats van een taak.

## **Functionaliteit:**

* **Voorwaarde-evaluatie**:\
  Deze kaart wordt alleen getriggerd als aan de voorwaarden in de **"Wanneer"**- en **"En"**-secties wordt voldaan.
* **Aanmaak van taak of melding**:
  * Versions 2 en 3: Er wordt een taak aangemaakt met de opgegeven titel, beschrijving, prioriteit en toegewezen gebruiker.
  * Version 4: Maakt het aanmaken van ofwel een taak ofwel een melding mogelijk.
* **Dynamische toewijzing**:
  * In Version 3 bepaalt de beslisboom dynamisch de gebruiker aan wie de taak wordt toegewezen op basis van workflow-parameters.
* **E-mailmelding**:\
  Verzendt een e-mail naar de toegewezen gebruiker als de meldingsoptie is ingeschakeld.

## **Opzet en configuratie:**

1. **Versie selecteren**: Kies de versie van de kaart op basis van de vereiste functionaliteit:
   * Version 2: Basistaakaanmaak met handmatige gebruikerstoewijzing en e-mailmeldingen.
   * Version 3: Bevat beslisboomfunctionaliteit voor dynamische gebruikerstoewijzing.
   * Version 4: Voegt de mogelijkheid toe om een melding aan te maken in plaats van een taak.
2. **Taakdetails invoeren**: Geef de titel, beschrijving en prioriteit van de taak of melding op.
3. **Gebruiker toewijzen**:
   * Voor Versions 2 en 4: selecteer handmatig een gebruiker uit de dropdownlijst.
   * Voor Version 3: schakel de beslisboom in om de toegewezen gebruiker dynamisch te bepalen.
4. **E-mailmelding inschakelen**: Geef op of de toegewezen gebruiker een e-mailmelding moet ontvangen.
5. (Voor Version 4) **Taak of melding kiezen**: Geef aan of er een taak of melding moet worden aangemaakt.

## **Conclusie:**

De workflow-kaart **"Taak of melding maken"** is een veelzijdig hulpmiddel voor het beheren van taken en meldingen. Door dynamische gebruikerstoewijzing via beslisbomen te ondersteunen en opties voor het aanmaken van taken of meldingen te bieden, verbetert hij de aanpasbaarheid van de workflow en de efficiëntie van de samenwerking.

<!-- workflow-card-practical-example-20261021 -->

## Praktisch voorbeeld

**Wanneer gebruiken:** Geef één recensent een expliciet actie-item.

**Configuratie:** Selecteer `Demo Reviewer A`, titel `Review invoice`, beschrijving en prioriteit.

**Verwacht resultaat en tegenvoorbeeld:** De geselecteerde gebruiker ontvangt de nieuwe taak. Bevestig de taaktitel en de toegewezen persoon; de taak moet nog worden voltooid door de recensent.

Dit is een illustratieve configuratie en een verwacht resultaat. Gebruik velden, gebruikers en groepen die in uw testorganisatie zijn geconfigureerd; het is geen bewering dat dit voorbeeld is uitgevoerd.

**Gerelateerde handleidingen** · [P1: Toewijzing, taken en opeenvolgende goedkeuring onderscheiden](../../../workflow-learning-path/assignment-task-sequential.md) · [Workflowlogboeken](../../../workflow-logs.md)
