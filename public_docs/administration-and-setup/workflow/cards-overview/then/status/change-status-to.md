# Wijzig status naar

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v1.png" alt="Workflow card Status: Change Status to Status, version 1" width="634"><figcaption><p>Versie 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v2.png" alt="Workflow card Status: Change Status to Status, version 2" width="634"><figcaption><p>Versie 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_staus_change_v3.png" alt="Workflow card Status: Change Status to Status, trigger Workflows, version 3" width="634"><figcaption><p>Versie 3</p></figcaption></figure>

## Doel

De kaart **Change Status to** zet het document op een nieuwe status, bijvoorbeeld om het door te sturen voor goedkeuring of om het als afgewezen te markeren. U vindt de kaart in de workflow designer onder **Then → Status**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.mp4" %}

**Video:** Kaart Change status en luspreventie · 0:44 · [Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.vtt)

<details>

<summary>Transcriptie</summary>

**Change status** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.mp4#t=0.25)

De kaart Change status zet het document op een nieuwe status, bijvoorbeeld Rejected.

**Trigger workflows** · [0:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.mp4#t=10.116)

Trigger workflows bepaalt wat er daarna gebeurt. Als de optie aan staat en de nieuwe status is er een die workflows start, zoals Ready for validation, dan worden de workflows voor dit document opnieuw uitgevoerd.

**Uit: geen lus** · [0:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.mp4#t=23.05)

Als een workflow een status zet die dezelfde workflow opnieuw start, kan hij in een lus terechtkomen. Zet Trigger workflows uit wanneer de statuswijziging geen enkele workflow mag starten.

**Voorbeeld: afwijzen, geen nieuwe start** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-status-change/v1/nl.mp4#t=35.416)

Bijvoorbeeld: een controle mislukt, deze kaart zet de status op Rejected met Trigger workflows uit, zodat er niets opnieuw start.

</details>

## Instellingen

### Status

De status die het document krijgt. U kunt kiezen:

| Status | Betekenis |
| --- | --- |
| **Error** | Het document wordt gemarkeerd als document met een fout. |
| **Rejected** | Het document is afgewezen. |
| **Ready for validation** | Het document wacht tot een gebruiker het controleert in de validatie. |
| **Pending Approval** | Het document wacht op goedkeuring. |
| **Pending second approval** | Het document wacht op de tweede goedkeuring. |
| **Archived** | Het document wordt naar het archief verplaatst. Wanneer het wordt hersteld, krijgt het zijn vorige status terug. |
| **Finished** | De verwerking van het document is voltooid. |
| **Exported** | Het document is geëxporteerd maar blijft open, bijvoorbeeld zodat het nog teruggestuurd kan worden voor goedkeuring. |

Een status zetten voert de stap erachter niet uit. **Pending second approval** betekent bijvoorbeeld niet dat iemand de eerste goedkeuring heeft gegeven.

### Trigger Workflows (alleen versie 3)

Bepaalt of de statuswijziging workflows mag starten.

* **false:** deze statuswijziging start geen workflow. Gebruik dit tenzij een andere workflow verder moet gaan met het document in zijn nieuwe status.
* **true:** DocBits start de workflows waarvan de voorwaarden kloppen voor het document in zijn nieuwe status. Ze starten nadat de huidige workflow klaar is. De kaart wacht niet op ze en laat niet zien of ze geslaagd zijn; zie de Workflow logs.

Kies altijd een waarde. Zorg er bij **true** voor dat de workflow met deze kaart niet zelf klopt voor de nieuwe status, anders wordt hij een tweede keer uitgevoerd. Zie [Status wijzigen zonder uw workflow opnieuw te starten](../../../workflow-learning-path/status-and-reentry.md).

## Kaartversies

| Versie | Instellingen | Start workflows na de wijziging |
| --- | --- | --- |
| **1** | Status | Ja, altijd |
| **2** | Status | Ja, altijd |
| **3** | Status, Trigger Workflows | Alleen met **Trigger Workflows** = **true** |

Versies 1 en 2 werken hetzelfde. Versie 3 voegt **Trigger Workflows** toe, zodat u kunt bepalen of de nieuwe status andere workflows start. Gebruik versie 3 voor nieuwe workflows. Als u een bestaande kaart van versie 3 terugzet naar een oudere versie, geldt **Trigger Workflows** niet meer en kan elke statuswijziging weer workflows starten.

## Goed om te weten

* **Zelfde status, geen effect.** Heeft het document de gekozen status al, dan verandert er niets en start er geen workflow.
* **Archived start nooit workflows**, in geen enkele versie.
* **Webhooks worden niet beïnvloed.** Webhooks voor statuswijzigingen worden verzonden, wat u ook kiest bij **Trigger Workflows**.
* **Een wijziging kan worden geweigerd.** Als uw organisatie afgeronde documenten vergrendelt, kan een **Finished** document alleen naar **Archived** of **Error** worden verplaatst. Elke andere wijziging wordt geweigerd, de status blijft zoals hij was en de Workflow log toont een fout.
* **Tests simuleren alleen.** In een kaarttest of Advanced Test in de workflow designer zien de volgende kaarten de nieuwe status, maar de status wordt niet opgeslagen en er wordt geen workflow gestart.

## Voorbeeld

**Doel:** na de controles een factuur voor goedkeuring doorsturen.

1. Voorwaarden: **Document type** is _Invoice_ en **Document status** **Is** **Ready for validation**.
2. **Change Status to** (versie 3): **Status** = **Pending Approval**, **Trigger Workflows** = **false**.

**Resultaat:** de factuur gaat naar **Pending Approval** en wacht op goedkeuring. De wijziging start geen andere workflow, en deze workflow wordt niet opnieuw uitgevoerd omdat het document niet langer **Ready for validation** is.
