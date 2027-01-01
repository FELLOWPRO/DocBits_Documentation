---
description: 'P1: Een beslissingstabel tot de toewijzing volgen'
---

# P1: Een beslissingstabel tot de toewijzing volgen

Een beslissingstabel bepaalt **wie een document behandelt**. Zo kunt u twee facturen voor dezelfde kostenplaats op basis van het bedrag naar verschillende beoordelaars sturen. De tabel vergelijkt de documentvelden met uw regels en geeft gebruikers, groepen of beide terug.

In de Nederlandse workfloweditor heten de kaarten **AND** en **THEN** respectievelijk **EN** en **DAN**.

1. De **EN-kaart** voert de beslissingstabel uit en slaat de resultaten op.
2. De **DAN-kaart** gebruikt de resultaten om het document toe te wijzen of taken te maken.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4" %}

**Video:** Beslissingstabellen in toewijzingskaarten · 2:01 · [Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.vtt)

<details>

<summary>Transcriptie</summary>

**Beslissingstabellen in twee stappen** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=0.25)

Beslissingstabellen bepalen wie een document behandelt. In een workflow werken ze in twee stappen. Een EN-kaart voert de tabel uit en bewaart wat die teruggeeft. DAN-kaarten gebruiken dat om het document toe te wijzen of taken te maken.

**Succes, mislukte conditie of fout** · [0:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=16.85)

De EN-kaart slaagt als de tabel minstens één treffer voor het document teruggeeft. Zonder treffer eindigt ze als mislukte conditie en volgt ze het oranje pad. Zonder geselecteerde tabel of als de tabel niet kan lopen, eindigt ze als fout.

**Tabel uitvoeren en resultaten opslaan** · [0:33](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=33.95)

Voeg de EN-kaart ‘Beslissingstabel bevat resultaten’ toe en kies de beslissingstabel. Stel haar dan in om de teruggegeven gegevens op te slaan. Zonder dat hebben de kaarten erna niets om mee te werken.

**Eerste gebruiker krijgt het document, iedereen een taak** · [0:49](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=49.05)

Op het succespad geeft de DAN-kaart die toewijst aan de eerste teruggegeven gebruiker het document aan de eerste gebruiker uit de tabel. Elke teruggegeven gebruiker, ook de eerste, krijgt een taak of melding. Geef de taak een titel, beschrijving en prioriteit en kies of er ook een e-mail gaat. Groepen in de resultaten worden genegeerd.

**Geen velden: alles uit de tabel** · [1:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=76.416)

De kaart die het document sequentieel toewijst aan gebruiker of groep op basis van de beslissingstabel heeft daarentegen geen velden. Ze neemt gebruikers en groepen uit de tabel, elk met de prioriteit die de tabel geeft of een standaardwaarde. Aan het eind van de uitvoering krijgt de regel met het laagste prioriteitsnummer het document, tenzij een andere kaart het al direct heeft toegewezen.

**Welke kaart voor welke taak** · [1:40](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/decision-tables/v1/nl.mp4#t=100.38300000000001)

Kortom, om het document aan één persoon te geven en de rest te informeren, gebruikt u de kaart voor de eerste gebruiker. Laat de tabel alles beslissen, ook prioriteiten? Neem dan de sequentiële kaart zonder velden. Wilt u alleen taken? Gebruik dan de taakkaart voor resultaten van de beslissingstabel.

</details>

---

## Voorbeeld op deze pagina

In dit voorbeeld bepalen de kostenplaats en het factuurbedrag wie de factuur moet controleren.

| Regel | Kostenplaats | Totaalbedrag | Beoordelaar |
| ----- | ----------- | ------------ | ---------------------------- |
| 1 | 4711 | tot en met 1.000,00 | Beoordelaar A |
| 2 | 4711 | meer dan 1.000,00 | Beoordelaar B |

Kies gebruikers die in uw organisatie bestaan. Zorg dat de regels **elkaar niet overlappen**, zodat voor elke factuur precies één regel geldt.

---

## Stap 1: de beslissingstabel uitvoeren (AND-kaart)

Voeg de **EN-kaart** toe die controleert of de beslissingstabel resultaten bevat voor het document of de leveranciersorganisatie.

| Instelling     | Wat u kiest                                             |
| -------------- | ------------------------------------------------------- |
| Beslissingstabel | Kies de tabel die u wilt uitvoeren. In de video heet deze *Approval by cost center*. |
| Gegevens Opslaan | Kies **Bewaren**. |

> ⚠️ Kiest u **Niet bewaren**, dan kunnen de volgende DAN-kaarten de resultaten van de tabel niet gebruiken om het document toe te wijzen.

<figure><img src="../../../.gitbook/assets/decision-table-routing-01-store-returns-nl.png" alt="De lijst Gegevens Opslaan bevat Bewaren en Niet bewaren." width="426"><figcaption><p>Kies Bewaren zodat de volgende kaart de resultaten van de tabel kan gebruiken.</p></figcaption></figure>

### De drie uitkomstpaden

| Pad | Wanneer volgt de workflow dit pad? | Wat sluit u aan? |
| ----------------------------- | -------------------------------------------------------- | ----------------------------------------- |
| **Succes** | Ten minste één regel komt overeen met het document. | Sluit de toewijzingskaart of taakkaart uit stap 2 aan. |
| **Mislukte conditie** (oranje) | Geen enkele regel komt overeen met het document. | Kies een alternatief, bijvoorbeeld toewijzing aan een standaardgroep. |
| **Fout** (rood) | Er is geen tabel geselecteerd of de workflow kan de tabel niet uitvoeren. | Kies een alternatief en stuur een melding naar een beheerder. |

> ℹ️ Sluit ook de paden **Mislukte conditie** en **Fout** aan. Anders kan het document zonder behandelaar blijven en ontvangt niemand een melding.

---

## Stap 2: kies wat er met de resultaten gebeurt (THEN-kaart)

Sluit op het pad **Succes** de DAN-kaart aan die bij uw doel past.

| Uw doel | Kaart | Resultaat |
| ----------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Eén behandelaar aanwijzen en alle gebruikers informeren** | Toewijzen aan de eerste gebruiker en taken maken | De **eerste** gebruiker krijgt het document. Elke gebruiker uit de resultaten krijgt een taak of melding, ook de eerste. De kaart negeert groepen. |
| **De prioriteiten uit de tabel gebruiken** | Sequentieel toewijzen aan gebruikers of groepen | De kaart heeft geen velden. Voor elk resultaat geldt de prioriteit uit de tabel of een standaardwaarde. Aan het eind krijgt de gebruiker of groep met het **laagste prioriteitsnummer** het document, tenzij een andere kaart het al direct heeft toegewezen. |
| **Alleen taken maken** | Taken maken uit de resultaten | Elke gebruiker of groep krijgt een taak of melding. De kaart wijst het document zelf niet toe. |
| **Eén gebruiker of groep aanwijzen** | Direct toewijzen op basis van de beslissingstabel | Als meer regels overeenkomen, krijgt de **laatste** gebruiker of groep uit de resultaten het document. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-02-first-user-card-nl.png" alt="Het blauwe pad verbindt de EN-kaart met de DAN-kaart voor toewijzing aan de eerste gebruiker." width="670"><figcaption><p>De eerste gebruiker krijgt het document. Alle gebruikers uit de tabel krijgen ook een taak.</p></figcaption></figure>

### Taakinstellingen

| Instelling          | Betekenis                                        |
| ------------------- | ------------------------------------------------ |
| Taak/Melding | Kies **Taak** als de gebruiker iets moet doen. Kies **Melding** als u alleen informatie wilt doorgeven. |
| Titel en beschrijving | De gebruiker ziet beide in de takenlijst. In de video is de titel *Factuur controleren*. |
| Prioriteit | Kies de prioriteit van de taak. In de video is dat **Hoog**. |
| E-mail verzenden | Kies **WAAR** om de gebruiker ook per e-mail te informeren. |

<figure><img src="../../../.gitbook/assets/decision-table-routing-04-task-settings-nl.png" alt="De taak Factuur controleren heeft prioriteit Hoog. E-mail verzenden staat op WAAR." width="326"><figcaption><p>Geef de taak een titel en een instructie. Kies de prioriteit en geef aan of u ook een e-mail wilt sturen.</p></figcaption></figure>

### Andere kaarten voor beslissingstabellen

| Kaart                                                                                                 | Gebruik                                                                       |
| ----------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Sequentieel toewijzen met een vaste prioriteit | U stelt de prioriteit op de kaart zelf in. |
| Toewijzen en een taak maken met een toewijzingsprioriteit | Eén kaart verzorgt de sequentiële toewijzing en maakt de taak. |
| De eerste gebruiker aan de leverancier toewijzen | De eerste gebruiker uit de tabel wordt verantwoordelijk voor de leverancier. |

---

## Wanneer meerdere regels passen

Als meerdere regels overeenkomen, bepaalt de kaart wie het document krijgt.

| Kaart                          | Wie het document krijgt                       |
| ------------------------------ | --------------------------------------------- |
| Eerste gebruiker en taken voor iedereen | De **eerste** gebruiker uit de resultaten |
| Direct toewijzen op basis van de tabel | De **laatste** gebruiker of groep uit de resultaten |
| Sequentieel toewijzen | De gebruiker of groep met het **laagste prioriteitsnummer** |

> ⚠️ Meerdere treffers betekenen **niet** dat al die gebruikers moeten goedkeuren. Vertrouw niet op de rijvolgorde in de tabel. Als de volgorde ertoe doet, stel dan prioriteiten in de tabel in en gebruik de sequentiële kaart.

<figure><img src="../../../.gitbook/assets/decision-table-routing-06-which-card-nl.png" alt="Drie mogelijkheden om het document aan de eerste gebruiker of op volgorde van prioriteit toe te wijzen of alleen taken te maken." width="800"><figcaption><p>Kies de DAN-kaart op basis van wie het document moet krijgen en wie een taak nodig heeft.</p></figcaption></figure>

---

## Uw configuratie testen

Gebruik uitsluitend testgebruikers en testdocumenten. De EN-kaart voert de beslissingstabel ook in de testmodus uit.

| #   | Test                                   | Verwacht resultaat                                  |
| --- | -------------------------------------- | --------------------------------------------------- |
| 1 | Kostenplaats 4711, bedrag 1.000,00 | Beoordelaar A |
| 2 | Kostenplaats 4711, bedrag 1.000,01 | Beoordelaar B |
| 3 | Kostenplaats 9999, geen passende regel | Het oranje pad voert de alternatieve actie uit. |
| 4   | Beide regels passen (overlappende bedragen) | Hangt af van de kaart (zie "Wanneer meerdere regels passen") |
| 5 | U kiest **Niet bewaren** bij **Gegevens Opslaan**. | De volgende kaart kan het document niet op basis van deze resultaten toewijzen. |
| 6 | De gebruiker uit het resultaat is verwijderd. | Het pad **Fout** voert de alternatieve actie uit. |

Controleer op het document wie het heeft gekregen en welke taken zijn aangemaakt. Bekijk daarna in het logboek van de workflow welk pad is gevolgd.

[Verder leren](./) · [Trainingskit](workflow-training-kit.md)
