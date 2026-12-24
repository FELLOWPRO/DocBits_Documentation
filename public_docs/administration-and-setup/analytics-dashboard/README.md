# Analyse-dashboard

## Overzicht

Het Analytics Dashboard toont hoe lang documenten in elke fase van de import tot de export doorbrengen. U kunt knelpunten identificeren, organisaties, documenttypen en leveranciers met elkaar vergelijken, en uw resultaten vergelijken met de DocBits Global Average.

Elk document doorloopt verschillende fasen:

**New** (geïmporteerd) → **Running** (verwerking) → **Ready for Validation** (in afwachting van gebruikersbeoordeling) → **Pending Approval** (in afwachting van goedkeuring) → **Export** (voltooid & geëxporteerd)

In elke fase verstrijkt tijd — het Analytics Dashboard vertelt u precies **hoeveel** en **waar** u uw verbeteringen op moet richten.

### Twee soorten knelpunten

Het dashboard helpt u onderscheid te maken tussen:

* **Systeemknelpunten** — Hoe lang DocBits bezig is met automatische verwerking (OCR en tekstextractie, documentclassificatie, veldextractie, automatische validatie). Te optimaliseren via configuratie en systeembronnen.
* **Gebruikersknelpunten** — Tijd besteed aan het wachten op handmatige validatie en goedkeuring (wachttijd in de wachtrij, handmatige gegevenscorrectie, beoordeling en validatie, goedkeuringsworkflows). Te optimaliseren via workflow en toewijzing van middelen.

## Hoe activeren

Het Analytics Dashboard wordt aangestuurd door een module-instelling. Zodra deze is ingeschakeld, verschijnt er een item **Analytics Dashboard** in de linker zijbalk.

1. Navigeer naar **Settings → Document Processing → Module → Dashboard and Analytics**.
2. Schakel de optie **Analytics Dashboard** in.

<mark style="color:red;">**Note**</mark>: Het Analytics Dashboard vereist een **AI Dashboard Subscription**.

<mark style="color:red;">**Note**</mark>: Toegang tot het Analytics Dashboard is beperkt tot gebruikers met **administrator**rechten.

## Flow Types

Kies de juiste invalshoek voor uw analyse. Elk flowtype geeft u een ander perspectief op dezelfde gegevens.

| Flow Type            | Doel                                           | Kernvraag                                                           |
| -------------------- | ---------------------------------------------- | ------------------------------------------------------------------- |
| **Status**           | Volg de documentlevenscyclus van import tot export | _"Wat is de totale tijd van mijn documenten van import tot export?"_ |
| **Processing**       | Technische analyse van moduleprestaties         | _"Welke verwerkingsstappen zijn knelpunten?"_                        |
| **User Interaction** | Menselijke contactpunten en wachttijden         | _"Hoe lang wachten documenten op gebruikers?"_                      |

Gebruik de schakelaar **Flow Type** boven aan het dashboard om tussen perspectieven te wisselen.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-nl.png" alt="Processing-, User Interaction- en Status-weergaven van de analyse."><figcaption><p>Processing-, User Interaction- en Status-weergaven van de analyse.</p></figcaption></figure>

### Status Flow

Volgt het documenttraject van **New** tot **Exported** — nuttig voor end-to-end levenscyclusanalyse.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_status_flow-nl.png" alt="Status-weergave van de analyse."><figcaption><p>Status-weergave van de analyse.</p></figcaption></figure>

### Processing Flow

Analyseert prestaties over alle **technische verwerkingsmodules** (OCR, classificatie, extractie, validatie) — nuttig voor het identificeren van knelpunten aan de systeemkant.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-nl.png" alt="Processing-weergave met geaggregeerde flowstappen."><figcaption><p>Processing-weergave met geaggregeerde flowstappen.</p></figcaption></figure>

### User Interaction Flow

Richt zich op **menselijke contactpunten** — wachttijd in de wachtrij, handmatige validatie, beoordeling en goedkeuring — nuttig voor het identificeren van knelpunten in workflow en personeelsbezetting.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_user_interaction_flow-nl.png" alt="User Interaction-weergave zonder gegevens voor de geselecteerde filters."><figcaption><p>User Interaction-weergave zonder gegevens voor de geselecteerde filters.</p></figcaption></figure>

## Filteropties

U kunt meerdere filters combineren. Grafieken, kaarten en tabellen worden in realtime bijgewerkt op basis van de actieve filters.

### Zoeken

Vind direct elk document op **naam** of **unieke ID**.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_search-nl.png" alt="Analyse gefilterd op de term Validation."><figcaption><p>Analyse gefilterd op de term Validation.</p></figcaption></figure>

### Flow Steps

Selecteer specifieke stappen om uw analyse te richten. Het in- of uitschakelen van stappen herberekent ook de timingstatistieken van de andere componenten van het dashboard.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_flow_steps-nl.png" alt="Filter voor flowstappen boven het analyse-dashboard."><figcaption><p>Filter voor flowstappen boven het analyse-dashboard.</p></figcaption></figure>

### Sub-Organization, Document Type, Supplier, Group

Vergelijk prestaties tussen:

* **Sub-Organizations** — verschillende bedrijfsonderdelen of tenants
* **Document Types** — facturen, inkooporders, pakbonnen, enzovoort
* **Suppliers** — om te bepalen welke leveranciers de langste verwerkingstijden veroorzaken
* **Groups** — om prestaties te vergelijken tussen toegewezen gebruikersgroepen (beschikbaar voor de flowtypes **Status** en **User Interaction**)

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_dimensions-nl.png" alt="Analysefilters voor flowstappen, suborganisatie, documenttype en leverancier."><figcaption><p>Analysefilters voor flowstappen, suborganisatie, documenttype en leverancier.</p></figcaption></figure>

<mark style="color:red;">**Note**</mark>: Het filter **Group** geldt alleen voor documenten die **rechtstreeks aan een groep zijn toegewezen**. Documenten die aan een individuele gebruiker zijn toegewezen — zelfs als die gebruiker lid van een groep is — worden **niet** opgenomen in de resultaten van het groepsfilter.

### Alleen geëxporteerde documenten

Standaard ingeschakeld — alleen documenten die de export hebben voltooid, worden meegenomen in de statistieken van het dashboard.

<mark style="color:red;">**Note**</mark>: Het uitschakelen hiervan kan leiden tot onnauwkeurige gemiddelde waarden, omdat documenten die nog niet zijn voltooid ook in de berekeningen worden meegenomen.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_only_exported_toggle-nl.png" alt="Schakelaar voor alleen geëxporteerde documenten in de analyse."><figcaption><p>Schakelaar voor alleen geëxporteerde documenten in de analyse.</p></figcaption></figure>

### Tijdsbereik

Analyseer elke periode van **7 dagen** tot een **volledig jaar**, of stel een **aangepast bereik** in met de datumkiezer.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_time_range-nl.png" alt="Aangepast tijdsbereik in de Engelse filterbalk van de analyse."><figcaption><p>Aangepast tijdsbereik in de Engelse filterbalk van de analyse.</p></figcaption></figure>

## Flow Steps-kaarten

Elke kaart vertegenwoordigt een flowstap op basis van het geselecteerde **Flow Type**. De kaarten passen zich aan uw selectie aan — met levenscyclusfasen voor *Status*, verwerkingsmodules voor *Processing* of contactpunten met de gebruiker voor *User Interaction*.

Elke kaart toont:

* **Min, Avg, Max**-tijden voor de stap
* Een vergelijking tussen **uw Avg Time** en de **DocBits Global Average** (wanneer de vergelijkingsschakelaar aan staat)
* Een selectiecirkel om de stap **op te nemen of uit te sluiten** van de geaggregeerde timingberekeningen die worden gebruikt door de Average Time Chart, Time Trend Chart en Data Table

Een schakelaar **Select All** in de header laat u alle stappen tegelijk opnemen of uitsluiten.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_steps_card-nl.png" alt="Kaarten voor flowstappen met geaggregeerde verwerkingstijden."><figcaption><p>Kaarten voor flowstappen met geaggregeerde verwerkingstijden.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_step_toggle.png" alt="Stappen aan/uit schakelen"><figcaption></figcaption></figure>

### Compare with Global Average

De schakelaar **Compare with Global Average** bepaalt of de DocBits Global Average op de kaarten en in de grafiek wordt getoond. Wanneer deze is ingeschakeld, wordt de gemiddelde tijd op elke kaart van een kleurcode voorzien:

* **Green** — uw Avg Time is gelijk aan of lager dan de Global Average
* **Orange** — uw Avg Time is tot **+25%** boven de Global Average
* **Red** — uw Avg Time is **+25%** of meer boven de Global Average

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_global_average_comparison-nl.png" alt="Gemiddelde verwerkingstijd vergeleken met het wereldwijde gemiddelde."><figcaption><p>Gemiddelde verwerkingstijd vergeleken met het wereldwijde gemiddelde.</p></figcaption></figure>

## Average Time Chart

De Average Time Chart visualiseert hoe de verwerkingstijd is verdeeld over de geselecteerde flowstappen. Gebruik de selector **Group By** om over verschillende dimensies te vergelijken:

* **Flow Steps** — zie welke stappen de meeste tijd verbruiken
* **Sub-Organization** — zie verschillen tussen bedrijfsonderdelen
* **Document Type** — vergelijk verwerkingstijden tussen documenttypen
* **Supplier** — ontdek welke leveranciers de langste verwerkingstijden hebben
* **Group** — vergelijk tussen toegewezen gebruikersgroepen (alleen bij de flowtypes Status en User Interaction)

Wanneer **Compare with Global Average** is ingeschakeld, toont de grafiek ook de DocBits Global Average als benchmark.

<figure><img src="../../.gitbook/assets/analytics_dashboard_average_time_chart.png" alt="Average Time Chart"><figcaption></figcaption></figure>

## Top Documents

De kaart **Top Documents** somt individuele documenten op die overeenkomen met de actieve filterset, gerangschikt op totale tijdsduur.

* Schakelaar **Sort order** — wissel tussen **aflopend** (langzaamste eerst) en **oplopend** (snelste eerst).
* Vervolgkeuzelijst **Page size** en paginering — blader door de resultatenset.
* **Verberg / toon** een document via het oogpictogram ernaast — verborgen documenten worden uitgesloten van alle timingberekeningen op het dashboard.
* **Verberg / toon alle** documenten in het filter via het oogpictogram in de header.
* **Klik op een document** (bestandsnaam of voortgangsbalk) om de Document ID naar het klembord te kopiëren.

<figure><img src="../../.gitbook/assets/analytics_dashboard_top_documents.png" alt="Top Documents"><figcaption></figcaption></figure>

## Time Trend Chart

Volg prestatietrends in de tijd en signaleer afwijkingen. De Time Trend Chart toont de **Avg Time** van de momenteel geselecteerde flowstappen en kan worden gegroepeerd op:

* **Flow Steps** — één lijn per geselecteerde stap
* **Sub-Organization**
* **Document Type**
* **Supplier**
* **Group** (beschikbaar bij de flowtypes **Status** en **User Interaction**)

Zo kunt u een plotselinge piek voor een bepaalde leverancier of een geleidelijke toename voor een bepaald documenttype eenvoudig opsporen voordat dit een kritiek probleem wordt.

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend.png" alt="Time Trend Chart"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend_grouped.png" alt="Gegroepeerde Time Trend Chart"><figcaption></figcaption></figure>

## Data Table

De Data Table biedt volledige toegang tot alle onderliggende rijgegevens voor de actieve filterset.

* **Sleep kolommen naar het paneel Hidden Columns** (links van de tabel) om ze uit de weergave te verwijderen. Verborgen kolommen worden gebruikt voor aggregatie — **Min / Max / Avg**-timings worden dynamisch herberekend op basis van de zichtbare kolommen. Sleep een chip terug naar de tabel (of klik op het **+**-pictogram) om de kolom te herstellen.
* **Sorteer** door op kolomkoppen te klikken en **herschik** kolommen met drag-and-drop.
* **Download CSV** via de knop in de kaartheader — alleen de momenteel zichtbare kolommen worden geëxporteerd.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_data_table-nl.png" alt="Analyse-datatabel met Engelse kolomkoppen; documentwaarden zijn verborgen."><figcaption><p>Analyse-datatabel met Engelse kolomkoppen; documentwaarden zijn verborgen.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_hide_columns.png" alt="Kolommen verbergen om aggregaties te herberekenen"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_export.png" alt="Data Table als CSV exporteren"><figcaption></figcaption></figure>

## Touchless Intelligence

Het tabblad **Touchless Intelligence** toont hoeveel documenten zonder enige menselijke tussenkomst door DocBits lopen en waarom de andere stoppen. Zie [Touchless Intelligence](touchless-intelligence/).
