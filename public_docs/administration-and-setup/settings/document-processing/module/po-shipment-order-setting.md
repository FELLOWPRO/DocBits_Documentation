# PO Verzendingsorder Instelling

## **Overzicht**

De sectie **PO Shipment Order** geeft een overzicht van de leverings- en factureringsstatus voor overeenkomende items van de inkooporder. Ze helpt wanneer een inkooporder in meerdere delen wordt geleverd en gefactureerd: u ziet per item hoeveel er is verzonden, hoeveel er is gefactureerd en hoeveel er nog openstaat voor facturering. Deze sectie verschijnt binnen het scherm **Purchase Order Matching** wanneer de functie is ingeschakeld.

## **Hoe in te schakelen**

Om deze functie te activeren:

1. Ga naar **Settings** → **Module** → **Order & Finance** (zijbalkgroep **Documentverwerking**). Alleen beheerders kunnen deze pagina openen.
2. Open de kaart **Purchase Order** (*PO Matching & Validation*); ze is open zodra u de pagina opent.
3.  Zet de schakelaar **PO Shipment Order** aan. Hij wordt direct opgeslagen en geldt voor de hele organisatie.

    <div align="left"><figure><img src="../../../../.gitbook/assets/po-shipment-order-module-setting-nl.png" alt="Sectie Purchase Order onder Settings → Document Processing → Module met de schakelaar PO Shipment Order" width="563"><figcaption><p>Settings → Document Processing → Module → Purchase Order</p></figcaption></figure></div>

De schakelaar voegt alleen het paneel **PO Shipment Order** toe aan het scherm Purchase Order Matching; hij wijzigt geen gegevens en heeft geen invloed op de export. Het paneel heeft leveringsgegevens uit uw ERP nodig en blijft zonder die gegevens leeg. Dezelfde kaart bevat twee verwante schakelaars die er onafhankelijk van werken: **PO dashboard** voegt een dashboard Purchase Order toe aan het linkermenu en **Shipment Order Dashboard** voegt een dashboard Shipment Order toe aan het linkermenu.

## **Waar het verschijnt**

Eenmaal ingeschakeld, wordt de sectie PO Shipment Order zichtbaar in de interface Purchase Order Matching.

<figure><img src="../../../../.gitbook/assets/PO-Shipment-Order-1.jpg" alt="Tabel PO Shipment Order met verzonden, gefactureerde en openstaande hoeveelheid, een voortgangsbalk van 76 procent en de leveringsdatum"><figcaption><p>De tabel PO Shipment Order in het scherm Purchase Order Matching.</p></figcaption></figure>

### **PO Shipment Order – Veldbeschrijvingen**

* **Item ID**\
  Identificeert het specifieke item in de inkooporder.
* **Delivery Number**\
  Referentienummer voor de zending of levering.
* **Shipped Quantity**\
  Hoeveelheid die is geleverd of ontvangen.
* **Invoiced Quantity**\
  Hoeveelheid die al is gefactureerd.
* **Invoice Open Quantity**\
  Hoeveelheid die nog openstaat voor facturering (berekend als _Shipped Quantity – Invoiced Quantity_).
* **Voortgangsbalk en percentage**
  * Toont hoeveel van de verzonden hoeveelheid met facturen is gematcht.
  * Begint bij 0% voor nieuwe inkooporders.
  * Wordt cumulatief bijgewerkt over meerdere facturen.
  * Weerspiegelt de totale voortgang van gefactureerde versus verzonden items.
* **Promised Delivery Date**\
  De verwachte leveringsdatum voor het PO-item.
*   **Late Indicator**

    Geeft het aantal dagen weer dat de levering te laat is op basis van de **Promised Delivery Date**.
