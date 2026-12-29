# Analyse

> **This page describes a screen that DocBits no longer shows.** DocBits heeft de pagina **Analytics** vervangen door **Activity & Audit**, en `/settings/analytics` opent nu het tabblad **Sign-ins**. Zie [Aanmeldingsanalyses](../global-settings/groups-users-and-permissions/users/login-analytics.md). De onderstaande secties beschrijven het oude scherm.

Open **Settings → Activity Logging → Analytics** met een account van een organisatiebeheerder. Deze pagina bundelt logactiviteit, authenticatiegebeurtenissen, API-gebruik en een managementoverzicht. Begin met **Logs Analytics**. Kies **View Event Logs** om de gebeurtenissenlijst te openen en een afzonderlijke vermelding te onderzoeken.

<figure><img src="../../../.gitbook/assets/dbdc-13-analytics-overview-nl-20261030-final.png" alt="Huidige Nederlandse Analyse-weergave in Dev met vier tabbladen, tijdsbereik-, ernst- en dienstfilters en vier samenvattingskaarten"><figcaption><p>Huidige Nederlandse Dev-weergave. De aantallen horen bij de testomgeving en zullen in uw organisatie anders zijn.</p></figcaption></figure>

## Tabbladen

| Tabblad | Beschrijving |
|---------|--------------|
| **Logs Analytics** | Verdeling van logniveaus, tijdsverloop en uitsplitsing per dienst. |
| **Auth Security** | Authenticatiegebeurtenissen, inlogpogingen en beveiligingsstatistieken. |
| **API Metrics** | Aantallen API-aanvragen, responstijden en foutpercentages. |
| **Executive Dashboard** | Overzicht voor organisatiebeheerders; de beschikbaarheid hangt af van uw rol. |

Elk tabblad heeft eigen periode-instellingen. Controleer de geselecteerde periode opnieuw wanneer u van tabblad wisselt.

## Logfilters

| Filter | Beschrijving |
|--------|--------------|
| **Time Range** | Kies **Last Hour**, **Today**, **Last 7 Days**, **Last 30 Days** of **Custom**. De aangepaste keuze toont velden voor de begin- en einddatum met tijd. |
| **Severity** | Klik op **Debug** (Debug), **Info**, **Warning** of **Error** om dat niveau op te nemen of uit te sluiten. Het getal op elk filter toont het huidige aantal. |
| **Service** | Selecteer een of meer diensten waarvan u de gebeurtenissen wilt bekijken. |

## Samenvattingskaarten

Onder de filters staan vier kaarten:

| Kaart | Beschrijving |
|-------|--------------|
| **Peak Activity** | Tijdstip met het hoogste logvolume en het bijbehorende aantal. |
| **Errors** | Aantal fouten in de geselecteerde periode. |
| **Warnings** | Aantal waarschuwingen in de geselecteerde periode. |
| **Top Source** | Dienst die de meeste logs produceert, met het aantal. |

## Monitoring van echte gebruikers (RUM)

Als browsertelemetrie beschikbaar is, toont de RUM-sectie prestatiestatistieken van de frontend. De beschikbare gegevens hangen af van de omgeving en de periode. Een leeg diagram, een melding dat gegevens ontbreken of een laadindicator is geen meetresultaat.

## Logdiagrammen en downloads

Kies in **Logs Analytics** een van deze weergaven:

| Weergave | Beschrijving |
|----------|--------------|
| **Severity** | Cirkeldiagram met de verdeling van logniveaus. |
| **Timeline** | Lijndiagram met het logvolume door de tijd. |
| **Service** | Staafdiagram met de uitsplitsing per dienst. |

Open in het diagram **Timeline** het menu rechtsboven en kies **Download SVG**, **Download PNG** of **Download CSV**. Deze opties gaan over het getoonde diagram; andere diagrammen bieden mogelijk niet dezelfde werkbalk.

Als er geen gegevens beschikbaar zijn, probeer dan een ruimer **Time Range** of minder filters voor **Severity**.

## JavaScript-fouten met stacktraces

Als deze kaart beschikbaar is, geeft het omgevingslabel aan op welke omgeving de fouten betrekking hebben, bijvoorbeeld **dev only**. De kaart bevat recente browseruitzonderingen, begrensd tot 24 uur. **Copy all JSON** kopieert de vermeldingen die momenteel in deze kaart zijn geladen, niet het volledige gebeurtenissenlog. De actie plaatst JSON-tekst op het klembord. De knop is uitgeschakeld als de lijst leeg is.

Klik bij een beschikbare vermelding op het bericht om de stacktrace uit te klappen. Met de rijacties kopieert u die vermelding als JSON of kopieert u de stacktrace. Een tracelink verschijnt alleen als de vermelding een trace-ID heeft.

**Gerelateerde handleidingen** · [Activity Logging](README.md)
