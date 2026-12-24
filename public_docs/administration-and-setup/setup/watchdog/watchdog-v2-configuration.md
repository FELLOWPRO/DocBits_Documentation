# WatchDog Konfiguration

**Alte V2- und aktuelle V3-Konfiguration**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part1/v1/de.mp4" %}

**Eine V2-Datei importieren und eine Importkonfiguration erstellen**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part2/v1/de.mp4" %}

**BOD-Mapping, Überschneidungen und Exporteinstellungen**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part3/v1/de.mp4" %}

**Wie WatchDog die Konfiguration abruft und neu lädt**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part4/v1/de.mp4" %}

Diese Anleitung erklärt, wie Sie den WatchDog-Dienst innerhalb der DocBits-Anwendung konfigurieren. Alle Konfigurationen werden direkt unter **Settings → System & Administration → Watchdog** verwaltet.

<figure><img src="../../../.gitbook/assets/watchdog-v2-config-infographic.svg" alt="WatchDog Konfiguration Übersicht"><figcaption></figcaption></figure>

---

## 1. Registerkarte General

**Die Idee, die Registerkarte General und die Befehle**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part1/v1/de.mp4" %}

**Neustart, Update und wie Befehle übertragen werden**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part2/v1/de.mp4" %}

**Sicherheitsregeln, Neustart-Dateien und Prüfspur**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part3/v1/de.mp4" %}

Die Registerkarte General enthält Einrichtungsanweisungen, Download-Links und Update-Einstellungen.

<figure><img src="../../../.gitbook/assets/watchdog_v2_01-20261207.png" alt="WatchDog Registerkarte General"><figcaption></figcaption></figure>

### 1.1 Download & Einrichtung

* Laden Sie die aktuelle `WatchDog.exe` direkt von der Registerkarte General herunter
* Kopieren Sie den angezeigten API Key
* Führen Sie den Konfigurationsbefehl in einer Eingabeaufforderung mit Administratorrechten aus:

```powershell
WatchDog.exe -api YOUR_API_KEY
```

### 1.2 Zeitplan für automatische Updates

**Woher Updates kommen und der Release-Kanal**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part1/v1/de.mp4" %}

**Automatische und manuelle Updates, Schritt für Schritt**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part2/v1/de.mp4" %}

**Health-Check, Rollback und nach dem Update**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part3/v1/de.mp4" %}

| Option | Intervall |
| :--- | :--- |
| On Startup Only | Einmalige Prüfung beim Start |
| Hourly | Alle 3600 Sekunden |
| Daily | Alle 86400 Sekunden |
| Weekly | Alle 604800 Sekunden |

---

## 2. Registerkarte Configurations

Erstellen und verwalten Sie Import- und Exportkonfigurationen. Alle Konfigurationen werden direkt in DocBits angelegt – lokale Konfigurationsdateien sind nicht erforderlich.

<figure><img src="../../../.gitbook/assets/watchdog_v2_03.png" alt="WatchDog Konfigurationen Übersicht"><figcaption></figcaption></figure>

### 2.1 Importkonfigurationen

**Einen Import einrichten und wie WatchDog Dateien bemerkt**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part1/v1/de.mp4" %}

**Vollständige Dateien, Wiederholungen und Dateitypen**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part2/v1/de.mp4" %}

**Infor-BOD-Dateien und wohin die Dateien danach kommen**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part3/v1/de.mp4" %}

**Ordnerprüfungen und Zusammenfassung**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part4/v1/de.mp4" %}

Legen Sie fest, wo WatchDog nach neuen Dokumenten sucht.

<figure><img src="../../../.gitbook/assets/watchdog_v2_02.png" alt="WatchDog Importkonfiguration"><figcaption></figcaption></figure>

| Feld | Beschreibung |
| :--- | :--- |
| **Name** | Anzeigename dieser Konfiguration |
| **Watch Folder** | Verzeichnis, das auf neue Dokumente überwacht wird (erforderlich) |
| **Success Folder** | Ordner, in den Dateien nach erfolgreichem Import verschoben werden |
| **Document Type** | INVOICE, CREDIT\_NOTE, PURCHASE\_ORDER usw. |
| **Sub-Organisation** | Optional – Dokumente an eine bestimmte Unterorganisation weiterleiten |

### 2.2 Exportkonfigurationen

**Export-Grundlagen: Arbeit finden und Konfigurationen zuordnen**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part1/v1/de.mp4" %}

**Ordner- und Infor-Exporte**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part2/v1/de.mp4" %}

**GLS840MI- und REST-API-Exporte**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part3/v1/de.mp4" %}

**Exportstatus und Zusammenfassung**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part4/v1/de.mp4" %}

Legen Sie fest, wie und wohin verarbeitete Dokumente exportiert werden.

> **Wichtig:** Exportkonfigurationen **erfordern jetzt einen Dokumenttyp** (`doc_type`). Konfigurationen ohne Dokumenttyp werden vom System abgelehnt.

| Feld | Beschreibung |
| :--- | :--- |
| **Name** | Anzeigename dieser Konfiguration |
| **Document Type** | Erforderlich – INVOICE, CREDIT\_NOTE usw. |
| **Export Method** | Wie Dokumente exportiert werden (siehe unten) |
| **Export Folder** | Zielverzeichnis für Ordner-Exporte |
| **Execution Order** | Priorität, wenn mehrere Konfigurationen zutreffen (Standard: 1) |
| **XSLT Template** | Optional – XML-Transformationsvorlage |

### 2.3 Exportmethoden

| Methode | Beschreibung |
| :--- | :--- |
| **Folder (watcher)** | PDF + XML in einen lokalen Ordner exportieren |
| **Infor IDM** | Upload in Infor Document Management |
| **Infor BOD** | BOD-XML an Infor ERP / SAP senden |
| **ION API** | Infor-ION-API-Endpunkte aufrufen |
| **GLS840MI** | M3-Stapelverarbeitung (über REST API) |
| **REST API** | Senden an eine externe API mit ION-OAuth-Authentifizierung |

<figure><img src="../../../.gitbook/assets/watchdog_v2_04.png" alt="WatchDog Exportkonfiguration"><figcaption></figcaption></figure>

### 2.4 Verarbeitungsoptionen

* **Barcode Divider:** Mehrseitige Dokumente automatisch anhand von Barcodes aufteilen
* **DocBits Operator:** Browser-Automatisierungsaufgaben aktivieren

---

## 3. Registerkarte Status

**Heartbeat und die Statuskarte**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part1/v1/de.mp4" %}

**Lokale Logs und was an DocBits gesendet wird**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part2/v1/de.mp4" %}

**Absturzerkennung, Warnungen und die Registerkarte Logs**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part3/v1/de.mp4" %}

Überwachen Sie den Zustand und die Aktivität des WatchDog-Dienstes.

<figure><img src="../../../.gitbook/assets/watchdog_v2_status.png" alt="WatchDog Dienststatus"><figcaption></figcaption></figure>

### Statusinformationen

| Feld | Beschreibung |
| :--- | :--- |
| **Online/Offline** | Aktueller Verbindungsstatus (Heartbeat-Schwelle: 30 s) |
| **Version** | Installierte WatchDog-Version |
| **Version First Seen** | Zeitpunkt, an dem diese Version erstmals gemeldet wurde |
| **Last Restart** | Zeitstempel des letzten Neustarts des Dienstes |
| **Auto-Update Enabled** | Ob automatische Updates aktiv sind |
| **Latest Version** | Neueste verfügbare Version |
| **Latest Version Checked At** | Zeitpunkt der letzten Prüfung auf die neueste Version |
| **System Info** | Installationspfad, freier Arbeitsspeicher, freier Speicherplatz |

### Statusanzeige

| Status | Bedeutung |
| :--- | :--- |
| ✅ **Online** | WatchDog ist verbunden und aktiv |
| ⚠️ **Offline** | Seit mehr als 30 Sekunden kein Heartbeat empfangen |
| ❌ **Not Installed** | WatchDog hat sich noch nie mit dieser Organisation verbunden |

---

## 4. Registerkarte Logs

Zeigen Sie alle in OpenSearch gespeicherten WatchDog-Ereignisse an.

<figure><img src="../../../.gitbook/assets/watchdog_v2_05-20261207.png" alt="WatchDog Logs"><figcaption></figcaption></figure>

* Filtern Sie nach Datum, Ereignistyp oder Stichwörtern
* Ereignistypen: `FILE_IMPORT_STARTED`, `FILE_IMPORT_COMPLETED`, `FILE_IMPORT_FAILED`, `EXPORT_STARTED`, `EXPORT_COMPLETED`, `EXPORT_FAILED`, `FOLDER_VALIDATION_FAILED`, `CONFIG_LOADED`, `SERVICE_RESTART_INITIATED`, `SERVICE_RESTART_COMPLETED`

---

## 5. Registerkarte XSLT Templates

**Was eine Vorlage ist, erstellen und prüfen**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part1/v1/de.mp4" %}

**Feldanalyse, Sicherheit und die Vorlageneingabe**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part2/v1/de.mp4" %}

**Vorlagen zuordnen, Ablauf beim Export und API**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part3/v1/de.mp4" %}

Verwalten Sie XSLT-Transformationsvorlagen, die für XML-Exporte verwendet werden.

<figure><img src="../../../.gitbook/assets/watchdog_v2_06-20261207.png" alt="XSLT-Vorlagen Liste"><figcaption></figcaption></figure>

* XSLT-Vorlagen hochladen und bearbeiten
* **Live-Validierung** – Vorlagen anhand von Beispiel-XML mit Feldanalyse testen
* Vorlagen mit Exportkonfigurationen verknüpfen
* Nutzungsanzahl anzeigen (welche Konfigurationen welche Vorlage verwenden)

<figure><img src="../../../.gitbook/assets/watchdog_v2_07.png" alt="XSLT-Vorlageneditor"><figcaption></figcaption></figure>

---

## 6. Registerkarte Export Configurations

Übersicht aller aktiven Exportkonfigurationen mit Verbindungsstatus.

* Überwachen Sie den Zeitstempel der letzten erfolgreichen Verbindung
* Verwalten Sie Konfigurationen direkt in der Liste (bearbeiten, kopieren, löschen)
* Konfigurationen gesammelt über Unterorganisationen hinweg kopieren

**Passende Anleitungen** · [WatchDog](README.md)
