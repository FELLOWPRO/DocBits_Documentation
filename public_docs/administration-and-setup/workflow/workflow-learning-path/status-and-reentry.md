---
description: >-
  Gebruik de kaart Change Status to zodat een statuswijziging niet opnieuw
  dezelfde workflow start.
---

# Status wijzigen zonder uw Workflow opnieuw te starten

Wanneer een document een nieuwe status krijgt, start DocBits de workflows die voor die status bedoeld zijn. Daar kan ook de workflow bij zitten die de status zojuist heeft gewijzigd. Als de voorwaarden daarvan nog steeds kloppen, wordt die opnieuw uitgevoerd en maakt hij een tweede taak of export aan.

Op deze pagina ziet u hoe u uw workflow zo instelt dat elk document er maar één keer doorheen gaat.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.mp4" %}

**Video:** Change Status to-kaart en luspreventie · 0:44 · [Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.vtt)

<details>

<summary>Transcriptie</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.mp4#t=0.25)

De kaart Change status zet het document op een nieuwe status, bijvoorbeeld Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.mp4#t=10.116)

Trigger workflows bepaalt wat er daarna gebeurt. Staat het aan en is de nieuwe status er een die workflows start, zoals Ready for validation, dan worden de workflows opnieuw voor dit document uitgevoerd.

**Uit: geen lus** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.mp4#t=23.05)

Als een workflow een status zet die dezelfde workflow opnieuw start, kan hij in een lus terechtkomen. Zet trigger workflows uit wanneer de statuswijziging geen workflows mag starten.

**Voorbeeld: afwijzen, geen nieuwe start** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.mp4#t=35.416)

Bijvoorbeeld: een controle mislukt, deze kaart zet de status op Rejected met trigger workflows uit, dus er start niets opnieuw.

</details>

## De instelling die ertoe doet

De kaart [Change Status to](../cards-overview/then/status/change-status-to.md) zet de nieuwe status. Met de instelling **Trigger Workflows** bepaalt u of deze statuswijziging workflows mag starten:

* **false:** er wordt geen workflow gestart. Gebruik dit, tenzij een andere workflow met het document verder moet.
* **true:** DocBits start de workflows waarvan de voorwaarden kloppen voor het document met zijn nieuwe status. Daar kan ook de workflow bij zitten die de wijziging heeft uitgevoerd.

De kaartpagina beschrijft alle statussen en de kaartversies.

## Welke workflows starten er na een statuswijziging

Bij **Trigger Workflows** op **true** bekijkt DocBits elke ingeschakelde workflow en controleert de voorwaarden voor documenttype en status, bijvoorbeeld een kaart **Document status**. Een workflow start als het document met zijn nieuwe status aan de voorwaarden voldoet.

Een workflow die de status niet controleert, klopt voor **elke** status. Wijzigt die workflow zelf de status, dan start de nieuwe status hem opnieuw.

Als u een document op de status zet die het al heeft, gebeurt er niets: de status blijft en er start geen workflow.

## Voorbeeld: één keer versus twee keer

De regel: zodra uw workflow zijn werk heeft gedaan, mogen zijn eigen voorwaarden niet meer kloppen.

<figure><img src="../../../.gitbook/assets/status-change-runs-once-vs-twice-nl.png" alt="Two workflows, both with Trigger Workflows set to true. Left: the condition checks Type is Invoice and status is Ready for validation. After the change to Pending Approval the condition no longer matches, the workflow is not started again, result 1 task. Right: the condition only checks Type is Invoice. The new status starts the workflow a second time, it creates a second task and sets Pending Approval again, which changes nothing. Result 2 tasks." width="800"><figcaption><p>Dezelfde workflow met en zonder statusvoorwaarde</p></figcaption></figure>

Aan de rechterkant wordt de workflow een tweede keer uitgevoerd en maakt hij een dubbele taak aan. Hij stopt daar alleen omdat de tweede statuswijziging een status zet die het document al heeft.

**Twee workflows kunnen elkaar starten.** Zet de ene workflow **Pending Approval** en zet een andere het document terug op **Ready for validation**, beide met **true**, dan blijven ze elkaar starten. Geef elke workflow een voorwaarde op de status waarmee hij begint, en gebruik **true** alleen waar het nodig is.

## Stap voor stap instellen

1. **Gebruik versie 3 van Change Status to.** Oudere versies hebben geen instelling **Trigger Workflows** (zie [Kaartversies](../cards-overview/then/status/change-status-to.md#kaartversies)).
2. **Controleer de startstatus.** Voeg de kaart **And** **Document status** toe (onder **And → Status**) en zet die op **Is** **Ready for validation**. Zie [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md). Als de status alleen niet laat zien of de stap klaar is, controleer dan ook een veld dat uw workflow invult wanneer hij klaar is.
3. **Voeg de actie toe**, bijvoorbeeld een taak aanmaken of het document exporteren.
4. **Voeg Change Status to toe** en kies de volgende status, bijvoorbeeld **Pending Approval**.
5. **Kies Trigger Workflows.** Begin met **false**. Kies **true** alleen als een andere workflow met de nieuwe status verder moet.
6. **Probeer het met een echt document.** Controleer dat er precies één taak of export is aangemaakt en dat het document de nieuwe status heeft.

{% hint style="info" %}
Tests in de workflow-ontwerper simuleren de statuswijziging alleen. De status wordt niet opgeslagen en er start geen andere workflow. Gebruik een echt document om het werkelijke gedrag te zien.
{% endhint %}

## Ingebouwde bescherming

DocBits beperkt de schade wanneer workflows elkaar steeds opnieuw starten:

* **Eén workflow-uitvoering tegelijk per document.** Uitvoeringen voor hetzelfde document wachten op elkaar, en elke uitvoering ziet het document zoals de vorige het heeft achtergelaten.
* **Uitvoeringslimiet.** Standaard wordt dezelfde workflow hoogstens 50 keer op één document uitgevoerd. Daarna start DocBits hem voor dit document niet meer.

Deze limieten stoppen de herhaling uiteindelijk, maar tegen die tijd kunnen er al veel taken of exports bestaan. Een voorwaarde op de status is wat het voorkomt. Als een duplicaat een echt probleem zou zijn, controleer dan ook vooraf of het er al is, bijvoorbeeld of er al een open taak voor het document bestaat.

## Zie ook

* [Change Status to](../cards-overview/then/status/change-status-to.md): de kaart, de statussen en de versies
* [Single Document Status Condition](../cards-overview/and/status/single-document-status-condition.md): de documentstatus controleren in een voorwaarde
* [Wanneer wordt mijn workflow uitgevoerd?](workflow-execution-model.md)
* [Overzicht van het leerpad](./)
