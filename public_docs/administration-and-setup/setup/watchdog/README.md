# WatchDog

**Hoe komt een scan uit uw kantoor in het ERP-systeem?**

WatchDog draait als Windows-service in uw netwerk. De service haalt nieuwe documenten uit de bewaakte mappen en stuurt ze naar DocBits. Na de verwerking haalt WatchDog de lokale exporttaken op en levert de resultaten af in de doelmap of het ERP-systeem.

**1. Welke mappen bewaakt WatchDog?**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part1/c12f68f812be/nl.mp4" %}

[Bekijken met Nederlandse ondertitels · 2:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/0f55dedddf61bf6c/index.html?v=short-watchdog-overview-part1)

**2. Wanneer hebt u WatchDog nodig en wanneer volstaat de cloud?**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part2/a6eeea53cd56/nl.mp4" %}

[Bekijken met Nederlandse ondertitels · 1:56](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/0f55dedddf61bf6c/index.html?v=short-watchdog-overview-part2)

**3. Van de scannermap via DocBits naar het ERP-systeem**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part3/57f32a635ff6/nl.mp4" %}

[Bekijken met Nederlandse ondertitels · 2:16](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/nl/0f55dedddf61bf6c/index.html?v=short-watchdog-overview-part3)

<figure><img src="../../../.gitbook/assets/watchdog-overview-nl.svg" alt="WatchDog: mapbewaking, verwerking in DocBits en exportbestemmingen."><figcaption><p>WatchDog: mapbewaking, verwerking in DocBits en exportbestemmingen.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/watchdog-chart-nl-de1c2ac56f.png" alt="WatchDog stuurt documenten naar DocBits en haalt de resultaten op voor lokale bestemmingen."><figcaption><p>WatchDog stuurt documenten naar DocBits en haalt de resultaten op voor lokale bestemmingen.</p></figcaption></figure>

## Belangrijkste functies

* **Automatische mapbewaking** — bewaakt lokale paden en UNC-netwerkpaden op nieuwe PDF's
* **Ondersteuning voor meerdere configuraties** — meerdere import-/exportconfiguraties per instantie
* **6 exportmethoden** — Local Folder, Infor IDM, Infor BOD, ION API, GLS840MI, REST API
* **Auto-Update** — automatische versie-updates met rollback bij een fout
* **Beheer op afstand** — herstarten, bijwerken en configureren via de DocBits-UI

## Snelstart

<figure><img src="../../../.gitbook/assets/watchdog-tabs-nl-ef657423be.png" alt="Open WatchDog in de instellingen en kies het tabblad Algemeen."><figcaption><p>Open WatchDog in de instellingen en kies het tabblad Algemeen.</p></figcaption></figure>

### 1. WatchDog downloaden

<figure><img src="../../../.gitbook/assets/watchdog-download-nl-45c1e33e1a.png" alt="Kies Download nu voor het Windows-installatieprogramma."><figcaption><p>Kies Download nu voor het Windows-installatieprogramma.</p></figcaption></figure>

### 2. Configureren met een API-sleutel

Open de **opdrachtprompt als administrator** en voer uit:

```powershell
WatchDog.exe -api YOUR_API_KEY
```

> U vindt de API-sleutel van uw organisatie in WatchDog op het tabblad **Algemeen**. Houd deze sleutel geheim.

### 3. Installeren als Windows-service

```powershell
WatchDog.exe install
WatchDog.exe start
```

### 4. Configuraties maken in DocBits

Alle import- en exportconfiguraties worden rechtstreeks in de **DocBits-applicatie** gemaakt:

Open WatchDog in de instellingen en kies het tabblad Configuraties.

* **Importconfiguraties** — definieer bewaakte mappen en documenttypen
* **Exportconfiguraties** — definieer exportbestemmingen, XSLT-templates en exportmethoden

> **Belangrijk:** Voor exportconfiguraties is een **documenttype** (`doc_type`) vereist. Configuraties zonder documenttype worden geweigerd.

### 5. Automatisch starten (optioneel)

Om WatchDog automatisch bij het opstarten te laten starten:

1. Open **Services** (`Win + R` → `services.msc`)
2. Zoek **WatchDog** in de lijst
3. Stel **Opstarttype** in op **Automatisch (vertraagd starten)**

## Opdrachtenoverzicht

| Opdracht | Beschrijving |
| :--- | :--- |
| `WatchDog.exe -api KEY` | API Key configureren en verbinden met DocBits |
| `WatchDog.exe install` | Installeren als Windows-service |
| `WatchDog.exe start` | De service starten |
| `WatchDog.exe stop` | De service stoppen |
| `WatchDog.exe debug` | Uitvoeren in consolemodus voor probleemoplossing |
| `WatchDog.exe --version` | Huidige versie tonen |
| `WatchDog.exe --list-folders` | Geconfigureerde bewaakte mappen weergeven |
| `WatchDog.exe remove` | De service verwijderen |

## Meer informatie

* [WatchDog-installatie](watchdog-installation.md)
* [WatchDog-configuratie](watchdog-v2-configuration.md)
* [WatchDog Admin FAQ](watchdog-admin-faq.md)
