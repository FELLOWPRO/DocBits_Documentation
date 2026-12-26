# WatchDog

**1. Wat WatchDog is en waar het draait**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part1/v1/en.mp4" %}

**2. Hoe het werkt en hoe het verschilt van de cloud**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part2/v1/en.mp4" %}

**3. Het traject van een document door het systeem**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-overview-part3/v1/en.mp4" %}

<figure><img src="../../../.gitbook/assets/watchdog-overview-nl.svg" alt="WatchDog: mapbewaking, verwerking in DocBits en exportbestemmingen."><figcaption><p>WatchDog: mapbewaking, verwerking in DocBits en exportbestemmingen.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/watchdog-infographic-en.png" alt="Infographic over WatchDog"><figcaption><em>Afbeelding · Engels</em> — </figcaption></figure>

**WatchDog** is een Windows-gebaseerde on-premise service die lokale mappen controleert op binnenkomende documenten, deze ter verwerking uploadt naar de DocBits Cloud en voltooide documenten terug exporteert naar lokale mappen of ERP-systemen.

## Belangrijkste functies

* **Automatische mapbewaking** — bewaakt lokale paden en UNC-netwerkpaden op nieuwe PDF's
* **Ondersteuning voor meerdere configuraties** — meerdere import-/exportconfiguraties per instantie
* **6 exportmethoden** — Local Folder, Infor IDM, Infor BOD, ION API, GLS840MI, REST API
* **Auto-Update** — automatische versie-updates met rollback bij een fout
* **Beheer op afstand** — herstarten, bijwerken en configureren via de DocBits-UI

## Snelstart

<figure><img src="../../../.gitbook/assets/watchdog_v2_01-20261207.png" alt="Tabblad General van WatchDog"><figcaption></figcaption></figure>

### 1. WatchDog downloaden

Download `WatchDog.exe` via **Settings → System & Administration → Watchdog → Tabblad Algemeen** in de DocBits-applicatie.

### 2. Configureren met API Key

Open de **opdrachtprompt als beheerder** en voer uit:

```powershell
WatchDog.exe -api YOUR_API_KEY
```

> **Opmerking:** De API Key is beschikbaar in uw DocBits-instellingen op het tabblad WatchDog General. Hiermee koppelt u WatchDog aan uw DocBits-organisatie.

### 3. Installeren als Windows-service

```powershell
WatchDog.exe install
WatchDog.exe start
```

### 4. Configuraties maken in DocBits

Alle import- en exportconfiguraties worden rechtstreeks in de **DocBits-applicatie** gemaakt:

**Settings → System & Administration → Watchdog → Tabblad Configuraties**

* **Import Configurations** — definieer bewaakte mappen en documenttypen
* **Exportconfiguraties** — definieer exportbestemmingen, XSLT-templates en exportmethoden

> **Belangrijk:** Voor exportconfiguraties is een **documenttype** (`doc_type`) vereist. Configuraties zonder documenttype worden geweigerd.

### 5. Automatisch starten (optioneel)

Om WatchDog automatisch bij het opstarten te laten starten:

1. Open **Services** (`Win + R` → `services.msc`)
2. Zoek **WatchDog** in de lijst
3. Stel **Startup Type** in op **Automatic (Delayed Start)**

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
