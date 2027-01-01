# WatchDog-Installation

<figure><img src="../../../.gitbook/assets/watchdog-setup-1164-de.svg" alt="WatchDog unter Windows einrichten"><figcaption><p>Für die aktuelle Einrichtung hinterlegen Sie den API-Schlüssel und verwalten die Konfigurationen in DocBits.</p></figcaption></figure>

> **Empfohlen:** Verwenden Sie die unten beschriebene moderne Einrichtung. WatchDog-Konfigurationen werden jetzt direkt in der DocBits-Anwendung erstellt — lokale Konfigurationsdateien sind nicht mehr nötig.

## Voraussetzungen

* Windows Server oder Windows 10/11
* Administratorzugriff
* Netzwerkverbindung zur DocBits-API
* DocBits-API-Schlüssel (verfügbar unter Einstellungen → WatchDog → Allgemein)

## Installationsschritte

### 1. Erforderliche Ordner anlegen

Legen Sie ein Hauptverzeichnis und Unterordner für WatchDog an:

```
C:\WatchDog\              ← WatchDog executable
C:\WatchDog\Import\       ← Watch folder for incoming documents
C:\WatchDog\Processed\    ← Success folder for processed documents
C:\WatchDog\Export\        ← Export folder for exported files
```

> **Hinweis:** Es wird empfohlen, lokale Pfade zu verwenden. UNC-Netzwerkpfade (z. B. `\\server\share`) werden unterstützt, erfordern für eine zuverlässige Dateierkennung aber unter Umständen einen Polling Observer.

### 2. WatchDog herunterladen

Öffnen Sie **Einstellungen** und suchen Sie nach **WatchDog**. Klicken Sie unter **Allgemein** auf **Jetzt herunterladen**.

<figure><img src="../../../.gitbook/assets/watchdog-download-1164-de.png" alt="WatchDog herunterladen mit der Schaltfläche „Jetzt herunterladen“"><figcaption><p>Die Abbildung zeigt eine Testumgebung. Laden Sie WatchDog in Ihrer eigenen DocBits-Umgebung herunter.</p></figcaption></figure>

Legen Sie die heruntergeladene Datei `WatchDog.exe` in `C:\WatchDog\` ab.

### 3. API-Verbindung konfigurieren

Öffnen Sie die **Command Prompt (CMD)** als **Administrator** und führen Sie Folgendes aus:

```powershell
cd C:\WatchDog
WatchDog.exe -api YOUR_API_KEY
```

Dadurch wird WatchDog mit Ihrer DocBits-Organisation verbunden und ruft die Konfigurationen automatisch ab.

### 4. Als Windows-Dienst installieren

```powershell
WatchDog.exe install
```

### 5. Dienst starten

```powershell
WatchDog.exe start
```

### 6. Konfigurationen in DocBits erstellen

Öffnen Sie **Einstellungen → WatchDog → Konfigurationen**.

* Mit **Neue Importkonfiguration** richten Sie einen Überwachungsordner ein.
* Mit **Neue Exportkonfiguration** legen Sie das Exportziel fest. Wählen Sie **Watchdog** für eine XML-Datei im angegebenen Verzeichnis. Aktivieren Sie **PDF exportieren**, wenn Sie zusätzlich eine PDF-Datei benötigen.

<figure><img src="../../../.gitbook/assets/watchdog-config-1164-de.png" alt="Konfigurationen mit den Schaltflächen für neue Import- und Exportkonfigurationen"><figcaption><p>Prüfen Sie in der Liste, ob Unterorganisation und Dokumenttyp zur gewünschten Konfiguration passen.</p></figcaption></figure>

Weitere Einzelheiten finden Sie in der [Konfigurationsanleitung](watchdog-v2-configuration.md).

> **Wichtig:** Export-Konfigurationen erfordern einen **Dokumenttyp**. Alle Konfigurationen werden zentral in DocBits verwaltet, nicht in lokalen Konfigurationsdateien.

### 7. Automatischen Start einrichten

1. Öffnen Sie die **Services** (`Win + R` → `services.msc`)
2. Suchen Sie **WatchDog** in der Dienstliste
3. Doppelklicken Sie, um die Eigenschaften zu öffnen
4. Wählen Sie als **Starttyp** die Option **Automatisch (Verzögerter Start)**
5. Klicken Sie auf **OK**

## Installation überprüfen

Prüfen Sie nach der Installation den WatchDog-Status in DocBits:

**Einstellungen → WatchDog → Allgemein**

<figure><img src="../../../.gitbook/assets/watchdog-online-1164-de.png" alt="Dienststatus unter Allgemein mit letztem Kontakt, Version und freiem Speicher"><figcaption><p>„WatchDog Service Status“ zeigt die Verbindung zum Dienst. Ob ein bestimmtes Dokument angekommen ist, prüfen Sie unter Logs.</p></figcaption></figure>

* ✅ **Online** — WatchDog ist verbunden und sendet Heartbeats
* Kontrollieren Sie die aktuelle Version und den letzten Kontakt. Bei Problemen hilft die [WatchDog-Fehlerbehebung](watchdog-admin-faq.md).

## Befehlsreferenz

| Befehl | Beschreibung |
| :--- | :--- |
| `WatchDog.exe -api KEY` | API-Schlüssel konfigurieren |
| `WatchDog.exe install` | Als Windows-Dienst installieren |
| `WatchDog.exe start` | Dienst starten |
| `WatchDog.exe stop` | Dienst beenden |
| `WatchDog.exe debug` | Im Konsolenmodus ausführen (zur Fehlersuche) |
| `WatchDog.exe remove` | Dienst deinstallieren |
| `WatchDog.exe --version` | Aktuelle Version anzeigen |
| `WatchDog.exe --list-folders` | Konfigurierte Überwachungsordner auflisten |
| `WatchDog.exe --add-folder PATH` | Überwachungsordner hinzufügen |
| `WatchDog.exe --remove-folder PATH` | Überwachungsordner entfernen |

---

## Legacy: V1-Konfiguration (veraltet)

Die folgende V1-Einrichtungsmethode mit lokalen Konfigurationsdateien ist **veraltet**. Verwenden Sie stattdessen die oben beschriebene moderne, API-basierte Einrichtung.

<details>
<summary>V1-Einrichtung (zum Aufklappen klicken)</summary>

Die vier Archivbilder zeigen die englische Oberfläche von Version 1. Für Version 2 gelten die oben beschriebenen Schritte.

### WatchDog in DocBits konfigurieren (V1)

1. **WatchDog-Einstellungen öffnen**
   * Navigieren Sie zu **Settings → System & Administration → Watchdog**
2. **Ordnereinstellungen**
   * Definieren Sie die Pfade: `C:/WatchDog/Read` und `C:/WatchDog/Processed`

   <figure><img src="../../../.gitbook/assets/watchdog_folder_settings.png" alt="Ordner zum Einlesen und Ablegen der Dateien (Version 1)"><figcaption><p>Ordner zum Einlesen und Ablegen der Dateien (englisches Archivbild aus Version 1).</p></figcaption></figure>

3. **Allgemeine Einstellungen**
   * Wählen Sie Dokumenttypen aus und konfigurieren Sie das Exportziel

   <figure><img src="../../../.gitbook/assets/watchdog_general_settings_doctypes.png" alt="Dokumenttypen und Exportziel (Version 1)"><figcaption><p>Dokumenttypen und Exportziel (englisches Archivbild aus Version 1).</p></figcaption></figure>

4. **Exportkonfigurationen**
   * Zeigt die konfigurierten Exporte für die On-Premise-Verarbeitung an

   <figure><img src="../../../.gitbook/assets/watchdog_export_configurations_list.png" alt="Exportkonfigurationen für die lokale Verarbeitung (Version 1)"><figcaption><p>Exportkonfigurationen für die lokale Verarbeitung (englisches Archivbild aus Version 1).</p></figcaption></figure>

5. **Konfiguration herunterladen**
   * Laden Sie `watchdog-config.json` herunter und legen Sie die Datei in `C:\WatchDog\` ab

   <figure><img src="../../../.gitbook/assets/watchdog_download_configuration.png" alt="Konfigurationsdatei herunterladen (Version 1)"><figcaption><p>Konfigurationsdatei herunterladen (englisches Archivbild aus Version 1).</p></figcaption></figure>

</details>

**Passende Anleitungen** · [WatchDog](README.md)
