# Bevestigde leverdatum

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v2.png" alt="Workflow card Compare with Purchase Order: Confirmed delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 2" width="634"><figcaption><p>Versie 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v3.png" alt="Workflow card Compare with Purchase Order: Delivery Date Type delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 3" width="634"><figcaption><p>Versie 3</p></figcaption></figure>

## **Doel**

Deze kaart vergelijkt bevestigde leverdata op facturen of verzenddocumenten met de geaccepteerde leverdata in een stamgegevens-lookuptabel.

## **Onderdelen van de kaart**

1. **Operator**
   * **Description:** Bepaalt de voorwaarde voor het vergelijken van de bevestigde leverdatum met de geaccepteerde leverdatum.
   * **Options:**
     * **Is:** Bevestigt dat de leverdatum overeenkomt met de geaccepteerde leverdatum in de stamgegevens.
     * **Is Not:** Zorgt ervoor dat de leverdatum niet overeenkomt met de geaccepteerde leverdatum in de stamgegevens.
2. **Master Data Table Lookup**
   * **Description:** Geeft de referentietabel op met de geaccepteerde leverdata voor de vergelijking.
   * **Detail:** De tabel wordt bepaald door de parameter **Master Data Table** en kan aanvullende metadata bevatten, zoals bestelnummers of leveringsregio's.

## **Werking**

* **Date Comparison:** Het systeem vergelijkt de bevestigde leverdatum van de factuur of het verzenddocument met de geaccepteerde leverdatum in de opgegeven stamgegevens-lookuptabel.
* **Action Execution:** Op basis van het vergelijkingsresultaat kan de kaart vervolgacties activeren, zoals meldingen.

## **Instellingen en configuratie**

* Om deze kaart te configureren, selecteren gebruikers het veld dat de bevestigde leverdatum in het document vertegenwoordigt en geven zij de stamgegevens-lookuptabel op met de geaccepteerde leverdata. Vervolgens wordt een operator gekozen die bepaalt hoe de twee datums moeten worden vergeleken (bijvoorbeeld **Is** of **Is Not**).

## **Voorbeeldscenario**

* Een factuur vermeldt een bevestigde leverdatum van 10 juni, terwijl de stamgegevens-lookuptabel een geaccepteerde leverdatum van 15 juni aangeeft. Met de operator **Is Not** markeert de kaart het verschil voor controle, zodat het logistiekteam de oorzaak kan onderzoeken en de planning kan bijstellen.

**Gerelateerde handleidingen** · [Tolerantie en PO-referentierichting expliciet maken](../../../workflow-learning-path/tolerances-and-po.md) · [PO Matching-kaarten: complete gids](../../po-matching-complete-guide.md)
