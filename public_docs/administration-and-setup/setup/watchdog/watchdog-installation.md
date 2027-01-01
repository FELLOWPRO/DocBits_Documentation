# WatchDog Installatie

<figure><img src="../../../.gitbook/assets/watchdog-installation-nl.svg" alt="Installatie van WatchDog en de belangrijkste vereisten."><figcaption><p>Installatie van WatchDog en de belangrijkste vereisten.</p></figcaption></figure>

> **Aanbevolen:** Gebruik de moderne installatie die hieronder wordt beschreven. WatchDog-configuraties worden nu rechtstreeks in de DocBits-applicatie aangemaakt, lokale configuratiebestanden zijn niet meer nodig.

## Vereisten

* Windows Server of Windows 10/11
* Beheerderstoegang (Administrator)
* Netwerkverbinding met de DocBits-API
* DocBits API Key (beschikbaar onder Settings → System & Administration → Watchdog → tabblad General)

## Installatiestappen

### 1. Maak de vereiste mappen aan

Maak een hoofdmap en submappen voor WatchDog aan:

```
C:\WatchDog\              ← WatchDog executable
C:\WatchDog\Import\       ← Watch folder for incoming documents
C:\WatchDog\Processed\    ← Success folder for processed documents
C:\WatchDog\Export\        ← Export folder for exported files
```

> **Opmerking:** Het wordt aanbevolen om lokale paden te gebruiken. UNC-netwerkpaden (bijv. `\\server\share`) worden ondersteund, maar kunnen een Polling Observer vereisen voor betrouwbare bestandsdetectie.

### 2. WatchDog downloaden

Open **Instellingen** in DocBits en zoek naar **Waakhond**. Open het tabblad **Algemeen** en klik op **Download nu** om `WatchDog.exe` te downloaden.

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-nl.png" alt="Downloadkaart voor WatchDog met de knop Download nu" width="717"><figcaption><p>De afbeelding toont de testomgeving. Gebruik de download in uw eigen DocBits-omgeving.</p></figcaption></figure>

Plaats het gedownloade bestand `WatchDog.exe` in `C:\WatchDog\`.

### 3. Configureer de API-verbinding

Open de **opdrachtprompt (CMD)** als **Administrator** en voer uit:

```powershell
cd C:\WatchDog
WatchDog.exe -api YOUR_API_KEY
```

Hiermee wordt WatchDog gekoppeld aan uw DocBits-organisatie en worden de configuraties automatisch opgehaald.

### 4. Installeren als Windows-service

```powershell
WatchDog.exe install
```

### 5. Start de service

```powershell
WatchDog.exe start
```

### 6. Maak configuraties aan in DocBits

Open **Instellingen**, zoek naar **Waakhond** en ga naar **Configuraties**.

* Kies **Nieuwe importconfiguratie** en selecteer dezelfde optie in het menu. Vul de bewaakte map in en geef aan waar de verwerkte bestanden terechtkomen.
* Kies **Nieuwe exportconfiguratie** voor een export. Selecteer de bestemming **Waakhond** en vul het pad voor de XML-bestanden in. Schakel **PDF exporteren** in als u ook een PDF wilt ontvangen.

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-nl.png" alt="Configuraties met de knoppen voor een nieuwe export of import en de kolommen van de lijst"><figcaption><p>Controleer bij een export of het documenttype en de suborganisatie overeenkomen met de configuratie.</p></figcaption></figure>

Zie [WatchDog configureren](watchdog-v2-configuration.md) voor de overige instellingen.

> **Belangrijk:** Exportconfiguraties vereisen een **documenttype**. Alle configuraties worden centraal in DocBits beheerd, niet in lokale configuratiebestanden.

### 7. Automatisch opstarten instellen

1. Open **Services** (`Win + R` → `services.msc`)
2. Zoek **WatchDog** in de lijst met services
3. Dubbelklik om de eigenschappen te openen
4. Kies bij **Opstarttype** de optie **Automatisch (vertraagd starten)**
5. Klik op **OK**

## Installatie controleren

Open **Waakhond** in **Instellingen**. Controleer op **Algemeen** of de status **Online** is en wanneer WatchDog voor het laatst contact heeft gemaakt met DocBits.

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-nl.png" alt="WatchDog-servicestatus op Algemeen met de laatste activiteit, de huidige versie en de vrije capaciteit"><figcaption><p>Online geeft aan dat WatchDog verbinding heeft met DocBits. Controleer in Logboeken of een specifiek document is geëxporteerd.</p></figcaption></figure>

Controleer bij een probleem ook het documentnummer en het tijdstip in **Logboeken**. Een actieve verbinding betekent op zichzelf nog niet dat een export is gelukt. Zie [Veelgestelde vragen en probleemoplossing](watchdog-admin-faq.md).

## Opdrachtoverzicht

| Opdracht | Beschrijving |
| :--- | :--- |
| `WatchDog.exe -api KEY` | API Key configureren |
| `WatchDog.exe install` | Installeren als Windows-service |
| `WatchDog.exe start` | De service starten |
| `WatchDog.exe stop` | De service stoppen |
| `WatchDog.exe debug` | Uitvoeren in consolemodus (voor probleemoplossing) |
| `WatchDog.exe remove` | De service verwijderen |
| `WatchDog.exe --version` | Huidige versie tonen |
| `WatchDog.exe --list-folders` | Geconfigureerde bewaakte mappen weergeven |
| `WatchDog.exe --add-folder PATH` | Een bewaakte map toevoegen |
| `WatchDog.exe --remove-folder PATH` | Een bewaakte map verwijderen |

---

## Legacy: V1-configuratie (verouderd)

De onderstaande V1-installatiemethode met lokale configuratiebestanden is **verouderd**. Gebruik in plaats daarvan de moderne, op de API gebaseerde installatie hierboven.

<details>
<summary>V1-installatie (klik om uit te klappen)</summary>

De vier archiefbeelden hieronder tonen de oude Engelstalige interface van versie 1. Gebruik voor versie 2 de stappen hierboven.

### WatchDog configureren in DocBits (V1)

1. **Toegang tot de WatchDog-instellingen**
   * Navigeer naar **Settings → System & Administration → Watchdog**
2. **Mapinstellingen**
   * Definieer de paden: `C:/WatchDog/Read` en `C:/WatchDog/Processed`

   <figure><img src="../../../.gitbook/assets/watchdog_folder_settings.png" alt="WatchDog V1 · Mappen voor het inlezen en verplaatsen van verwerkte bestanden"><figcaption><p>Mappen voor het inlezen en verplaatsen van verwerkte bestanden (V1, Engelstalig archiefbeeld).</p></figcaption></figure>

3. **Algemene instellingen**
   * Selecteer documenttypes, configureer de exportbestemming

   <figure><img src="../../../.gitbook/assets/watchdog_general_settings_doctypes.png" alt="WatchDog V1 · Documenttypen en exportbestemming in de algemene instellingen"><figcaption><p>Documenttypen en exportbestemming in de algemene instellingen (V1, Engelstalig archiefbeeld).</p></figcaption></figure>

4. **Exportconfiguraties**
   * Toont geconfigureerde exports voor on-premise verwerking

   <figure><img src="../../../.gitbook/assets/watchdog_export_configurations_list.png" alt="WatchDog V1 · Overzicht van exportconfiguraties voor lokale verwerking"><figcaption><p>Overzicht van exportconfiguraties voor lokale verwerking (V1, Engelstalig archiefbeeld).</p></figcaption></figure>

5. **Configuratie downloaden**
   * Download `watchdog-config.json` en plaats het in `C:\WatchDog\`

   <figure><img src="../../../.gitbook/assets/watchdog_download_configuration.png" alt="WatchDog V1 · Download van het lokale configuratiebestand"><figcaption><p>Download van het lokale configuratiebestand (V1, Engelstalig archiefbeeld).</p></figcaption></figure>

</details>

**Gerelateerde handleidingen** · [WatchDog](README.md)
