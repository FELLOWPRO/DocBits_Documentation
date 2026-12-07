# Status van documentinkooporder bijwerken

**Status van documentinkooporder bijwerken** houdt de inkoopordestatus die op het dashboard wordt getoond gelijk met de order. Wanneer de status van de gekoppelde inkooporder verandert, verandert de waarde **PO Status** van het document mee, zodat gebruikers op het dashboard kunnen zien of de order nog open, ontvangen of gesloten is zonder het document te openen.

De schakelaar wordt per documenttype ingesteld. Om de PO-status op het dashboard te zien, moet het veld ook beschikbaar zijn en als kolom zichtbaar zijn.

U heeft beheerderstoegang nodig om documenttype-instellingen te bewerken. Een inkooporder moet aan het document zijn gekoppeld voordat de status kan worden bijgewerkt.

## De instelling inschakelen

1. Open **Instellingen → Documentverwerking → Documenttypen**.
2. Zoek het documenttype dat wordt gebruikt voor de aan de PO gekoppelde documenten, zoals **Factuur**, en selecteer het tandwiel op de kaart om **Meer Instellingen** te openen.
3. Vouw **Inkooporder** uit. Zoek **Status van documentinkooporder bijwerken** en zet deze aan. Het help-pictogram ernaast legt de optie in de applicatie uit.

<figure><img src="../../../../../../.gitbook/assets/dbdc699-document-types-nl-20261011.png" alt="Pagina Documenttypen met de kaart Factuur en het tandwiel voor Meer Instellingen"><figcaption>Open de instellingen van het documenttype dat u gebruikt.</figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/dbdc699-po-settings-nl-20261011.png" alt="Sectie Inkooporder van Meer Instellingen met de schakelaar Status van documentinkooporder bijwerken"><figcaption>De schakelaar voor statusupdates in de Inkooporder-instellingen.</figcaption></figure>

## Een PO-status op het dashboard tonen

1. Ga terug naar het dashboard en selecteer het tandwiel boven de documenttabel.
2. Open **Kolommeninstellingen** in het menu **Geavanceerde instellingen**.
3. Selecteer **Veld toevoegen vanuit documenttype**, kies het documenttype en zoek naar **PO Status**. Als dat veld beschikbaar is, selecteert u het, kies **Aan zichtbare kolommen toevoegen** en selecteer daarna **Gereed**.

Het kolomvenster bevat **Verborgen kolommen** en **Zichtbare kolommen**. Gebruik de pijlen om een geselecteerde kolom ertussen te verplaatsen. Zie [Documentkolommen wijzigen](../../../../../../end-user-and-partner-section/end-user-section/dashboard/change-document-columns.md) voor de volledige kolomgids. Als **PO Status** ontbreekt voor het geselecteerde type, vraag dan een beheerder om het veld en de lookup-configuratie te controleren; de weergaveschakelaar alleen maakt een ontbrekend veld niet aan.

<figure><img src="../../../../../../.gitbook/assets/dbdc699-dashboard-columns-nl-20261011.png" alt="Kolommeninstellingen-dialoogvenster van het dashboard met Verborgen kolommen, Zichtbare kolommen en Veld toevoegen vanuit documenttype"><figcaption>Kies welke kolommen op het dashboard verschijnen.</figcaption></figure>

## De inkooporder-lookup controleren

In **Instellingen → Documentverwerking → Documenttypen → Velden → Mastergegevensinstellingen** vouwt u **Stamgegevens opzoeken** en vervolgens **Purchase Order Header** uit. Controleer of de vereiste PO-veldtoewijzing bestaat en of de betreffende lookup **Automatische Trigger** heeft wanneer een automatische lookup nodig is. De onderstaande schermafbeelding toont de configuratielijst. Een rood kruis betekent dat **Automatische Trigger** voor die rij is uitgeschakeld.

<figure><img src="../../../../../../.gitbook/assets/dbdc699-lookup-po-header-nl-20261011.png" alt="Order Header Lookup-configuratie met de status Zoekbaar en Automatische Trigger per veld"><figcaption>Controleer de werkelijke lookup-rijen voor het documenttype.</figcaption></figure>

Voor hulp bij het instellen van een lookup, zie [Fuzzy Data Configuration with Master Data](../../../../../setup/document-types/fuzzy-data-configuration-with-master-data.md).

## Controleren met een bekend document

Gebruik een document dat aan een testinkooporder is gekoppeld. Wijzig de status van die inkooporder via uw normale proces, ververs het dashboard en controleer de kolom **PO Status** van het document. Als de status niet wordt bijgewerkt, controleer dan de PO-koppeling van het document, de lookup-configuratie en of het veld aan het dashboard is toegevoegd.
