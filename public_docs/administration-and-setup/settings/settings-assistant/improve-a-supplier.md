---
description: >-
  Vind de leverancier waarvan de documenten het vaakst worden gecorrigeerd en
  maak van een terugkerende correctie een geteste regel.
---

# Een leverancier verbeteren

Als bij dezelfde leverancier steeds hetzelfde veld wordt gecorrigeerd, kan een regel dat doen. De Instellingenassistent vindt deze correcties, stelt een regel voor en test die op eerdere documenten voordat u hem inschakelt.

## Voordat u begint

* U bent beheerder van uw organisatie.
* Er zijn minstens 10 afgeronde documenten van de leverancier uit de afgelopen 60 dagen, en minstens 5 daarvan zijn gecorrigeerd.

## Leveranciersoptimalisatie openen

Open de Instellingenassistent en typ `/suppliers`, of vraag bijvoorbeeld "Welke leverancier veroorzaakt de meeste correcties?" en klik op **Leverancier met de meeste correcties zoeken**.

## Voorbeeld: de betalingsvoorwaarde ontbreekt altijd

### 1. De leverancier kiezen

De lijst toont de leveranciers met de meeste correcties van de afgelopen 60 dagen. In het voorbeeld horen alle 12 correcties bij _Musterlieferant GmbH_. Klik op **Oorzaken tonen**.

<figure><img src="../../../.gitbook/assets/flow-supplier-list-20261224-nl.png" alt="Correcties per leverancier met Musterlieferant GmbH, 12 correcties in 12 documenten"><figcaption><p>De leverancier met de meeste correcties staat bovenaan.</p></figcaption></figure>

### 2. De voorgestelde regel lezen

De assistent toont de velden die het vaakst worden gecorrigeerd. Hier heeft iemand in elke factuur _30 days net_ als **Payment Terms** ingevuld. De correcties volgen een vast patroon, daarom stelt de assistent een regel voor. Die geldt alleen voor deze leverancier.

<figure><img src="../../../.gitbook/assets/flow-supplier-rule-20261224-nl.png" alt="Voorgestelde regel: Payment Terms op 30 days net zetten, alleen voor deze leverancier, met de test op eerdere documenten"><figcaption><p>De voorgestelde regel en de test.</p></figcaption></figure>

Als er geen vast patroon is, zegt de assistent dat en stelt hij niets voor.

### 3. De test controleren

De assistent past de regel toe op eerdere documenten zonder ze te wijzigen en telt hoeveel er beter, ongewijzigd of slechter zouden zijn.

**Slechter** betekent dat de regel een juiste waarde zou vervangen. Bekijk elk van deze documenten en vink **Ik heb dit document bekeken** aan. Pas dan kunt u de regel inschakelen.

### 4. De regel inschakelen

Klik op **Regel maken en inschakelen**. Als regels voor dit documenttype waren uitgeschakeld, worden ze ook ingeschakeld. De assistent vertelt u welke andere regels daardoor gaan werken.

<figure><img src="../../../.gitbook/assets/flow-supplier-active-20261224-nl.png" alt="Hier gemaakte regels met de nieuwe regel en de knop Ongedaan maken"><figcaption><p>De regel is actief.</p></figcaption></figure>

Onder **Hier gemaakte regels** ziet u later hoe vaak het veld daarvoor en sindsdien is gecorrigeerd. Daarvoor zijn minstens 10 afgeronde documenten na de start nodig.

## De regel terugnemen

Klik naast de regel op **Ongedaan maken**. De regel wordt uitgeschakeld. Documenten die al zijn verwerkt, blijven zoals ze zijn.

## Als er geen voorstel is

| Melding | Wat het betekent |
|---|---|
| Afgeronde documenten: … | Een regel heeft minstens 10 afgeronde documenten van de leverancier nodig. Documenten die pas kort zijn afgerond, worden iets later geteld. |
| DocBits leest deze leverancier niet betrouwbaar | Een regel kan niet tot deze leverancier worden beperkt. Controleer eerst het nummer en de naam van de leverancier. |
| De correcties volgen geen vast patroon | U kunt met **Regels openen** toch zelf een regel maken. |

## Verwante pagina's

* [Instellingenassistent: wat de chat kan doen](settings-assistant-chat.md)
