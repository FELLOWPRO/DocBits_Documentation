# PO Verzendingsorder Instelling

## **Overzicht**

De sectie **PO Verzendingsorder** geeft een overzicht van de leverings- en factureringsstatus voor overeenkomende items van de inkooporder. Ze helpt wanneer een inkooporder in meerdere delen wordt geleverd en gefactureerd: u ziet per item hoeveel er is verzonden, hoeveel er is gefactureerd en hoeveel er nog openstaat voor facturering. Deze sectie verschijnt binnen het scherm **Inkooporder Matching** wanneer de functie is ingeschakeld.

## **Hoe in te schakelen**

Om deze functie te activeren:

1. Ga naar **Settings** → **Document Processing** → **Module** (zijbalkgroep **Documentverwerking**).
2. Open de sectie **Inkooporder** (*Afstemming en validatie van inkooporders*).
3.  Schakel de optie **PO-verzendingsorder** in.

    <div align="left"><figure><img src="../../../../.gitbook/assets/po-shipment-order-module-setting-nl.png" alt="Sectie Inkooporder onder Settings → Document Processing → Module met de schakelaar PO-verzendingsorder" width="563"><figcaption><p>Settings → Document Processing → Module → Inkooporder</p></figcaption></figure></div>

Dezelfde sectie bevat nog twee schakelaars: **PO-dashboard** voegt een dashboard voor inkooporders toe aan de navigatie, en **Verzendorder Dashboard** voegt een dashboard voor verzendorders toe dat inkomende leveringen per inkooporderregel toont.

## **Waar het verschijnt**

Eenmaal ingeschakeld, wordt de sectie PO-verzendingsorder zichtbaar in de interface Inkooporder Matching.\

<figure><img src="../../../../.gitbook/assets/docbits_settings_workflow.png" alt="DocBits Instellingen Workflow"><figcaption><p>De tabel PO-verzendingsorder in het scherm Inkooporder Matching.</p></figcaption></figure>

### **PO-verzendingsorder – Veldbeschrijvingen**

* **Item ID** Identificeert het specifieke item in de inkooporder.
* **Leveringsnummer** Referentienummer voor de zending of levering.
* **Verzonden Hoeveelheid** Hoeveelheid die is geleverd of ontvangen.
* **Gefactureerde Hoeveelheid** Hoeveelheid die al is gefactureerd.
* **Openstaande Factuurhoeveelheid** Hoeveelheid die nog openstaat voor facturering (berekend als _Verzonden Hoeveelheid - Gefactureerde Hoeveelheid_).
* **Voortgangsbalk en Percentage**
  * Toont hoeveel van de verzonden hoeveelheid is gematcht met facturen.
  * Begint bij 0% voor nieuwe inkooporders.
  * Wordt cumulatief bijgewerkt over meerdere facturen.
  * Weerspiegelt de totale voortgang van gefactureerde versus verzonden items.
* **Verwachte Leveringsdatum** De verwachte leveringsdatum voor het PO-item.
*   **Late Indicator**

    Geeft het aantal dagen weer dat de levering te laat is op basis van de **Verwachte Leveringsdatum**.
