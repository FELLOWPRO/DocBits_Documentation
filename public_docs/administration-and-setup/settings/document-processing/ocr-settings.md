# OCR-instellingen

{% embed url="https://youtu.be/5XqEP-5fq6M" %}
DocBits OCR & E-tekst uitgelegd: instellingen, kwaliteit en koptekstextractie
{% endembed %}

## Overzicht

In de **OCR (Optische Karakterherkenning)** instellingen kun je configureren hoe OCR wordt toegepast tijdens documentverwerking. Dit omvat het specificeren van de minimaal vereiste kwaliteit, het kiezen of je ingebedde tekst (e-tekst) wilt gebruiken, het selecteren van de OCR-versie, en meer. Deze pagina biedt een gedetailleerde uitleg van alle beschikbare instellingen.

## Hoe toegang te krijgen tot OCR-instellingen

Om toegang te krijgen tot de OCR-instellingen:

*   Navigeer naar: **Instellingen** → **Documentverwerking** → **OCR-instellingen**

## OCR-kwaliteit

In deze sectie kun je de minimale documentkwaliteit instellen die vereist is voor OCR-verwerking door de kwaliteitsregelaar aan te passen. Beweeg de regelaar naar links of rechts om de kwaliteitsdrempel respectievelijk te verlagen of te verhogen.

Als een document niet voldoet aan het gedefinieerde kwaliteitsniveau, biedt DocBits drie manieren om het document te verwerken:

* **Verwerken ondanks lage kwaliteit**\
  Het document wordt verwerkt, ongeacht de kwaliteit.
* **Opnieuw uitvoeren na bevestiging**\
  **DocBits** zal pauzeren en je vragen om te bevestigen of je door wilt gaan met de verwerking.
* **Stoppen met een foutmelding**\
  De documentverwerking stopt volledig en er wordt een foutmelding weergegeven, waarin staat dat het document niet voldeed aan de vereiste kwaliteitsdrempel.

<figure><img src="../../../.gitbook/assets/ocr-quality-20261207-nl.png" alt="Minimale OCR-kwaliteit en de verwerking van documenten onder de ingestelde drempel."><figcaption><p>Minimale OCR-kwaliteit en de verwerking van documenten onder de ingestelde drempel.</p></figcaption></figure>

## Algemene OCR-instellingen

* **Gebruik E-tekst indien beschikbaar**\
  Wanneer ingeschakeld, zal **DocBits** ingebedde elektronische tekst (bijv. uit PDF's) gebruiken in plaats van OCR uit te voeren. Dit verbetert zowel de snelheid als de nauwkeurigheid, aangezien de tekst rechtstreeks wordt geëxtraheerd zonder dat OCR-verwerking nodig is.
* **Gebruik DESKEW indien beschikbaar**\
  Deze optie corrigeert automatisch de uitlijning van gescande documenten. Het rechtzetten van scheve afbeeldingen helpt de OCR-nauwkeurigheid te verbeteren.
*   **AI OCR-versie**\
    Bepaalt welke versie van de AI-tekstherkenning van DocBits je documenten leest. Naast de genummerde versies (**1\_2**, **2\_0**, **2\_1**) kun je **Nexus** of **Nexus Classic** kiezen.

    * **Nexus** is de nieuwe OCR-versie. Die leest tekst zoals die gedrukt staat. Een documentnummer zoals `D-64372` wordt herkend als één enkel item.
    * **Nexus Classic** leest dezelfde documenten, maar behandelt leestekens zoals koppeltekens als aparte items, zodat `D-64372` dan `D - 64372` wordt.

    **Welke versie kies ik?** Gebruik **Nexus** voor nieuwe configuraties. Heb je al extractieregels die met een eerdere OCR-versie zijn ingesteld, kies dan **Nexus Classic**. Je bestaande regels blijven dan precies zo werken als voorheen en je hoeft ze niet opnieuw op te bouwen.

    Je kunt ook van versie wisselen als je niet de verwachte resultaten krijgt of de OCR-kwaliteit onderzoekt. Houd de muisaanwijzer boven het help-pictogram naast **AI OCR-versie** voor een korte uitleg in de applicatie.

<figure><img src="../../../.gitbook/assets/ocr-version-nexus-nl.png" alt="Algemene OCR-instellingen met de lijst van de AI OCR-versie geopend: 1_2, 2_0, 2_1, Nexus en Nexus Classic"><figcaption><p>Algemene OCR-instellingen met de lijst van de AI OCR-versie geopend: 1_2, 2_0, 2_1, Nexus en Nexus Classic</p></figcaption></figure>

## OCR-instellingen voor tabellen

* **Gebruik AI-gegevens voor tabellen indien beschikbaar**\
  Wanneer ingeschakeld, zal DocBits OCR-gegevens voor tabellen gebruiken in plaats van ingebedde elektronische tekst (E-tekst) — zelfs als de instelling **Gebruik E-tekst indien beschikbaar** is ingeschakeld.

<figure><img src="../../../.gitbook/assets/ocr-tables-20261207-nl.png" alt="OCR-instellingen voor het gebruik van AI-gegevens bij tabellen."><figcaption><p>OCR-instellingen voor het gebruik van AI-gegevens bij tabellen.</p></figcaption></figure>

## OCR-instellingen voor headervelden

* **Gebruik regels extractie**\
  DocBits zal je vooraf gedefinieerde extractieregels toepassen voor het identificeren van headervelden.
* **Gebruik AI-extractie**\
  DocBits zal AI gebruiken om headervelden automatisch te detecteren en te extraheren.

<figure><img src="../../../.gitbook/assets/ocr-header-20261207-nl.png" alt="OCR-instellingen voor regelgebaseerde extractie en AI-extractie van headervelden."><figcaption><p>OCR-instellingen voor regelgebaseerde extractie en AI-extractie van headervelden.</p></figcaption></figure>

**Uitvoeringsvolgorde:**\
Als beide opties zijn ingeschakeld, zal **DocBits** extractie uitvoeren in de volgende volgorde:\
**Regels Extractie → AI Extractie**\
\
<mark style="color:red;">**Opmerking**</mark>: Voor de beste resultaten en consistente gedrag, schakel beide opties in. Dit stelt **DocBits** in staat om zowel regelgebaseerde als AI-gebaseerde methoden in combinatie te gebruiken tijdens de headerextractie.
