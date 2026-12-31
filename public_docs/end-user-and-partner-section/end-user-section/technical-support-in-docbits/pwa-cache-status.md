# PWA-Cache prüfen

DocBits zeigt nach einem Update eine leere Seite oder lädt weiterhin alte Dateien? Als Administrator können Sie im betroffenen Browser prüfen, welche Version die App meldet und welche Caches und Service Worker vorhanden sind. Eine einzelne Momentaufnahme reicht für eine Diagnose nicht aus.

## Diagnose öffnen

Öffnen Sie in der betroffenen Umgebung den Pfad `/debug/pwa-cache-status`, in der Produktionsumgebung beispielsweise `https://app.docbits.com/debug/pwa-cache-status`. Der Eintrag fehlt in der Seitenleiste. Alternativ öffnen Sie vom Dashboard aus mit **Strg + K** (macOS **Cmd + K**) die [globale Schnellsuche](../global-quick-search.md), suchen nach **PWA Cache Status** und bestätigen den Treffer mit **Enter**.

<figure><img src="../../../.gitbook/assets/diagnostic-pwa-de-20261231.png" alt="Diagnoseseite mit Service Worker, Versionsvergleich, Cache-Liste und vier Wartungsaktionen"><figcaption><p>Im deutschen Testprofil erscheinen die Bedienelemente auf Englisch. Die Cache-Namen sind verdeckt. Versionen und Zähler hängen von Browser und Umgebung ab.</p></figcaption></figure>

## Werte einordnen

- **Service Worker** zeigt unter **Available**, ob der Browser diese Schnittstelle unterstützt. **Registrations** zählt die Registrierungen für den aktuellen Ursprung. Auch bei **Yes** kann die Seite ohne aktiven Service Worker laufen. Die Angaben bestätigen weder Installation noch Funktion der PWA.
- **Version** vergleicht **Current** (geladene App-Version) mit **Stored** (im Browser gespeicherter Vergleichswert für dieses App-Paket). **Mismatch** zeigt nur dann **Yes**, wenn beide Werte bekannt und verschieden sind. Bei leerem **Current** oder **Stored** mit dem Wert **Not set** kann **No** erscheinen, obwohl noch alte Dateien vorliegen.
- **Cached Items** zählt die Cache-Namen im CacheStorage für diesen Ursprung. **No caches found** bezieht sich ausschließlich auf diese Liste. Sie enthält weder einzelne Dateien noch den normalen HTTP-Cache oder sonstige Browserspeicher.

Fehlende Browserfunktionen oder Lesefehler können ebenfalls zu leeren Werten oder einer Null führen.

## Welche Aktion hilft?

**Achtung** – Zum selben Ursprung gehören alle Pfade mit demselben Protokoll, Host und Port. Eine Bereinigung kann auch Offlinedaten anderer Anwendungen entfernen. Beim nächsten Laden benötigen Sie eventuell eine Netzwerkverbindung.

| Aktion | Wirkung |
| --- | --- |
| **Reload Page** | Lädt die Seite normal neu. Caches und Service Worker können weiter genutzt werden. |
| **Clear All Caches** | Versucht, alle CacheStorage-Caches dieses Ursprungs zu löschen, und liest den Status erneut ein. |
| **Unregister Service Workers** | Versucht, alle Service Worker dieses Ursprungs abzumelden, und aktualisiert die Anzeige. Prüfen Sie danach die Registrierungen. |
| **Emergency Cleanup** | Versucht beide Bereinigungen und plant ein normales Neuladen. Nur wenn beide Schritte Erfolg melden und die aktuelle Version bekannt ist, versucht DocBits, den Vergleichswert zu speichern. Auch das Speichern kann fehlschlagen. Bei einem Bereinigungsfehler bleibt der bisherige Wert erhalten. |

## Wenn der Bildschirm leer bleibt

1. Notieren Sie beide Versionen, **Mismatch**, die Registrierungen und die Cache-Namen.
2. Probieren Sie zuerst **Reload Page**.
3. Bleibt die Seite leer, prüfen Sie Ursprung und mögliche Datenverluste. Wenn die Bereinigung vertretbar ist, wählen Sie **Clear All Caches**, laden die Seite neu und vergleichen die Werte.
4. Verwenden Sie **Emergency Cleanup** ausschließlich bei anhaltend leerem Bildschirm. Kontrollieren Sie die Werte auch nach einer Erfolgsmeldung oder einem automatischen Neuladen.
5. Scheitert die Bereinigung, behalten Sie den bisherigen Vergleichswert für die Fehlersuche. Öffnen Sie mit **Strg + Umschalt + P** den [Debug Collector](../debug-collector.md) und prüfen Sie die Diagnosedaten auf vertrauliche Angaben, bevor Sie sie dem Support übermitteln.
