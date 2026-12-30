---
description: >-
  Een documenttype live zetten: controleer de inrichting, volg een testdocument
  door DocBits en bevestig dat het in het ERP is aangekomen.
---

# Stap voor stap live gaan

Voordat een documenttype live gaat, telt één vraag: komt een document echt in het ERP aan? De Instellingenassistent controleert uw inrichting, volgt een testdocument door DocBits en laat u de aankomst bevestigen.

## Voordat u begint

* U bent beheerder van uw organisatie.
* Het documenttype is actief.
* U hebt een testdocument dat u daarna in het ERP kunt verwijderen.

{% hint style="warning" %}
Het testdocument wordt echt geëxporteerd naar de actieve doelen van het documenttype.
{% endhint %}

## Go-live openen

Open de Instellingenassistent en typ `/golive`, of vraag bijvoorbeeld "Wat ontbreekt er nog voordat we live kunnen gaan?" en klik op **Stap voor stap Go-live**.

De assistent toont zes stappen. U kunt op elk moment stoppen. Alle beheerders van de organisatie zien dezelfde stand.

## Voorbeeld: facturen live zetten

### 1. De inrichting controleren

Kies het documenttype **Factuur**. De eerste vier stappen controleert de assistent zelf:

| Stap | Wat wordt gecontroleerd |
|---|---|
| **Documenttype met velden** | Het documenttype is actief en heeft velden. |
| **Importkanaal** | Een mailbox of een FTP-verbinding werkt. Deze stap is optioneel, omdat u documenten ook kunt uploaden. |
| **ERP-verbinding** | De laatste test van de Infor-verbinding. De stap is niet nodig als geen enkele export deze gebruikt. |
| **Exporteren** | Minstens één export is actief en heeft de benodigde bestanden. |

Als er iets ontbreekt, klikt u in die stap op **Instellingen openen**.

### 2. Een testdocument volgen

Upload een testdocument of kies een van de laatste documenten. De assistent toont waar het is: wordt gelezen, wacht op een persoon, is onderweg naar het doel of is geëxporteerd. Klik op **Opnieuw controleren** om de actuele stand te zien.

Als het document op een persoon wacht, klikt u op **Document openen**, controleert u de waarden en geeft u het vrij.

<figure><img src="../../../.gitbook/assets/flow-golive-document-20261224-nl.png" alt="Go-live met de zes stappen voor het documenttype Factuur, het testdocument wacht op een persoon"><figcaption><p>De inrichting is gecontroleerd, het testdocument wacht op een persoon.</p></figcaption></figure>

Als het document blijft staan, noemt de assistent de reden, bijvoorbeeld een leeg verplicht veld of een mislukte export. Zie voor mislukte exports [Mislukte exports redden](rescue-failed-exports.md).

### 3. De aankomst in het ERP bevestigen

DocBits weet wat het heeft verzonden, maar niet wat het ERP heeft geboekt. Zoek het document op in het ERP, vul desgewenst het nummer in en klik op **Ja, het staat in het ERP**.

<figure><img src="../../../.gitbook/assets/flow-golive-finished-20261224-nl.png" alt="Alle stappen zijn klaar, de eerste factuur is met nummer 4500012345 in het ERP aangekomen"><figcaption><p>De eerste factuur is aangekomen. Facturen kunnen live gaan.</p></figcaption></figure>

Als het document niet in het ERP staat, lost u de oorzaak daar of in de exportinstellingen op. Upload of kies daarna in stap 5 een ander testdocument.

Als u het verkeerde document hebt bevestigd, klikt u op **Bevestiging intrekken**.

## Als het document niet verder gaat

| Wat u ziet | Wat u doet |
|---|---|
| Er is al meer dan 15 minuten niets gebeurd | Open het document of start het opnieuw vanuit het dashboard. |
| DocBits heeft een ander documenttype toegewezen | Kies een document van het juiste type. |
| Voor dit document is geen actief exportdoel gevonden | Controleer of de export van het documenttype actief is. |

## Verwante pagina's

* [Mislukte exports redden](rescue-failed-exports.md)
* [Instellingenassistent: wat de chat kan doen](settings-assistant-chat.md)
