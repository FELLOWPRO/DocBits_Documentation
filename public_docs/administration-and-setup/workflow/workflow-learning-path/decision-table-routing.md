---
description: 'P1: Een beslissingstabel tot de toewijzing volgen'
---

# P1: Een beslissingstabel tot de toewijzing volgen

Een beslissingstabel bepaalt **wie een document behandelt** in een Workflow. Hij controleert de velden van het document tegen uw regels en geeft gebruikers, groepen of beide terug. Workflow-kaarten gebruiken die resultaten daarna om het document toe te wijzen of taken te maken.

Hij werkt in **twee stappen**:

1. Een **AND-kaart** voert de beslissingstabel uit en slaat de resultaten op.
2. **THEN-kaarten** lezen de opgeslagen resultaten en wijzen het document toe of maken taken.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4" %}

**Video:** Beslissingstabellen in toewijzingskaarten · 1:59 · [Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.vtt)

<details>

<summary>Transcriptie</summary>

**Beslissingstabellen in twee stappen** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=0.25)

Beslissingstabellen bepalen wie een document behandelt. In een Workflow werken ze in twee stappen. Een And-kaart voert de beslissingstabel uit en bewaart wat die teruggeeft. Then-kaarten gebruiken die resultaten om het document toe te wijzen of taken te maken.

**Succes, mislukte conditie of fout** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=16.15)

De And-kaart slaagt als de tabel minstens één treffer voor het document teruggeeft. Zonder treffer eindigt hij als mislukte conditie en volgt hij het oranje pad voor mislukte condities. Zonder geselecteerde tabel, of als de tabel niet kan uitvoeren, eindigt hij als fout.

**Tabel uitvoeren en resultaten opslaan** · [0:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=31.25)

Voeg de And-kaart Decision table has returns toe en kies de beslissingstabel. Stel die dan in om de teruggegeven gegevens op te slaan. Zonder dat hebben de kaarten erna niets om mee te werken.

**Eerste gebruiker krijgt het document, iedereen een taak** · [0:46](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=46.283)

Op het pad Success geeft de Then-kaart Assign the document based on the first user return het document aan de eerste gebruiker die de tabel teruggeeft. Elke teruggegeven gebruiker, ook de eerste, krijgt een taak of melding. Geef de taak een titel, een beschrijving en een Priority, en kies of er ook een e-mail wordt verstuurd. Groepen in de resultaten worden genegeerd.

**Geen velden: alles uit de tabel** · [1:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=76.483)

De kaart Assign the document sequentially to User or Group based on decision table heeft daarentegen helemaal geen velden. Hij neemt gebruikers en groepen uit de tabel, elk met de prioriteit die de tabel teruggeeft, of een standaardwaarde. Aan het einde van de uitvoering krijgt de regel met het laagste prioriteitsnummer het document, tenzij een andere kaart het al direct heeft toegewezen.

**Welke kaart voor welke taak** · [1:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=98.916)

Kortom: om het document aan één persoon te geven en alle anderen te informeren, gebruikt u de kaart voor de eerste gebruiker. Laat u de tabel alles beslissen, inclusief prioriteiten, gebruik dan de sequentiële kaart zonder velden. Wilt u alleen taken maken, gebruik dan de taakkaart voor resultaten van de beslissingstabel.

</details>

---

## Voorbeeld op deze pagina

Facturen worden gerouteerd op Cost center en bedrag:

| Regel | Cost center | Total amount | Returns                      |
| ----- | ----------- | ------------ | ---------------------------- |
| 1     | 4711        | tot 1,000.00 | Beoordelaar A (gebruiker)    |
| 2     | 4711        | boven 1,000.00 | Beoordelaar B (gebruiker)  |

Zorg dat de regels **niet overlappen**, zodat elk document precies op één regel past. Gebruik gebruikers die in uw organisatie bestaan.

---

## Stap 1: de beslissingstabel uitvoeren (AND-kaart)

Voeg de AND-kaart **"Decision table … has returns for the document or supplier organisation. Store returned data for use in subsequent cards."** toe.

| Instelling     | Wat u kiest                                             |
| -------------- | ------------------------------------------------------- |
| Decision table | De tabel die u wilt uitvoeren, bijv. *Approval by cost center* |
| Returned data  | **Store**                                               |

> ⚠️ **Belangrijk:** als u *Do not store* kiest, hebben de THEN-kaarten erna niets om mee te werken en wijzen ze niemand toe.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-en.png" alt="Workflow-builder: een When-conditie op Document type Invoice leidt naar de Logic-kaart Decision table, met Returned data ingesteld op Store." width="800"><figcaption><p>De AND-kaart voert de tabel uit en slaat de resultaten op</p></figcaption></figure>

### De drie uitkomstpaden

| Pad                           | Wanneer het gebeurt                                      | Wat u aansluit                            |
| ----------------------------- | -------------------------------------------------------- | ----------------------------------------- |
| **Success**                   | De tabel geeft minstens één treffer voor het document terug | Uw toewijzings- of taakkaart (stap 2)  |
| **Failed condition** (oranje) | Geen regel past bij het document                         | Een fallback, bijv. toewijzen aan een standaardgroep |
| **Error** (rood)              | Er is geen beslissingstabel geselecteerd, of de tabel kan niet uitvoeren | Een fallback en een melding aan een beheerder |

> ℹ️ Sluit altijd de paden **Failed condition** en **Error** aan. Anders blijft het document zonder toewijzing en wordt niemand geïnformeerd.

---

## Stap 2: kies wat er met de resultaten gebeurt (THEN-kaart)

Sluit een van deze kaarten aan op het pad **Success**:

| Uw doel                                                     | Kaart                                                                                               | Wat hij doet                                                                                                                                                                                                                                              |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Eén persoon heeft het document, alle anderen worden geïnformeerd** | *Assign the document based on the first user return of the decision table and create a task for all* | Wijst het document toe aan de **eerste** teruggegeven gebruiker. **Elke** teruggegeven gebruiker krijgt een taak of melding, ook de eerste. Groepen in de resultaten worden genegeerd.                                                                |
| **De tabel beslist alles, inclusief prioriteit**            | *Assign the document sequentially to User / Group based on decision table*                          | Heeft geen velden. Neemt gebruikers en groepen uit de tabel, elk met de prioriteit die de tabel teruggeeft of een standaardwaarde. Aan het einde van de uitvoering krijgt de regel met het **laagste prioriteitsnummer** het document, tenzij een andere kaart het al direct heeft toegewezen. |
| **Alleen taken maken, geen toewijzing**                     | *Assign task with title … to user/group return of decision table*                                   | Maakt een taak of melding voor elke teruggegeven gebruiker of groep. Het document zelf wordt niet toegewezen.                                                                                                                                            |
| **Toewijzen aan één gebruiker of groep**                    | *Assign document to user/group based on decision table*                                             | Wijst het document toe aan de teruggegeven gebruiker of groep. Passen meerdere regels, dan wint de **laatste** treffer.                                                                                                                                  |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-en.png" alt="Workflow-builder met de kaart Decision table die op zijn pad Success is verbonden met de Assignee-kaart Assign the document based on the first user return of the decision table and create a task for all." width="800"><figcaption><p>De kaart voor de eerste gebruiker op het pad Success</p></figcaption></figure>

### Taakinstellingen

| Instelling          | Betekenis                                        |
| ------------------- | ------------------------------------------------ |
| Task / Notification | Een taak vraagt om actie; een melding informeert alleen |
| Title / Description | Wordt aan de gebruiker in zijn takenlijst getoond |
| Priority            | Low / Medium / High                              |
| Notify via email    | De gebruiker ook per e-mail op de hoogte stellen |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-en.png" alt="Workflow-builder: de kaart voor de eerste gebruiker ingevuld met titel Check invoice, beschrijving Check the invoice and approve it, Priority High en e-mailmelding aan, plus een tweede Assignee-kaart Assign the document sequentially to User / Group based on decision table zonder velden." width="800"><figcaption><p>De kaart voor de eerste gebruiker ingevuld, plus de sequentiële kaart zonder velden</p></figcaption></figure>

### Andere kaarten voor beslissingstabellen

| Kaart                                                                                                 | Gebruik                                                                       |
| ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| *Assign the document sequentially to user/group based on decision table, with priority of …*          | Zoals de sequentiële kaart hierboven, maar u stelt de prioriteit zelf op de kaart in |
| *Assign the document to and create a task … return of decision table. Set an assignment priority of …* | Sequentiële toewijzing plus een taak in één kaart                             |
| *Assign the first returned user of the decision table to the supplier*                                 | Leveranciersprocessen: stelt de verantwoordelijke gebruiker van de leverancier in |

---

## Wanneer meerdere regels passen

Wie het document krijgt, hangt af van de kaart:

| Kaart                          | Wie het document krijgt                       |
| ------------------------------ | --------------------------------------------- |
| First user return + tasks      | De **eerste** teruggegeven gebruiker          |
| Assign based on decision table | De **laatste** teruggegeven gebruiker of groep |
| Sequential (user and/or group) | De regel met het **laagste prioriteitsnummer** |

> ⚠️ Meerdere treffers betekenen **niet** dat al die gebruikers moeten goedkeuren. Vertrouw niet op de rijvolgorde in de tabel. Als de volgorde ertoe doet, stel dan prioriteiten in de tabel in en gebruik de sequentiële kaart.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-en.png" alt="Drie Then-kaarten vergeleken: toewijzen aan de eerste gebruiker en taken maken, sequentieel toewijzen zonder velden, en taken maken uit de resultaten, elk met een beschrijving van één regel." width="800"><figcaption><p>Welke Then-kaart voor welke taak</p></figcaption></figure>

---

## Uw configuratie testen

Test alleen met testgebruikers en testdocumenten. De AND-kaart voert de beslissingstabel echt uit, ook in de testmodus.

| #   | Test                                   | Verwacht resultaat                                  |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1   | Cost center 4711, bedrag 1,000.00      | Beoordelaar A                                       |
| 2   | Cost center 4711, bedrag 1,000.01      | Beoordelaar B                                       |
| 3   | Cost center 9999 (geen regel past)     | Oranje pad → fallback                               |
| 4   | Beide regels passen (overlappende bedragen) | Hangt af van de kaart (zie "Wanneer meerdere regels passen") |
| 5   | Returned data ingesteld op *Do not store* | Er wordt niets toegewezen                         |
| 6   | De teruggegeven gebruiker is verwijderd | Error → fallback                                   |

Controleer het resultaat op het document zelf (de toegewezene en de taken) en in het Workflow-log.

[Verder leren](./) · [Trainingskit](workflow-training-kit.md)
