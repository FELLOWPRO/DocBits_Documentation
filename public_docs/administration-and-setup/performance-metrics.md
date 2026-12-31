# Prestatiegegevens

Hoe lang wacht een factuur na de validatie op goedkeuring? Hoeveel documenten heeft de tekstherkenningsdienst deze week verwerkt? Met dit rapport vergelijkt u de tijd tussen processtappen met de verwerkingstijd per dienst.

<figure><img src="../.gitbook/assets/performance-metrics-business-nl-20261231.png" alt="Tabblad Bedrijfsvisie met een periode van 30 dagen en de knoppen Filter en Wissen"><figcaption><p>Kies op het tabblad Bedrijfsvisie de periode waarvoor u de processtappen wilt vergelijken.</p></figcaption></figure>

## Het rapport openen

U hebt beheerdersrechten nodig. Het rapport heeft geen eigen item in de zijbalk van de instellingen. U kunt het op drie manieren openen.

1. Klik op het vergrootglas onder aan de linkerzijbalk. Zoek in de [sitemap](../end-user-and-partner-section/end-user-section/sitemap.md) bij de geavanceerde instellingen naar het prestatierapport.
2. Open de [algemene snelzoekfunctie](../end-user-and-partner-section/end-user-section/global-quick-search.md) met **Ctrl+K** of op een Mac met **Cmd+K**. Zoek het rapport, selecteer het en druk op **Enter**.
3. Open `/settings/performance-metrics` in uw DocBits-omgeving. Ook via het oude adres `/performance_report` komt u bij dit rapport.

## Filters instellen

| Bediening | Gebruik |
| --- | --- |
| **Tijdseenheid** | Kies **Laatste 7 dagen**, **Laatste 30 dagen** of **Selecteer tijdsbereik**. Klik voor een eigen periode op het kalenderpictogram, kies de begin- en einddatum en bevestig met **Ok**. |
| **Microservice** | Alleen op het tabblad **IT-weergave**. Kies een dienst, bijvoorbeeld optische tekenherkenning (OCR). Laat het veld leeg om alle diensten te vergelijken. |
| **Tijdsgroepen (alleen voor frequentie)** | Alleen op het tabblad **IT-weergave**. Groepeer de aantallen per uur, dag, week of maand. Dit heeft alleen invloed op de grafiek met de verwerkingsfrequentie. |
| **Filter** | Klik na elke wijziging op deze knop om de grafieken bij te werken. |
| **Wissen** | Herstelt de standaardfilters. Uw documenten blijven behouden. |

## Tijd tussen de processtappen

Op het tabblad **Bedrijfsvisie** ziet u hoeveel tijd er tussen twee stappen verstrijkt. De tijden worden weergegeven in uren, minuten en seconden.

| Grafiek | Betekenis |
| --- | --- |
| Gemiddelde duur | Vergelijk de tijd van validatie tot gereed, van gereed tot gevalideerd, van gevalideerd tot goedgekeurd, van de tweede goedkeuringsstap tot goedgekeurd en van goedgekeurd tot afgerond. |
| Gemiddelde duur bij andere organisaties | Vergelijk dezelfde stappen met die bij andere organisaties. Houd rekening met verschillen in de goedkeuringsprocedure. |
| Overzicht | Het minimum en maximum geven de kortste en langste tijd per stap aan. Een hoog maximum bij een laag gemiddelde kan wijzen op een enkele lange wachttijd. |

## Verwerking per dienst

<figure><img src="../.gitbook/assets/performance-metrics-it-nl-20261231.png" alt="Tabblad IT-weergave met de velden Microservice en Tijdsgroepen (alleen voor frequentie)"><figcaption><p>Kies op het tabblad IT-weergave een dienst en groepeer de aantallen per dag om het dagelijkse volume te vergelijken.</p></figcaption></figure>

Op het tabblad **IT-weergave** vergelijkt u bijvoorbeeld tekstherkenning, gegevensextractie en export.

| Grafiek | Betekenis |
| --- | --- |
| Gemiddelde duur | De tijd die een dienst gemiddeld nodig heeft om een document te verwerken. |
| Verwerkingsfrequentie | Het aantal documenten dat elke dienst per interval verwerkt. Kies **1 dag** om de dagen van de maand te vergelijken. |
| Overzicht | Vergelijk de kortste en langste verwerkingstijd per dienst om uitschieters op te sporen. |

Via het menu rechtsboven in elke grafiek downloadt u de afbeelding als SVG of PNG en de gegevens als CSV.

## Een vertraging onderzoeken

* Begin op het tabblad **Bedrijfsvisie**. Zit er veel tijd tussen validatie en goedkeuring? Controleer dan of documenten op een handmatige beoordeling wachten.
* Kies op het tabblad **IT-weergave** dezelfde periode. Vergelijk de duur van OCR en gegevensextractie met het aantal verwerkte documenten. Een groter volume op zich wijst nog niet op een storing.
* Blijft een grafiek leeg? Kies bij **Tijdseenheid** een langere periode en klik op **Filter**. Met **Wissen** herstelt u de standaardfilters. Bij de melding ‘Not Found’ is het ophalen van de gegevens mislukt. Dat betekent niet dat de verwerking nul seconden duurde. Noteer de fout-ID, de periode en het tabblad voor de helpdesk.

## Gerelateerde pagina’s

* [Analyse-dashboard](analytics-dashboard/README.md) voor doorlooptijden per document, leverancier en documenttype.
* [Loginstellingen](settings/log-settings/README.md) voor het filteren en exporteren van gebeurtenissen.
* [Rapportpagina](report-page.md) voor documentaantallen, gewijzigde velden en exportstatistieken.
