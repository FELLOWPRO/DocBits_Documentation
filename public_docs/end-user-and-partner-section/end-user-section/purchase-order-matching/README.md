# Inkooporder Matching Scherm

[Een factuur in 5 minuten controleren](../../../practice/invoice-check.md) · [Hulp per probleem](../../../practice/diagnosis.md) · [Documentstatus](../dashboard/document-status.md)

**Afwijkende inkooporder** · Controleer nummer, leverancier en eenheid. Van 118 EUR blijft na koppeling van 50 EUR nog 68 EUR open. [Senior consultant · afwijking bij een inkooporder](../../../practice/50-cases.md#chat-4)

Gebruik **PO Matching** om de inkooporderregels die voor een document zijn geladen te vergelijken met de geëxtraheerde factuurregels. De inkoopordergegevens kunnen afkomstig zijn uit een ERP-integratie of een andere geconfigureerde import. Het scherm toont het document naast de twee tabellen, zodat u nummers, hoeveelheden, prijzen en verschillen kunt controleren voordat u opslaat of exporteert.

## Factuurregels aan een inkooporder koppelen

De rondleiding begint met een herkend inkoopordernummer en drie gekoppelde factuurregels. Daarna volgen handmatig zoeken als uitzondering, een opzettelijk verkeerde koppeling, een gedeeltelijke match, automatisch matchen en opslaan. Controleer het resultaat na het opnieuw laden; het opslaan van een match keurt de factuur niet goed en exporteert haar ook niet.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/nl.mp4" %}

[Bekijk de video met ondertitels](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/nl.html)

{% hint style="info" %}
De opname gebruikt synthetische testgegevens met drie geëxtraheerde factuurregels en de bijbehorende inkooporder. Papier, archiefdozen en levering bedragen samen EUR 118 netto. De volledige match toont EUR 118 gematcht en niets open.
{% endhint %}

<figure><img src="../../../.gitbook/assets/po-practice-v4-full-nl.png" alt="Volledige match: alle drie de factuurregels zijn gekoppeld, met EUR 118 gematcht en EUR 0 open."><figcaption><p>Volledige match: alle drie de factuurregels zijn gekoppeld, met EUR 118 gematcht en EUR 0 open.</p></figcaption></figure>

## Een inkooporder vinden en inspecteren

1. Open de factuur in **PO Matching**. Als het inkoopordernummer wordt herkend, laadt DocBits de bijbehorende order. Gebruik handmatig zoeken wanneer het nummer ontbreekt of wanneer u een andere order wilt bekijken.
2. Selecteer het filterpictogram naast het zoekvak voor **Keyword**, **Supplier**, **Status**, **Order Status**, datums, bedragbereik, sortering en het aantal weer te geven records. Selecteer **More** voor aanvullende criteria. Selecteer **Apply** om te zoeken of **Clear** om de filters te resetten.
3. Selecteer een inkoopordernummer boven de tabel om de regels ervan te bekijken. Het ververspictogram naast het nummer herlaadt de gegevens van die order. Een herlading kan afhangen van de geconfigureerde integratie.
4. Vergelijk elke inkooporderregel met de factuur en de geëxtraheerde tabel. De **+** opent bestaande matchdetails; hij koppelt de regel niet zelf aan de factuur.

<figure><img src="../../../.gitbook/assets/po-practice-v4-search-nl.png" alt="Handmatig zoeken toont de drie regels van de testinkooporder. Gebruik zo nodig de filters; een herkend ordernummer vereist geen tweede zoekopdracht."><figcaption><p>Handmatig zoeken toont de drie regels van de testinkooporder. Gebruik zo nodig de filters; een herkend ordernummer vereist geen tweede zoekopdracht.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/po-practice-v4-partial-nl.png" alt="Gedeeltelijke match: papier is voor EUR 50 gematcht; EUR 68 staat nog open. Een gedeeltelijke match betekent geen vaste grens van vijftig procent."><figcaption><p>Gedeeltelijke match: papier is voor EUR 50 gematcht; EUR 68 staat nog open. Een gedeeltelijke match betekent geen vaste grens van vijftig procent.</p></figcaption></figure>

## Regels koppelen en het resultaat controleren

Wanneer beide tabellen regels bevatten, koppelt u een factuurregel aan de bijbehorende inkooporderregel door hem te slepen, of u gebruikt de matchacties in het contextmenu van de regel. **Auto Match** probeert geschikte regels te koppelen op basis van de regels van uw organisatie. Controleer het resultaat voordat u opslaat: een overeenkomend artikelnummer alleen bewijst niet dat hoeveelheid, prijs of leveringsvoorwaarden overeenkomen. Zie [Hulpmiddelen voor PO Matching](purchase-order-matching-tools.md) voor de werkbalk, kolombesturing en handmatige acties, en [Sneltoetsen](keyboard-shortcuts.md) voor toetsenbordacties.

Als een document niet is gematcht, leest u de reden die boven het inkoopordergebied wordt getoond. Er kan staan dat het PO-nummer ontbreekt, de order niet is gevonden, de regels niet beschikbaar zijn of de factuur geen geëxtraheerde regels heeft. Corrigeer het document of de configuratie die die reden aangeeft. Een beheerder kan de [matchregels](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md) en de [tabelextractie](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) controleren wanneer er geen factuurregels verschijnen.

Veelvoorkomende meldingen en vervolgstappen:

| Wat u ziet | Wat u controleert |
| --- | --- |
| Geen inkoopordernummer | Voer het PO-nummer op het document in of corrigeer het, en sla daarna op. |
| Er is geen inkooporder gevonden | Controleer het nummer en of de order in deze organisatie is geïmporteerd. |
| De order is gevonden maar niet gekoppeld | Probeer **Auto Match**, of koppel de regels handmatig nadat u beide tabellen hebt gecontroleerd. |
| Geen enkele orderregel komt overeen | Vergelijk de factuurwaarden met de order en controleer de Matching history. |
| Geen factuurregelposten | Controleer de [tabelextractie](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) voordat u probeert te matchen. |
| Geen openstaande orderregels | Controleer de [statussen van geconsumeerde regels](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) en de uitgesloten statussen. |

{% hint style="warning" %}
Opslaan kan het matchen opnieuw starten na een gewijzigd of nieuw gedetecteerd PO-nummer. Controleer het getoonde resultaat na het opslaan. Als een match niet kan worden opgeslagen, leest u de fout die op het scherm wordt getoond en vraagt u een beheerder de [transformatieregels](../../../administration-and-setup/settings/global-settings/document-types/transformation-rules/README.md) en de [matchregels](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md) te controleren.
{% endhint %}

Gebruik **Matching history** (klokpictogram, voor zover uw machtigingen dat toestaan) om te bekijken hoe een eerdere match tot stand is gekomen. Het is een alleen-lezen weergave. U kunt nagaan welke regels zijn uitgevoerd en waarom een kandidaat niet matchte; het openen van de geschiedenis exporteert het document niet.

### Meer dan één regel per match

Eén factuurregel kan met meerdere orderregels overeenkomen, of andersom, wanneer uw matchregels dat toestaan. Open de **+**-details op een regel om een bestaande multi-match te bekijken. Controleer de gecombineerde hoeveelheid en prijs, niet slechts één regel. Een leeg detailpaneel betekent dat er geen multi-match te bekijken is. Zie [Hulpmiddelen voor PO Matching](purchase-order-matching-tools.md) voor het wijzigen van koppelingen.

### Hoeveelheden, verschillen en kortingen

Afhankelijk van de configuratie kan het matchen de bestelde, ontvangen of resterende leveringshoeveelheid vergelijken, evenals de eenheidsprijs, het artikelnummer en andere gekoppelde velden. Een verschil kan worden geaccepteerd als het documenttype een geconfigureerde tolerantie heeft. Controleer het getoonde verschil voordat u het accepteert. De [tolerantie-instellingen](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) en de [kortinghandleiding](../review-quote-details/discounts.md) lichten deze gevallen toe.

Het totalengebied helpt, wanneer beschikbaar, het nettobedrag van de factuur af te stemmen op de gematchte regels en kosten. Als er een **Unsettled amount** overblijft, bekijkt u de afzonderlijke regelwaarden en elk [kostenelement](../../../administration-and-setup/settings/document-processing/classification-and-extraction/table-extraction-for-costing-element.md) vóór de export.

## Totalen controleren en opslaan

Bekijk het factuurvoorbeeld aan de rechterkant en vergelijk de regeltotalen en eventuele kosten. Voor een volledige uitleg van de acties in de bovenste werkbalk, zie [Hulpmiddelen voor PO Matching](purchase-order-matching-tools.md). Selecteer **Save** nadat u matches hebt gewijzigd. Selecteer **Export** pas nadat u het document en het matchresultaat hebt gecontroleerd; de pijl naast Export toont aanvullende geconfigureerde exportopties. Uw organisatie kan andere exportacties hebben.

Met de werkbalk van het voorbeeld bladert u door de documentpagina's, zoomt u, downloadt u het origineel en opent u een grotere weergave. Gebruik hem om te controleren of het inkoopordernummer en de regelwaarden echt op de factuur staan. Als u het scherm verlaat met niet-opgeslagen matchwijzigingen, kunnen ze verloren gaan.

De beschikbare vergelijkingen en tolerantiewaarden hangen af van de instellingen van uw documenttype. Lees [PO-matchregels](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md), [Tolerantie-instellingen](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md), [Uitgeschakelde statussen](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-disable-statuses.md) en [Status van geconsumeerde PO-regel](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) voor de beheerdersinstellingen. Voor veel-op-één-regels, zie [Kortingen](../review-quote-details/discounts.md) en de [Matchhulpmiddelen](purchase-order-matching-tools.md).
