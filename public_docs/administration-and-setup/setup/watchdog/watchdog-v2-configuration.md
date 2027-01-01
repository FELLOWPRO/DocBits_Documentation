# WatchDog Konfiguration

Diese Anleitung erklärt, wie Sie den WatchDog-Dienst innerhalb der DocBits-Anwendung konfigurieren. Öffnen Sie **Einstellungen** und suchen Sie nach **WatchDog**. Unter **Konfigurationen** richten Sie den Import und den Export ein.

<figure><img src="../../../.gitbook/assets/watchdog-tabs-1164-de.svg" alt="Wo finde ich welche Einstellung?"><figcaption><p>Die vier Registerkarten von WatchDog in DocBits.</p></figcaption></figure>

---

## 1. Registerkarte Allgemein <a href="#id-1.-registerkarte-general" id="id-1.-registerkarte-general"></a>

Die Registerkarte **Allgemein** enthält Einrichtungsanweisungen, Download-Links und Update-Einstellungen.

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-de.png" alt="WatchDog herunterladen mit der Schaltfläche „Jetzt herunterladen“"><figcaption><p>Die Abbildung zeigt eine Testumgebung. Laden Sie WatchDog in Ihrer eigenen DocBits-Umgebung herunter.</p></figcaption></figure>

### 1.1 Download & Einrichtung

* Laden Sie die aktuelle `WatchDog.exe` direkt von der Registerkarte **Allgemein** herunter
* Kopieren Sie den angezeigten API-Schlüssel
* Führen Sie den Konfigurationsbefehl in einer Eingabeaufforderung mit Administratorrechten aus:

```powershell
WatchDog.exe -api YOUR_API_KEY
```

### 1.2 Zeitplan für automatische Updates

| Option | Intervall |
| :--- | :--- |
| Nur beim Start | Einmalige Prüfung beim Start |
| Stündlich | Alle 3600 Sekunden |
| Täglich | Alle 86400 Sekunden |
| Wöchentlich | Alle 604800 Sekunden |

---

## 2. Registerkarte Konfigurationen <a href="#id-2.-registerkarte-configurations" id="id-2.-registerkarte-configurations"></a>

Erstellen und verwalten Sie Import- und Exportkonfigurationen. Alle Konfigurationen werden direkt in DocBits angelegt – lokale Konfigurationsdateien sind nicht erforderlich.

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-de.png" alt="Konfigurationen mit den Schaltflächen für neue Import- und Exportkonfigurationen"><figcaption><p>Prüfen Sie in der Liste, ob Unterorganisation und Dokumenttyp zur gewünschten Konfiguration passen.</p></figcaption></figure>

### 2.1 Importkonfigurationen

Öffnen Sie **Konfigurationen**. Wählen Sie **Neue Importkonfiguration** und im Menü erneut **Neue Importkonfiguration**. Legen Sie fest, wo WatchDog nach neuen Dokumenten sucht.

<figure><img src="../../../.gitbook/assets/watchdog-import-1164-de.png" alt="Importkonfiguration mit Feldern für den Überwachungsordner und den Erfolgsordner" width="600"><figcaption><p>WatchDog liest Dateien aus dem Überwachungsordner und verschiebt sie nach erfolgreichem Import in den Erfolgsordner.</p></figcaption></figure>

| Feld | Beschreibung |
| :--- | :--- |
| **Konfigurationsname** | Anzeigename dieser Konfiguration |
| **Überwachungsordner-Pfad** | Verzeichnis, das auf neue Dokumente überwacht wird (erforderlich) |
| **Erfolgsordner-Pfad** | Ordner, in den Dateien nach erfolgreichem Import verschoben werden |
| **Dokumenttyp** | INVOICE, CREDIT\_NOTE, PURCHASE\_ORDER usw. |
| **Unterorganisation** | Optional – Dokumente an eine bestimmte Unterorganisation weiterleiten |

### 2.2 Exportkonfigurationen

Öffnen Sie **Konfigurationen** und klicken Sie auf **Neue Exportkonfiguration**. Geben Sie einen Titel ein und wählen Sie den Dokumenttyp sowie das Exportziel.

> **Wichtig:** Exportkonfigurationen **erfordern jetzt einen Dokumenttyp** (`doc_type`). Konfigurationen ohne Dokumenttyp werden vom System abgelehnt.

| Feld | Beschreibung |
| :--- | :--- |
| **Konfigurationstitel** | Anzeigename dieser Konfiguration |
| **Dokumenttyp** | Erforderlich – INVOICE, CREDIT\_NOTE usw. |
| **Export** | Wie Dokumente exportiert werden (siehe unten) |
| **XML-Export** | Zielverzeichnis für Ordner-Exporte |
| **Ausführungsreihenfolge** | Priorität, wenn mehrere Konfigurationen zutreffen (Standard: 1) |
| **XSLT-Vorlage** | Optional – XML-Transformationsvorlage |

### 2.3 Exportmethoden

| Methode | Beschreibung |
| :--- | :--- |
| **Watchdog** | XML in einen lokalen Ordner oder eine Netzwerkfreigabe exportieren. Für eine zusätzliche PDF-Datei **PDF exportieren** einschalten. |
| **Infor IDM** | Upload in Infor Document Management |
| **Infor BOD** | BOD-XML an Infor ERP / SAP senden |
| **ION API** | Infor-ION-API-Endpunkte aufrufen |
| **GLS840MI** | M3-Stapelverarbeitung (über REST API) |
| **REST API** | Anfragen an eine externe API senden und sich über OAuth oder Basisauthentifizierung anmelden |

<figure><img src="../../../.gitbook/assets/watchdog-export-1164-de.png" alt="Exportkonfiguration mit XML-Zielpfad und optionalem PDF-Export"><figcaption><p>Wählen Sie unter Export die Option Watchdog. Für eine zusätzliche PDF-Datei schalten Sie PDF exportieren ein.</p></figcaption></figure>

### 2.4 Verarbeitungsoptionen

* **Barcode-Trenner:** Mehrseitige Dokumente automatisch anhand von Barcodes aufteilen
* **DocBits Operator:** Browser-Automatisierungsaufgaben aktivieren

---

## 3. Dienststatus unter Allgemein <a href="#id-3.-registerkarte-status" id="id-3.-registerkarte-status"></a>

Öffnen Sie **Allgemein**. Unter **WatchDog Service Status** sehen Sie, wann der Dienst zuletzt Kontakt mit DocBits hatte.

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-de.png" alt="Dienststatus unter Allgemein mit letztem Kontakt, Version und freiem Speicher"><figcaption><p>„WatchDog Service Status“ zeigt die Verbindung zum Dienst. Ob ein bestimmtes Dokument angekommen ist, prüfen Sie unter Logs.</p></figcaption></figure>

### Statusinformationen

| Feld | Beschreibung |
| :--- | :--- |
| **Online/Offline** | Aktueller Verbindungsstatus (Heartbeat-Schwelle: 30 s) |
| **Version** | Installierte WatchDog-Version |
| **Version erstmals erkannt** | Zeitpunkt, an dem diese Version erstmals gemeldet wurde |
| **Letzter Neustart** | Zeitstempel des letzten Neustarts des Dienstes |
| **Automatische Updates aktiviert** | Ob automatische Updates aktiv sind |
| **Neueste Version** | Neueste verfügbare Version |
| **Letzte Versionsprüfung** | Zeitpunkt der letzten Prüfung auf die neueste Version |
| **Systemressourcen** | Installationspfad, freier Arbeitsspeicher, freier Speicherplatz |

### Statusanzeige

| Status | Bedeutung |
| :--- | :--- |
| ✅ **Online** | WatchDog ist verbunden und aktiv |
| ⚠️ **Offline** | Seit mehr als 30 Sekunden kein Heartbeat empfangen |
| ❌ **Nicht installiert** | WatchDog hat sich noch nie mit dieser Organisation verbunden |

---

## 4. Registerkarte Logs <a href="#id-4.-registerkarte-logs" id="id-4.-registerkarte-logs"></a>

Zeigen Sie alle in OpenSearch gespeicherten WatchDog-Ereignisse an.

<figure><img src="../../../.gitbook/assets/watchdog-logs-1164-de.png" alt="Protokollsuche mit Filtern für Protokollebene und Zeitbereich"><figcaption><p>Grenzen Sie den Zeitbereich ein und suchen Sie nach der Dokument-ID. Prüfen Sie, ob der Export abgeschlossen wurde oder fehlgeschlagen ist.</p></figcaption></figure>

* Wählen Sie **Zeitbereich** und **Protokollebene** aus. Geben Sie die Dokument-ID in **Protokolle durchsuchen** ein.
* Ereignistypen: `FILE_IMPORT_STARTED`, `FILE_IMPORT_COMPLETED`, `FILE_IMPORT_FAILED`, `EXPORT_STARTED`, `EXPORT_COMPLETED`, `EXPORT_FAILED`, `FOLDER_VALIDATION_FAILED`, `CONFIG_LOADED`, `SERVICE_RESTART_INITIATED`, `SERVICE_RESTART_COMPLETED`

---

## 5. Registerkarte XSLT-Vorlagen <a href="#id-5.-registerkarte-xslt-templates" id="id-5.-registerkarte-xslt-templates"></a>

Öffnen Sie **XSLT-Vorlagen** und klicken Sie auf **Neue Vorlage**, um eine Transformation für den XML-Export anzulegen.

<figure><img src="../../../.gitbook/assets/watchdog-xslt-1164-de.png" alt="XSLT-Vorlagen mit der Schaltfläche Neue Vorlage"><figcaption><p>„Total Templates“ zeigt die Gesamtzahl der Vorlagen. „Im Einsatz“ zählt die verwendeten Vorlagen.</p></figcaption></figure>

* XSLT-Vorlagen hochladen und bearbeiten
* **Live-Validierung** – Vorlagen anhand von Beispiel-XML mit Feldanalyse testen
* Vorlagen mit Exportkonfigurationen verknüpfen
* Nutzungsanzahl anzeigen (welche Konfigurationen welche Vorlage verwenden)

<figure><img src="../../../.gitbook/assets/watchdog-editor-1164-de.png" alt="Vorlageneditor mit Vorlagenname, Dokumenttyp und XSLT-Inhalt"><figcaption><p>Wählen Sie unter Validieren gegen den Dokumenttyp aus und klicken Sie auf XSLT validieren.</p></figcaption></figure>

---

## 6. Exportkonfigurationen verwalten <a href="#id-6.-registerkarte-export-configurations" id="id-6.-registerkarte-export-configurations"></a>

Öffnen Sie **Konfigurationen**. Die Spalte **Typ** unterscheidet Importe von Exporten. Prüfen Sie **Status**, **Unterorganisation** und **Dokumenttyp**.

* Überwachen Sie den Zeitstempel der letzten erfolgreichen Verbindung
* Verwalten Sie Konfigurationen direkt in der Liste (bearbeiten, kopieren, löschen)
* Konfigurationen gesammelt über Unterorganisationen hinweg kopieren

**Passende Anleitungen** · [WatchDog](README.md)
