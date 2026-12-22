# Mapping van leveranciersartikelnummers

## Overzicht

De **Supplier Item Number Map** is een tabel met de koppelingen tussen uw interne artikelnummers en de artikelnummers die een leverancier voor hetzelfde product gebruikt. DocBits gebruikt deze koppelingen bij de inkoopordermatching, zodat een factuurregel met het artikelnummer van de leverancier kan worden gematcht met de inkooporderregel die uw artikelnummer bevat. Als beheerder kunt u de tabel bekijken en onjuiste koppelingen verwijderen.

## Waar te vinden

Ga naar **Instellingen → Documentverwerking → Documenttypen**, selecteer het tandwielpictogram (**Meer Instellingen**) op de kaart van het documenttype en scrol naar de kaart **Supplier Item Number Map** aan het einde van de pagina, onder de inkooporderinstellingen.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-nl.png" alt="De tabel Supplier Item Number Map"><figcaption><p>De Supplier Item Number Map in de instellingen van het documenttype.</p></figcaption></figure>

## De tabel

| Kolom | Betekenis |
| --- | --- |
| **Supplier ID** | Identificatie van de leverancier. |
| **Item Number** | Uw interne artikelnummer. |
| **Supplier Item Number** | Het artikelnummer dat de leverancier voor hetzelfde product gebruikt. |
| **Action** | De koppeling verwijderen (prullenbakpictogram). |

Gebruik het zoekveld boven de tabel (**Search by column**) om een vermelding te vinden op leveranciers-ID, artikelnummer of leveranciersartikelnummer.

## Een onjuiste koppeling verwijderen

1. Zoek de vermelding met het zoekveld.
2. Klik op het prullenbakpictogram in de kolom **Action**.
3. Bevestig de melding.

De tabel kan niet ter plaatse worden bewerkt. Verwijder een koppeling wanneer die onjuist is, want een onjuiste koppeling kan ertoe leiden dat regels aan het verkeerde artikel worden gematcht. Controleer de tabel nadat een leverancier zijn artikelnummering heeft gewijzigd.

{% hint style="warning" %}
Het verwijderen van een vermelding kan vanuit deze tabel niet ongedaan worden gemaakt. Controleer het leveranciers-ID en beide artikelnummers voordat u bevestigt.
{% endhint %}

**Gerelateerde handleidingen** · [Regels voor het matchen van inkooporders](purchase-order-matching-rules.md) · [Referentie voor toleranties en PO-vergelijkingen vastleggen](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
