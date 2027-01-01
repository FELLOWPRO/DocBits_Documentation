# WatchDog Configuratie

Deze handleiding legt uit hoe u de WatchDog-service binnen de DocBits-applicatie configureert. Alle configuraties worden rechtstreeks beheerd onder **Settings → System & Administration → Watchdog**.

<figure><img src="../../../.gitbook/assets/watchdog-configuration-nl.svg" alt="WatchDog-configuratie: functies van de vier tabbladen."><figcaption><p>WatchDog-configuratie: functies van de vier tabbladen.</p></figcaption></figure>

---

## 1. Tabblad Algemeen <a href="#id-1.-tabblad-general" id="id-1.-tabblad-general"></a>

Open **Instellingen** en zoek naar **Waakhond**. Op **Algemeen** ziet u bovenaan de servicestatus. Daaronder vindt u de download, installatie-instructies en instellingen voor automatische updates.

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-nl.png" alt="Downloadkaart voor WatchDog met de knop Download nu" width="717"><figcaption><p>De afbeelding toont de testomgeving. Gebruik de download in uw eigen DocBits-omgeving.</p></figcaption></figure>

### 1.1 Download en installatie

* Download de nieuwste `WatchDog.exe` via **Download nu** op het tabblad **Algemeen**
* Kopieer de getoonde API-sleutel
* Voer de configuratieopdracht uit in een opdrachtprompt met Administrator-rechten:

```powershell
WatchDog.exe -api YOUR_API_KEY
```

### 1.2 Schema voor automatische updates

| Optie | Interval |
| :--- | :--- |
| On Startup Only | Eenmalig controleren bij het opstarten |
| Hourly | Elke 3600 seconden |
| Daily | Elke 86400 seconden |
| Weekly | Elke 604800 seconden |

---

## 2. Tabblad Configuraties <a href="#id-2.-tabblad-configurations" id="id-2.-tabblad-configurations"></a>

Maak import- en exportconfiguraties aan en beheer ze. Alle configuraties worden rechtstreeks in DocBits aangemaakt, lokale configuratiebestanden zijn niet nodig.

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-nl.png" alt="Configuraties met de knoppen voor een nieuwe export of import en de kolommen van de lijst"><figcaption><p>Controleer bij een export of het documenttype en de suborganisatie overeenkomen met de configuratie.</p></figcaption></figure>

### 2.1 Importconfiguraties

Open **Configuraties** en kies **Nieuwe importconfiguratie**. Selecteer in het menu opnieuw **Nieuwe importconfiguratie**. Geef de configuratie een naam en kies de map die WatchDog moet bewaken.

<figure><img src="../../../.gitbook/assets/watchdog-import-1164-nl.png" alt="Nieuwe importconfiguratie met de configuratienaam, suborganisatie, het documenttype en de twee mappaden" width="600"><figcaption><p>Vul het bewaakte mappad in. Met het tweede pad bepaalt u waar de bestanden na een geslaagde import terechtkomen.</p></figcaption></figure>

| Veld | Beschrijving |
| :--- | :--- |
| **Configuratienaam** | Weergavenaam van deze configuratie |
| **Mappad van de bewakingsfunctie** | Map die op nieuwe documenten wordt bewaakt (verplicht) |
| **Pad naar de succesvolle map** | Waarheen bestanden na een geslaagde import worden verplaatst |
| **Documenttype** | INVOICE, CREDIT\_NOTE, PURCHASE\_ORDER enzovoort |
| **Suborganisatie** | Optioneel: documenten naar een specifieke suborganisatie routeren |

### 2.2 Exportconfiguraties

Open **Configuraties** en kies **Nieuwe exportconfiguratie**. Geef op welke documenten u wilt exporteren en waar ze terecht moeten komen.

> **Belangrijk:** Exportconfiguraties **vereisen nu een documenttype** (`doc_type`). Configuraties zonder documenttype worden door het systeem geweigerd.

| Veld | Beschrijving |
| :--- | :--- |
| **Configuratietitel** | Naam van de exportconfiguratie |
| **Documenttype** | Verplicht: INVOICE, CREDIT\_NOTE enzovoort |
| **Exporteren** | Hoe documenten worden geëxporteerd (zie hieronder) |
| **XML-export** | Doelmap voor mapexports |
| **Uitvoeringsvolgorde** | Prioriteit wanneer meerdere configuraties overeenkomen (standaard: 1) |
| **XSLT-sjabloon** | Optioneel: sjabloon voor XML-transformatie |

### 2.3 Exportmethoden

| Methode | Beschrijving |
| :--- | :--- |
| **Waakhond** | XML exporteren naar een lokale map of netwerkmap. Schakel **PDF exporteren** in als u ook het PDF-bestand nodig hebt. |
| **Infor IDM** | Uploaden naar Infor Document Management |
| **Infor BOD** | BOD-XML versturen naar Infor ERP / SAP |
| **ION API** | Infor ION API-endpoints aanroepen |
| **GLS840MI** | M3-batchverwerking (via REST API) |
| **REST API** | Versturen naar een externe API met ION OAuth-authenticatie |

<figure><img src="../../../.gitbook/assets/watchdog-export-1164-nl.png" alt="Basisgegevens van een nieuwe exportconfiguratie met Waakhond als bestemming"><figcaption><p>Kies Waakhond bij Exporteren en vul bij XML-export het volledige mappad in. Schakel PDF exporteren in als u ook een PDF wilt ontvangen.</p></figcaption></figure>

### 2.4 Verwerkingsopties

* **Barcode Divider:** Documenten van meerdere pagina's automatisch splitsen op basis van barcodes
* **DocBits Operator:** Taken voor browserautomatisering inschakelen

---

## 3. Servicestatus op het tabblad Algemeen <a href="#id-3.-tabblad-status" id="id-3.-tabblad-status"></a>

Open **Algemeen** en kijk onder **WatchDog-servicestatus**. Controleer bij **Laatst gezien** wanneer de service voor het laatst contact had met DocBits.

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-nl.png" alt="WatchDog-servicestatus op Algemeen met de laatste activiteit, de huidige versie en de vrije capaciteit"><figcaption><p>Online geeft aan dat WatchDog verbinding heeft met DocBits. Controleer in Logboeken of een specifiek document is geëxporteerd.</p></figcaption></figure>

### Statusinformatie

| Veld | Beschrijving |
| :--- | :--- |
| **Online/Offline** | Actuele verbindingsstatus (drempel van 30 s voor de heartbeat) |
| **Huidige versie** | Geïnstalleerde WatchDog-versie |
| **Versie voor het eerst gezien** | Wanneer deze versie voor het eerst werd gemeld |
| **Laatste herstart** | Tijdstip van de laatste herstart van de service |
| **Automatische updates ingeschakeld** | Of automatische updates actief zijn |
| **Nieuwste versie** | Nieuwste beschikbare versie |
| **Laatste versiecontrole** | Wanneer voor het laatst is gecontroleerd op de nieuwste versie |
| **Systeembronnen** | Installatiepad, vrij RAM-geheugen, vrije schijfruimte |

### Statusindicator

| Status | Betekenis |
| :--- | :--- |
| ✅ **Online** | WatchDog is verbonden en actief |
| ⚠️ **Offline** | Al 30+ seconden geen heartbeat ontvangen |
| ❌ **Niet geïnstalleerd** | WatchDog heeft nog nooit verbinding gemaakt met deze organisatie |

---

## 4. Tabblad Logboeken <a href="#id-4.-tabblad-logs" id="id-4.-tabblad-logs"></a>

Gebruik **Logboeken** om te controleren wat er met een document is gebeurd. WatchDog haalt deze gebeurtenissen uit OpenSearch.

<figure><img src="../../../.gitbook/assets/watchdog-logs-1164-nl.png" alt="Logboeken met zoekveld, logniveau en tijdsbereik"><figcaption><p>Zoek op export en vergelijk de documentcodes. Een geslaagde export kan bij een ander document horen.</p></figcaption></figure>

* Kies het juiste **Tijdsbereik** en **Logniveau**. Zoek vervolgens op een trefwoord.
* Gebeurtenistypen: `FILE_IMPORT_STARTED`, `FILE_IMPORT_COMPLETED`, `FILE_IMPORT_FAILED`, `EXPORT_STARTED`, `EXPORT_COMPLETED`, `EXPORT_FAILED`, `FOLDER_VALIDATION_FAILED`, `CONFIG_LOADED`, `SERVICE_RESTART_INITIATED`, `SERVICE_RESTART_COMPLETED`

---

## 5. Tabblad XSLT-sjablonen <a href="#id-5.-tabblad-xslt-templates" id="id-5.-tabblad-xslt-templates"></a>

Open **XSLT-sjablonen** en kies **Nieuw sjabloon**. Kies vervolgens **Een nieuw sjabloon maken** om de editor te openen.

<figure><img src="../../../.gitbook/assets/watchdog-xslt-1164-nl.png" alt="XSLT-sjablonen met de knop Nieuw sjabloon en de kolom Exportconfiguratie"><figcaption><p>Controleer welk sjabloon aan de exportconfiguratie is gekoppeld.</p></figcaption></figure>

* XSLT-sjablonen uploaden en bewerken
* **Live validatie**: test sjablonen met voorbeeld-XML inclusief veldanalyse
* Sjablonen koppelen aan exportconfiguraties
* Gebruiksaantal bekijken (welke configuraties elk sjabloon gebruiken)

<figure><img src="../../../.gitbook/assets/watchdog-editor-1164-nl.png" alt="XSLT-editor met de velden Sjabloonnaam, Valideren tegen en XSLT-inhoud"><figcaption><p>Vul de sjabloonnaam en de XSLT-inhoud in. Kies bij Valideren tegen het documenttype en klik op Valideer XSLT.</p></figcaption></figure>

---

## 6. Exportconfiguraties beheren <a href="#id-6.-tabblad-exportconfiguraties" id="id-6.-tabblad-exportconfiguraties"></a>

Open **Configuraties** en zoek de exportconfiguratie in de lijst. Controleer het documenttype en de suborganisatie voordat u de instellingen wijzigt.

* Bewaak het tijdstip van de laatste geslaagde verbinding
* Beheer configuraties direct in de lijst (bewerken, kopiëren, verwijderen)
* Kopieer configuraties in bulk naar andere suborganisaties

**Gerelateerde handleidingen** · [WatchDog](README.md)
