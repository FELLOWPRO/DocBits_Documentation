# WatchDog

**Wie kommt ein Scan aus dem Büro ins ERP-System?**

WatchDog läuft als Windows-Dienst in Ihrem Netzwerk. Er liest neue Dateien aus den überwachten Ordnern und überträgt sie an DocBits. Nach der Verarbeitung holt er lokale Exportaufträge ab und übergibt das Ergebnis an den Zielordner oder das ERP-System.

**1. Was überwacht WatchDog?**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part1/83cdf4a0f32a/de.mp4" %}

[Mit deutschen Untertiteln ansehen · 2:22](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/de/759f88586592e18a/index.html?v=short-watchdog-overview-part1)

**2. Wann brauchen Sie WatchDog und wann genügt die Cloud?**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part2/04d2bd0102d2/de.mp4" %}

[Mit deutschen Untertiteln ansehen · 1:59](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/de/759f88586592e18a/index.html?v=short-watchdog-overview-part2)

**3. Vom Scannerordner über DocBits bis ins ERP-System**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/watchdog-overview-part3/6a88e6268906/de.mp4" %}

[Mit deutschen Untertiteln ansehen · 2:36](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/de/759f88586592e18a/index.html?v=short-watchdog-overview-part3)

<figure><img src="../../../.gitbook/assets/watchdog-chart-de-1b49b17edd.png" alt="WatchDog überträgt Dokumente an DocBits und holt die Ergebnisse für lokale Ziele ab."><figcaption><p>WatchDog überträgt Dokumente an DocBits und holt die Ergebnisse für lokale Ziele ab.</p></figcaption></figure>

## Hauptmerkmale

* **Automatische Ordnerüberwachung** — überwacht lokale Pfade und UNC-Netzwerkpfade auf neue PDFs
* **Unterstützung mehrerer Konfigurationen** — mehrere Import-/Export-Konfigurationen pro Instanz
* **6 Exportmethoden** — Lokaler Ordner, Infor IDM, Infor BOD, ION API, GLS840MI, REST API
* **Automatische Updates** — automatische Versionsupdates mit Rollback bei Fehlern
* **Fernverwaltung** — Neustart, Update und Konfiguration über die DocBits-Oberfläche

## Schnellstart

<figure><img src="../../../.gitbook/assets/watchdog-tabs-de-36a4c1537b.png" alt="Wählen Sie in den Einstellungen WatchDog und öffnen Sie den Reiter Allgemein."><figcaption><p>Wählen Sie in den Einstellungen WatchDog und öffnen Sie den Reiter Allgemein.</p></figcaption></figure>

### 1. WatchDog herunterladen

<figure><img src="../../../.gitbook/assets/watchdog-download-de-0e0f960045.png" alt="Klicken Sie auf Jetzt herunterladen, um das Installationsprogramm für Windows zu laden."><figcaption><p>Klicken Sie auf Jetzt herunterladen, um das Installationsprogramm für Windows zu laden.</p></figcaption></figure>

### 2. Über den API-Schlüssel konfigurieren

Öffnen Sie die **Eingabeaufforderung als Administrator**. Ersetzen Sie `YOUR_API_KEY` durch Ihren API-Schlüssel und führen Sie den Befehl aus.

```powershell
WatchDog.exe -api YOUR_API_KEY
```

> Den API-Schlüssel für Ihre Organisation finden Sie in WatchDog unter **Allgemein**. Behandeln Sie ihn vertraulich.

### 3. Als Windows-Dienst installieren

```powershell
WatchDog.exe install
WatchDog.exe start
```

### 4. Konfigurationen in DocBits erstellen

Alle Import- und Export-Konfigurationen werden direkt in der **DocBits-Anwendung** erstellt:

Öffnen Sie in den Einstellungen WatchDog und wählen Sie den Reiter Konfigurationen.

* **Importkonfigurationen** — definieren Überwachungsordner und Dokumenttypen
* **Exportkonfigurationen** — definieren Exportziele, XSLT-Vorlagen und Exportmethoden

> **Wichtig:** Export-Konfigurationen erfordern einen **Dokumenttyp** (`doc_type`). Konfigurationen ohne Dokumenttyp werden abgelehnt.

### 5. Autostart (optional)

So starten Sie WatchDog beim Systemstart automatisch:

1. Öffnen Sie die **Dienste** (`Win + R` → `services.msc`)
2. Suchen Sie **WatchDog** in der Liste
3. Setzen Sie den **Starttyp** auf **Automatisch (Verzögerter Start)**

## Befehlsreferenz

| Befehl | Beschreibung |
| :--- | :--- |
| `WatchDog.exe -api KEY` | API-Schlüssel konfigurieren und mit DocBits verbinden |
| `WatchDog.exe install` | Als Windows-Dienst installieren |
| `WatchDog.exe start` | Dienst starten |
| `WatchDog.exe stop` | Dienst beenden |
| `WatchDog.exe debug` | Zur Fehlersuche im Konsolenmodus ausführen |
| `WatchDog.exe --version` | Aktuelle Version anzeigen |
| `WatchDog.exe --list-folders` | Konfigurierte Überwachungsordner auflisten |
| `WatchDog.exe remove` | Dienst deinstallieren |

## Weitere Ressourcen

* [WatchDog-Installation](watchdog-installation.md)
* [WatchDog-Konfiguration](watchdog-v2-configuration.md)
* [WatchDog Admin-FAQ](watchdog-admin-faq.md)
