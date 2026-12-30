---
description: >-
  Zie waarom documenten niet zijn geëxporteerd, los de oorzaak één keer op en
  verzend de documenten opnieuw zonder er een dubbel te verzenden.
---

# Mislukte exports redden

Als een exportdoel verandert of niet beschikbaar is, mislukken veel documenten om dezelfde reden. De Instellingenassistent groepeert ze per oorzaak, zodat u die maar één keer oplost. Daarna verzendt u één document als test en pas dan de rest.

## Voordat u begint

* U bent beheerder van uw organisatie.
* U kunt documenten in uw ERP opzoeken. Bij sommige oorzaken weet alleen het ERP of een document is aangekomen.

## Exports redden openen

Open de Instellingenassistent en typ `/export`, of vraag bijvoorbeeld "Waarom zijn mijn exports vannacht mislukt?" en klik onder het antwoord op **Mislukte exports redden**.

## Voorbeeld: het adres van het doel is onjuist

Bij een demobedrijf zijn 12 facturen niet geëxporteerd naar het doel _ERP invoices_.

### 1. De oorzaken bekijken

De assistent toont de mislukte exports voor de periode **Sinds gisteravond**. U kunt overschakelen naar de afgelopen 24 uur of de afgelopen 7 dagen. In het voorbeeld hebben alle 12 facturen één oorzaak: **Het doel is niet gevonden**. Daaronder staat de melding van het doel.

<figure><img src="../../../.gitbook/assets/flow-rescue-causes-20261224-nl.png" alt="Exports redden met 12 niet-geëxporteerde documenten en één oorzaak: Het doel is niet gevonden"><figcaption><p>Twaalf documenten, één oorzaak.</p></figcaption></figure>

### 2. De oorzaak oplossen

Klik op **Deze oorzaak bekijken**. De assistent vertelt u wat u moet controleren. Hier is dat het adres van het doel: klik op **Exportinstellingen openen**, corrigeer het adres en sla op.

<figure><img src="../../../.gitbook/assets/flow-rescue-cause-20261224-nl.png" alt="Details van de oorzaak met het advies om het adres te controleren, de knop Exportinstellingen openen en de lijst met documenten"><figcaption><p>Het advies hangt af van de oorzaak.</p></figcaption></figure>

### 3. Eén document als test verzenden

Klik op **Lijst voorbereiden** en daarna op **Eén document als test verzenden**. De andere documenten wachten. Als het testdocument mislukt, is er verder niets verzonden.

<figure><img src="../../../.gitbook/assets/flow-rescue-test-20261224-nl.png" alt="Lijst na de test: er zijn documenten verzonden, de andere wachten"><figcaption><p>De test is verzonden, de andere documenten wachten.</p></figcaption></figure>

### 4. De rest verzenden

Klik op **Resterende … verzenden**. U ziet het resultaat per document en kunt op elk moment pauzeren. Na drie fouten op rij stopt de assistent vanzelf. Als alle documenten zijn verzonden, leest u **Klaar. Er staat niets meer te wachten.**

## Waarom u sommige documenten in het ERP moet opzoeken

Als het doel een document duidelijk heeft geweigerd, is er niets aangekomen en kan het document opnieuw worden verzonden. In alle andere gevallen kan een deel of het hele document al in het ERP staan. Opnieuw verzenden kan het dubbel boeken.

De assistent houdt deze documenten tegen. Zoek elk document op in het ERP en vink **… staat niet in het ERP** alleen aan als het echt ontbreekt.

{% hint style="warning" %}
Vink nooit een document aan dat u niet hebt opgezocht. DocBits weet wat het heeft verzonden, maar niet wat het ERP heeft geboekt.
{% endhint %}

## De oorzaken

| Oorzaak | Wat u doet |
|---|---|
| **Het doel heeft de gegevens geweigerd** | Lees de melding en corrigeer de toewijzing of het veld in het document. |
| **Aanmelden bij het doel is mislukt** | Vernieuw de inloggegevens in de exportinstellingen. |
| **Het doel is niet gevonden** | Controleer het adres of de map in de exportinstellingen. |
| **Het document staat mogelijk al in het ERP** | Zoek het op in het ERP. Als het er staat, verzend het dan niet opnieuw. |
| **Het doel heeft niet geantwoord** | Het document kan zijn aangekomen. Kijk eerst in het ERP. |
| **Het ERP heeft een fout gemeld** | Een deel kan geboekt zijn. Kijk eerst in het ERP. |

## Goed om te weten

* Een lijst bevat maximaal 200 documenten. Laad de oorzaken daarna opnieuw voor de rest.
* Een voorbereide lijst is twee uur geldig.
* Een document dat intussen is geëxporteerd of gewijzigd, wordt overgeslagen.

## Verwante pagina's

* [Instellingenassistent: wat de chat kan doen](settings-assistant-chat.md)
* [Stap voor stap live gaan](go-live-step-by-step.md)
