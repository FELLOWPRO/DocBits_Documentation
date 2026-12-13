# OCR-instellingen

{% embed url="https://youtu.be/5XqEP-5fq6M" %}
DocBits OCR & E-tekst uitgelegd: instellingen, kwaliteit en koptekstextractie
{% endembed %}

## Overzicht

OCR (Optische Karakterherkenning) zet gescande pagina's om in tekst. Deze instellingen bepalen hoe streng DocBits de scankwaliteit controleert, of het tekst leest die al in een PDF is ingebed, welke OCR-versie het gebruikt en hoe headervelden en tabellen worden geëxtraheerd. Ze gelden voor de hele organisatie en worden door beheerders gebruikt wanneer documenten slecht worden gelezen of extractieresultaten na een OCR-update veranderen. Wijzigingen gelden voor documenten die daarna worden verwerkt.

## Welke instelling bij welk probleem?

| Probleem dat u ziet | Instelling om naar te kijken | Wat het verandert | Risico of neveneffect |
| --- | --- | --- | --- |
| Slechte scans worden verwerkt en leveren verkeerde waarden op | Drempel **OCR Quality** en de afhandeling van lage kwaliteit | Documenten onder de drempel worden toch verwerkt, wachten op uw bevestiging of stoppen met een fout | Een hoge drempel met **Throw Error** stopt de betreffende documenten volledig; ze worden niet verder verwerkt |
| Scheve scans worden slecht gelezen | **Use DESKEW if available** | Zet gescande pagina's recht voordat ze worden gelezen | Verandert hoe scans worden gelezen, dus resultaten van opnieuw gescande of opnieuw verwerkte documenten kunnen licht afwijken |
| Digitale PDF's zijn traag of worden anders gelezen dan verwacht | **Use E-Text if Available** | Pagina's met ingebedde tekst gebruiken die tekst; andere pagina's worden met OCR gelezen | Uitschakelen stuurt elke pagina door OCR, wat trager is en waarden kan veranderen |
| Tabelkolommen of bedragen kloppen niet | **Use AI Data for Tables if Available** | Tabelcellen van met OCR gelezen documenten worden gevuld met de door AI herkende tekst | De tabelinhoud kan veranderen voor documenten die met OCR zijn gelezen; het geldt niet voor documenten die uit ingebedde tekst zijn gelezen |
| Headervelden ontbreken of kloppen niet | **Use Rules Extraction** en **Use AI Extraction** | Welke methoden headervelden vinden, in de volgorde eerst regels, dan AI | Een methode uitschakelen verwijdert haar uit de headerextractie |
| Bestaande extractieregels komen na een OCR-update niet meer overeen, of u zet een nieuwe organisatie op | **AI OCR Version** (**Nexus** of **Nexus Classic**) | Hoe tekst zoals `D-64372` in items wordt gesplitst; zie de uitleg onder [Algemene OCR-instellingen](#algemene-ocr-instellingen) | Van versie wisselen kan de waarden van daarna verwerkte documenten veranderen |

## Hoe toegang te krijgen tot OCR-instellingen

Om toegang te krijgen tot de OCR-instellingen:

*   Navigeer naar: **Instellingen** → **Documentverwerking** → **OCR-instellingen**

    <figure><img src="../../../.gitbook/assets/settings-ocr-nav-20261207-nl.png" alt="Instellingen-zijbalk met de groep Documentverwerking uitgeklapt en OCR-instellingen gemarkeerd"><figcaption><p>OCR-instellingen in de groep Documentverwerking van de zijbalk Instellingen.</p></figcaption></figure>

## OCR-kwaliteit

In deze sectie kun je de minimale documentkwaliteit instellen die vereist is voor OCR-verwerking door de kwaliteitsregelaar aan te passen. Beweeg de regelaar naar links of rechts om de kwaliteitsdrempel respectievelijk te verlagen of te verhogen.

Als een document niet voldoet aan het gedefinieerde kwaliteitsniveau, biedt DocBits drie manieren om het document te verwerken:

* **Verwerken ondanks lage kwaliteit**\
  Het document wordt verwerkt, ongeacht de kwaliteit. Slechte scans kunnen dan verkeerde waarden opleveren.
* **Opnieuw uitvoeren na bevestiging**\
  **DocBits** zal pauzeren en je vragen om te bevestigen of je door wilt gaan met de verwerking.
* **Stoppen met een foutmelding**\
  De documentverwerking stopt volledig (let op: de betreffende documenten worden niet verder verwerkt) en er wordt een foutmelding weergegeven, waarin staat dat het document niet voldeed aan de vereiste kwaliteitsdrempel.

<figure><img src="../../../.gitbook/assets/ocr-quality-20261207-nl.png" alt="Schuifregelaar OCR Quality op 75 procent met de keuzelijst voor lage kwaliteit"><figcaption><p>De kwaliteitsregelaar en de afhandeling van documenten onder de drempel.</p></figcaption></figure>

## Algemene OCR-instellingen

<figure><img src="../../../.gitbook/assets/ocr-general-20261207-nl.png" alt="Algemene OCR-instellingen met de schakelaars Use E-Text if available en Use DESKEW if available en de keuzelijst AI OCR Version"><figcaption><p>De algemene OCR-instellingen: E-Text, DESKEW en AI OCR Version.</p></figcaption></figure>

* **Gebruik E-tekst indien beschikbaar**\
  E-tekst is de tekst die al is ingebed in digitaal aangemaakte ("born-digital") PDF's. Wanneer ingeschakeld, controleert **DocBits** elke pagina: pagina's die ingebedde tekst bevatten, gebruiken die tekst in plaats van OCR, terwijl gescande of op afbeeldingen gebaseerde pagina's nog steeds met OCR worden gelezen. Dit is meestal sneller, omdat digitale tekst niet herkend hoeft te worden. Is de ingebedde tekst van een PDF onbruikbaar (bijvoorbeeld door onleesbare tekens), dan leest DocBits het document met OCR. Deze instelling staat standaard aan. Uitschakelen stuurt elke pagina door OCR.
* **Gebruik DESKEW indien beschikbaar**\
  Deze optie corrigeert automatisch de uitlijning van gescande documenten. Het rechtzetten van scheve afbeeldingen kan de OCR-nauwkeurigheid verbeteren. Het betreft alleen gescande pagina's en kan de manier waarop ze worden gelezen licht veranderen.
*   **AI OCR-versie**\
    Bepaalt welke versie van de AI-tekstherkenning van DocBits je documenten leest. Naast de genummerde versies (**1\_2**, **2\_0**, **2\_1**) kun je **Nexus** of **Nexus Classic** kiezen.

    * **Nexus** is de nieuwe OCR-versie. Die leest tekst zoals die gedrukt staat. Een documentnummer zoals `D-64372` wordt herkend als één enkel item.
    * **Nexus Classic** leest dezelfde documenten, maar behandelt leestekens zoals koppeltekens als aparte items, zodat `D-64372` dan `D - 64372` wordt.

    **Welke versie kies ik?** Gebruik **Nexus** voor nieuwe configuraties. Heb je al extractieregels die met een eerdere OCR-versie zijn ingesteld, kies dan **Nexus Classic**. Je bestaande regels blijven dan precies zo werken als voorheen en je hoeft ze niet opnieuw op te bouwen.

    Je kunt ook van versie wisselen als je niet de verwachte resultaten krijgt of de OCR-kwaliteit onderzoekt. Houd de muisaanwijzer boven het help-pictogram naast **AI OCR-versie** voor een korte uitleg in de applicatie. Van versie wisselen geldt voor documenten die daarna worden verwerkt en kan de waarden veranderen die extractieregels vinden.

<figure><img src="../../../.gitbook/assets/ocr-version-nexus-nl.png" alt="Algemene OCR-instellingen met de lijst van de AI OCR-versie geopend: 1_2, 2_0, 2_1, Nexus en Nexus Classic"><figcaption><p>Algemene OCR-instellingen met de lijst van de AI OCR-versie geopend: 1_2, 2_0, 2_1, Nexus en Nexus Classic</p></figcaption></figure>

## OCR-instellingen voor tabellen

* **Gebruik AI-gegevens voor tabellen indien beschikbaar**\
  Wanneer ingeschakeld, wordt de inhoud van tabelcellen (kolommen en bedragen) overgenomen uit de AI-tekstherkenning van het document in plaats van uit de tekst die de tabeldetectie vond. Het geldt voor documenten die DocBits met OCR heeft gelezen, zoals scans. Voor documenten waarvan de tekst uit ingebedde E-tekst is gelezen, blijft DocBits de ingebedde tekst voor tabellen gebruiken. De instelling staat standaard aan. Lijken tabelwaarden op scans verkeerd, vergelijk dan het resultaat met de instelling aan en uit op een paar typische documenten.

<figure><img src="../../../.gitbook/assets/ocr-tables-20261207-nl.png" alt="OCR-instellingen voor het gebruik van AI-gegevens bij tabellen."><figcaption><p>OCR-instellingen voor het gebruik van AI-gegevens bij tabellen.</p></figcaption></figure>

## OCR-instellingen voor headervelden

* **Gebruik regels extractie**\
  DocBits zal je vooraf gedefinieerde extractieregels toepassen voor het identificeren van headervelden. Schakel de optie alleen uit als u niet wilt dat getrainde regels de waarden bepalen.
* **Gebruik AI-extractie**\
  DocBits zal AI gebruiken om headervelden automatisch te detecteren en te extraheren. Schakel de optie alleen uit als AI-waarden niet voor headervelden mogen worden gebruikt.

<figure><img src="../../../.gitbook/assets/ocr-header-20261207-nl.png" alt="OCR-instellingen voor regelgebaseerde extractie en AI-extractie van headervelden."><figcaption><p>OCR-instellingen voor regelgebaseerde extractie en AI-extractie van headervelden.</p></figcaption></figure>

Als beide opties zijn ingeschakeld, voert DocBits de extractie uit in deze volgorde: **Regels Extractie → AI Extractie**.

{% hint style="info" %}
Voor de beste resultaten en consistent gedrag schakelt u beide opties in. DocBits gebruikt dan zowel regelgebaseerde als AI-gebaseerde methoden in combinatie tijdens de headerextractie.
{% endhint %}

**Gerelateerde handleidingen** · [Documentverwerking](README.md)
