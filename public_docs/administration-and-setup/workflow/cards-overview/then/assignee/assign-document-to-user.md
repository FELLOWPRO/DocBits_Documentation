# Document toewijzen aan gebruiker

<figure><img src="../../../../../.gitbook/assets/workflow_card_doc_user_assign_v1-nl-nl.png" alt="Document toewijzen aan gebruiker, Versie 1" width="634"><figcaption><p>Versie 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_doc_user_assign_v2-nl-nl.png" alt="Document toewijzen aan gebruiker, Versie 2" width="634"><figcaption><p>Versie 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_doc_user_assign_v3-nl-nl.png" alt="Document toewijzen aan gebruiker, Versie 3" width="634"><figcaption><p>Versie 3</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-user/v1/nl.mp4" %}

**Video:** Kaart: Document toewijzen aan een gebruiker · 0:51 · [Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-user/v1/nl.vtt)

<details>

<summary>Transcriptie</summary>

**Document toewijzen aan een gebruiker** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-user/v1/nl.mp4#t=0.25)

De kaart Document toewijzen aan gebruiker geeft het document aan één gebruiker: kies de gebruiker. Versie drie, gekozen met het versielabel, voegt een tweede instelling toe: of een beslissingstabel in plaats daarvan de gebruiker mag kiezen.

**Beslissingsboom: eerst de gebruiker uit de tabel** · [0:21](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-user/v1/nl.mp4#t=21.75)

Met de beslissingsboom ingeschakeld neemt de kaart de eerste gebruiker die een beslissingstabelkaart eerder in de Workflow teruggaf. Gaf de tabel geen gebruiker terug, dan krijgt de gebruiker op de kaart het document. Versie twee wijst altijd de gebruiker op de kaart toe.

**Voorbeeld: goedkeurder uit de tabel, terugval op de kaart** · [0:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-assign-user/v1/nl.mp4#t=38.583)

Bijvoorbeeld: een beslissingstabel geeft de goedkeurder voor het factuurbedrag terug, en de toewijzingskaart gebruikt die. Vindt de tabel niemand, dan krijgt Alex Example de factuur.

</details>

## **Doel:**

Met de workflow-kaart **"Assign Document to User"** kunnen gebruikers een document aan een specifieke gebruiker toewijzen, wat zorgt voor soepel workflowbeheer door documenten naar de juiste persoon te routeren. Version 3 voegt de mogelijkheid toe om een beslisboom te gebruiken om de gebruikerstoewijzing dynamisch te bepalen op basis van beschikbare voorwaarden.

## **Onderdelen van de kaart:**

1. **Gebruiker**
   * **Beschrijving:** Geeft de gebruiker op aan wie het document wordt toegewezen.
   * **Details:** Er wordt een dropdownlijst van alle beschikbare gebruikers geboden om uit te selecteren. De geselecteerde gebruiker krijgt het document toegewezen voor verdere actie.

## **Aanvullende onderdelen in Version 3:**

1. **Gebruik beslissingsboom**
   * **Beschrijving:** Indien ingeschakeld, gebruikt de kaart een beslisboom om de gebruikerstoewijzing dynamisch te bepalen.
   * **Opties:**
     * **True:** Gebruikt de beslisboom voor dynamische gebruikerstoewijzing.
     * **False:** Wijst het document toe aan de geselecteerde gebruiker zonder de beslisboom te gebruiken.

## **Functionaliteit:**

* **Voorwaarde-evaluatie:**\
  De kaart voert de actie alleen uit als zowel de **"Wanneer"**- als de **"En"**-secties als true worden geëvalueerd.
* **Documenttoewijzing:**\
  De kaart wijst het document toe aan de geselecteerde gebruiker, zodat de taak naar de juiste persoon wordt gerouteerd voor actie. Dit helpt bij verantwoording en effectief documentbeheer.
* **Beslisboom (Version 3):**\
  Als de beslisboom is ingeschakeld, evalueert de kaart de binnen de boom gedefinieerde voorwaarden om de gebruiker voor documenttoewijzing dynamisch te selecteren.

## **Opzet en configuratie:**

* **Gebruiker selecteren:**\
  Kies de **gebruiker** uit de dropdownlijst aan wie het document wordt toegewezen.
* **Beslisboom gebruiken (Version 3):**\
  Schakel het gebruik van de beslisboom in of uit om de gebruiker dynamisch te selecteren.

## **Conclusie:**

De workflow-kaart **"Assign Document to User"** faciliteert efficiënte documentroutering door deze aan de geselecteerde gebruiker toe te wijzen, met de toegevoegde flexibiliteit in Version 3 om de gebruiker dynamisch te bepalen met een beslisboom. Dit zorgt voor een aanpasbaarder en efficiënter workflowproces.

<!-- workflow-card-practical-example-20261021 -->

## Praktisch voorbeeld

**Wanneer gebruiken:** Stuur facturen die handmatig moeten worden gecontroleerd naar één verantwoordelijke persoon.

**Configuratie:** Selecteer geconfigureerde gebruiker `Demo Reviewer A`.

**Verwacht resultaat en tegenvoorbeeld:** Het document is toegewezen aan die gebruiker. Bevestig de resulterende documenttoewijzing; deze kaart creëert op zichzelf geen aparte beoordelingstaak.

Dit is een illustratieve configuratie en een verwacht resultaat. Gebruik velden, gebruikers en groepen die in uw testorganisatie zijn geconfigureerd; het is geen bewering dat dit voorbeeld is uitgevoerd.

**Gerelateerde handleidingen** · [P1: Toewijzing, taken en opeenvolgende goedkeuring onderscheiden](../../../workflow-learning-path/assignment-task-sequential.md) · [Workflowlogboeken](../../../workflow-logs.md)
