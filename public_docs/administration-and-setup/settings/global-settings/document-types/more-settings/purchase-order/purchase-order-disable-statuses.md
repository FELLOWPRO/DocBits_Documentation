# PO-uitschakelstatussen

## **Overzicht**

De instelling **PO-uitschakelstatussen** bepaalt welke statussen van inkooporderregels van het matchen worden uitgesloten. Een regel met een uitgeschakelde status wordt in het matchingscherm doorgehaald weergegeven en kan niet naar een match worden gesleept. Gebruik de instelling om te voorkomen dat facturen worden gematcht met regels die uw proces als afgesloten beschouwt, bijvoorbeeld geannuleerde of verwijderde regels.

De selectie geldt per documenttype. Standaard is er geen status geselecteerd, dus elke regel kan worden gematcht.

## **Activatiestappen**

1. Open **Instellingen → Documenttypen**.
2. Klik op het tandwiel **Meer instellingen** rechtsboven op de kaart **Factuur**.

<figure><img src="../../../../../../.gitbook/assets/doc-type-invoice-0101-nl.png" alt="Kaart ‘Factuur’ met het tandwiel ‘Meer instellingen’ rechtsboven" width="800"><figcaption><p>Het tandwiel opent de instellingen voor dit documenttype.</p></figcaption></figure>

3. Open het accordeon **Inkooporder** en zoek **PO-uitschakelstatussen**.

<figure><img src="../../../../../../.gitbook/assets/doc-type-field-0101-nl.png" alt="Veld ‘PO-uitschakelstatussen’ met de knop ‘Toepassen’" width="800"><figcaption><p>Selecteer de statussen die u van matching wilt uitsluiten.</p></figcaption></figure>

### **Hoe u een uitgeschakelde inkooporder herkent**

In het [PO-matchingscherm](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) wordt een regel waarvan de status is uitgeschakeld doorgehaald weergegeven en kan hij niet naar een match worden gesleept. Als een regel niet kan worden gematcht, vergelijk dan de status ervan met de lijst met uitgeschakelde statussen van het documenttype.

<figure><img src="../../../../../../.gitbook/assets/po-disabled-row-historical-strike-strokes-masked-20261102.png" alt="Geannuleerde inkooporderregel doorgehaald weergegeven"><figcaption><p>Een inkooporderregel met de status Geannuleerd wordt doorgehaald weergegeven en kan niet worden gematcht. Identificatiegegevens en nummers zijn verborgen.</p></figcaption></figure>

### **Hoe u het instelt**

1. Klik op het veld **PO-uitschakelstatussen** om de beschikbare statussen te openen.
2. Selecteer de selectievakjes van de statussen die uw proces van het matchen uitsluit. Wis een selectievakje om die status uit de selectie te verwijderen.

<figure><img src="../../../../../../.gitbook/assets/doc-type-options-0101-nl.png" alt="Lijst ‘PO-uitschakelstatussen’ met elf statussen en geen aangevinkte vakjes" width="290"><figcaption><p>Vink alleen de uit te sluiten statussen aan en bevestig met ‘Toepassen’.</p></figcaption></figure>

3. Klik op **Toepassen** om de selectie voor dit documenttype op te slaan. Alleen het openen van de dropdown slaat geen wijziging op.

**Beschikbare statussen**

Dit zijn de statussen van de inkooporderregel zoals uw ERP ze aanlevert. Meestal worden de statussen uitgeschakeld die betekenen dat de order niet meer kan worden gefactureerd, zoals Geannuleerd, Verwijderd of Gesloten. Statussen zoals Open of Gedeeltelijk ontvangen blijven normaal ingeschakeld, omdat facturen daartegen worden gematcht.

* Geannuleerd
* Verwijderd
* Gefactureerd
* Open
* Gedeeltelijk gefactureerd
* Gedeeltelijk ontvangen
* Ontvangen
* Afgewezen
* Niet goedgekeurd
* Uitstel
* Gesloten
