# Wat is de DocBits-kennisbank?

De **DocBits-kennisbank** is uw eigen bibliotheek in Company Brain. U legt documenten erin en de assistent beantwoordt vragen precies uit die documenten. Elk antwoord noemt het document waaruit het komt, en met één klik opent dat document naast het antwoord op de plek waar de informatie is gevonden.

<figure><img src="../../.gitbook/assets/knowledge-base-overview-nl.png" alt="Overzicht in drie kolommen: documenten toevoegen, vragen stellen, bron controleren. Elke kolom toont drie stappen."><figcaption><p>De kennisbank in drie stappen: documenten gaan erin, u vraagt in gewone taal, elk antwoord toont zijn bron.</p></figcaption></figure>

## In het kort

* **Wat het is:** een verzameling van uw eigen documenten waarin de assistent kan zoeken. U kunt meerdere kennisbanken aanmaken, bijvoorbeeld één per onderwerp of afdeling.
* **Waarvoor het dient:** informatie vinden in contracten, richtlijnen, pakbonnen en andere documenten door een vraag te stellen in plaats van bestanden door te zoeken.
* **Hoe het werkt:** DocBits leest elk document, maakt het doorzoekbaar en antwoordt met het document als bron.
* **Wat het niet is:** een archief, een rapportagehulpmiddel of een beslisser (zie hieronder).

## Wat u erin kunt leggen

* **Bestanden:** PDF, gescande PDF, Word, Excel, Markdown, tekst en foto's. Het scherm vermeldt een maximum van 50 MB per bestand.
* **Hele mappen:** de mapstructuur blijft behouden.
* **Zelfgeschreven tekst:** met **Online Edit** schrijft u een Markdown-document rechtstreeks in de kennisbank.
* **Documenten die DocBits al bevat,** bijvoorbeeld facturen: gebruik **From DocBits** in plaats van ze opnieuw te uploaden.

{% hint style="warning" %}
Iedereen die een kennisbank kan openen, kan de inhoud lezen van de documenten die u toevoegt, ook als die personen ze in DocBits niet kunnen openen. Voeg alleen documenten toe die alle lezers van de kennisbank mogen zien.
{% endhint %}

## Wat er met een document gebeurt

1. DocBits **leest** het. Gescande PDF's worden met tekstherkenning gelezen.
2. De tekst wordt **in secties verdeeld**. U kunt de secties bekijken en corrigeren (**View Chunks**).
3. Het document wordt **doorzoekbaar**. De statuskolom toont Completed, Failed of May be stuck.

U ordent documenten met mappen en tags en kunt per document maximaal 20 eigen velden toevoegen.

## Zo gebruikt u het

1. Open **Company Brain** → **Chat**, kies een agent en stel uw vraag in uw eigen woorden.
2. Lees het antwoord en klik op de bronverwijzing eronder. Het document opent naast het antwoord op de plek waar de informatie is gevonden.
3. Staat de informatie niet in uw documenten, dan zegt de assistent dat („niet in de documenten”) in plaats van een waarde te verzinnen.

Het antwoord volgt de taal van uw vraag, ook als het document in een andere taal is geschreven.

## Wat het niet is

* Het is **geen archief.** Uw archief of documentbeheersysteem blijft de plek voor originelen.
* Het **vervangt geen rapporten en dashboards** in DocBits. Totalen, lijsten en filters over veel documenten komen uit het DocBits-dashboard en de geëxtraheerde velden.
* Het geeft **geen juridisch advies** en neemt geen goedkeurings-, betalings- of compliancebeslissing.
* Het is **geen gevalideerd systeem.** Open de bron en controleer de waarde voordat u beslist.

## Technische achtergrond

Technisch werkt de kennisbank met Retrieval-Augmented Generation (RAG): documenten worden in secties verdeeld en geïndexeerd; bij elke vraag worden de best passende secties opgezocht en aan het taalmodel doorgegeven als basis voor zijn antwoord.

## Volgende stappen

[Company Brain](README.md) · [Taken en waar u ze vindt](tasks-and-where-to-find-them.md) · [Wat het wel en niet kan](what-it-can-and-cannot-do.md)
