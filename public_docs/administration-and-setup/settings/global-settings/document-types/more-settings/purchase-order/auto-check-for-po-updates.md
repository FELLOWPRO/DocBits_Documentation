# Automatische controle op PO-updates

Inkooporders veranderen in uw ERP nadat DocBits ze heeft geladen: er komen regels bij, hoeveelheden of prijzen worden aangepast, of andere facturen verbruiken een deel van de order. **Automatische controle op PO-updates** zorgt ervoor dat mensen die een factuur matchen met actuele inkoopordergegevens werken en niet met een verouderde kopie.

## Waar te vinden

**Instellingen → Documentverwerking → Documenttypen**, selecteer het tandwielpictogram (**Meer instellingen**) op de kaart van het documenttype, open de sectie **Inkooporder** en schakel **Automatische controle op PO-updates** in.

<div align="center" data-full-width="false"><figure><img src="../../../../../../.gitbook/assets/image (411).png" alt="Schakelaar Automatische controle op PO-updates ingeschakeld, met een pijl die ernaar wijst"><figcaption><p>De schakelaar <strong>Automatische controle op PO-updates</strong> in de sectie Inkooporder.</p></figcaption></figure></div>

## Wat er gebeurt wanneer de optie aan staat

Telkens wanneer een gebruiker het scherm **Inkooporder-matching** voor een document opent, vergelijkt DocBits de inkoopordergegevens die op het document zijn opgeslagen met de actuele inkoopordergegevens. Een inkooporder geldt als **bijgewerkt** wanneer:

* het aantal regels verschilt, of
* een regel is gewijzigd sinds hij werd geladen, of de berekende eenheidsprijs anders is.

De verbruikte hoeveelheid van regels (hoeveel van elke regel al door andere documenten is gematcht) wordt stilzwijgend vernieuwd en telt niet als update.

Bij een bijgewerkte inkooporder verschijnt naast het verversingspictogram bij het inkoopordernummer een **infopictogram**. Het pictogram laat de gebruiker weten dat de inkooporder moet worden ververst voordat beslissingen worden genomen.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (414).png" alt="Inkoopordernummer met een pijl naar het infopictogram naast het verversingspictogram"><figcaption><p>Het infopictogram naast het verversingspictogram markeert een bijgewerkte inkooporder.</p></figcaption></figure></div>

Klik op het **verversingspictogram** naast het inkoopordernummer om de actuele gegevens te laden.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (415).png" alt="Inkoopordernummer met een pijl naar het verversingspictogram"><figcaption><p>Klik op het verversingspictogram om de actuele inkoopordergegevens te laden.</p></figcaption></figure></div>

## Automatisch verversen

Wanneer **Automatische controle op PO-updates** aan staat, verschijnt daaronder een tweede schakelaar, **PO-gegevens automatisch bijwerken**. Met die schakelaar aan ververst DocBits bijgewerkte inkooporders zelf en voert de automatische inkooporder-match opnieuw uit, zodat gebruikers niet op het verversingspictogram hoeven te klikken. Zolang een inkooporder op verversing wacht, wordt de automatische export van het document tegengehouden.

## Wanneer te gebruiken

* Schakel de optie in als inkooporders in uw ERP vaak veranderen tussen ontvangst van de factuur en het matchen.
* Laat de optie uit als inkooporders stabiel zijn. De controle voegt elke keer dat het matchingscherm wordt geopend een opzoeking van de actuele inkoopordergegevens toe.

{% hint style="warning" %}
Een verversing vervangt de inkoopordergegevens op het document door de actuele gegevens uit het ERP. Controleer het matchingresultaat na een verversing, vooral wanneer **PO-gegevens automatisch bijwerken** aan staat.
{% endhint %}

**Gerelateerde handleidingen** · [Regels voor het matchen van inkooporders](purchase-order-matching-rules.md) · [Referentie voor toleranties en PO-vergelijkingen vastleggen](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
