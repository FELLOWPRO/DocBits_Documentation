# Volltextsuche-Einstellungen

<figure><img src="../../../.gitbook/assets/settings-fulltext-20261208-de.png" alt="Dialog Volltext-Modul erforderlich mit Hilfesymbol und den Schaltflächen Zu Modulen und Jetzt aktivieren"><figcaption><p>Wenn die Volltextsuche ausgeschaltet ist, zeigt DocBits diesen Dialog.</p></figcaption></figure>

In den Volltextsuche-Einstellungen legen Sie fest, welche Dokumente, ERP-Stammdaten und Vorlagen DocBits indexiert. Beispiele für Suchabfragen finden Sie unter [Volltextsuche](../document-processing/module/fulltext-search.md).

## Voraussetzungen

Öffnen Sie **Einstellungen → System & Administration → Volltextsuche-Einstellungen**. Wenn das Modul ausgeschaltet ist, zeigt DocBits den Dialog **Volltext-Modul erforderlich**. Dort haben Sie drei Möglichkeiten:

* Das **Hilfesymbol** öffnet die Dokumentation zur Volltextsuche in einem neuen Tab.
* **Zu Modulen** führt zu **Module → Dashboards & Analytik**, wo Sie die Einstellung für die Volltextsuche finden.
* **Jetzt aktivieren** öffnet den Abonnementdialog. Dort können Sie die Aktivierung prüfen und bestätigen.

Nach der Aktivierung gelangen Sie über denselben Eintrag zu den Indexierungseinstellungen.

## Aufbau der Seite

Die Einstellungsseite ist in drei Reiter gegliedert: **Documents**, **ERP** und **Templates**. Jeder Reiter umfasst einen anderen Inhaltstyp, den die Volltextsuche indexieren kann.

### Reiter Documents

Der Reiter Documents umfasst alles rund um die Indexierung verarbeiteter Dokumente:

* **Indexing statistics** — Summen für indexierte und ausstehende Dokumente, bei Bedarf aktualisiert.
* **Vector preferences** — drei organisationsweite Schalter, die steuern, ob die Vektorindexierung parallel zum Textindex für Dokumente läuft. Die Vektorindexierung ermöglicht den Abfragemodus `vector:` und die Funktion „Find Similar“.
* **Reindex actions** — startet eine vollständige oder inkrementelle Neuindexierung. Während eine Neuindexierung läuft, sehen Sie den Live-Fortschritt (Dokumente pro Minute, voraussichtliche Restzeit), den aktuellen Stream-Status und den letzten Fehler (falls vorhanden).
* **Sync diagnostics** — bei Bedarf abrufbare Diagnose für Fälle, in denen der Index nicht mit dem zugrunde liegenden Dokumentenspeicher übereinzustimmen scheint.

Die Neuindexierung ist nicht destruktiv: Die bestehende Suche funktioniert weiter, während der neue Index aufgebaut wird.

### Reiter ERP

Der Reiter ERP steuert die Indexierung der ERP-Stammdaten — Lieferanten, Kunden, Artikel und ähnliche Entitäten. Jede Entität hat einen eigenen Schalter:

* **Indexing** — indexiert die Entität im Textindex, sodass sie im Dashboard durchsuchbar ist.
* **Vector** — indexiert die Entität im Vektorindex, sodass sie über semantische Abfragen gefunden werden kann.

Mit der Aktion **Toggle all** am Anfang der Liste wenden Sie denselben Ein-/Aus-Zustand gleichzeitig auf alle Entitäten an. Die Indexierung startet im Hintergrund; eine Anzeige in jeder Zeile zeigt an, wenn sie läuft.

### Reiter Templates

Der Reiter Templates listet die Vorlagenversionen, die dem Volltextindex bekannt sind. Mit dieser Ansicht bestätigen Sie nach einem erneuten Deployment, dass die von Ihnen genutzten Vorlagenversionen im Index vorhanden sind.

## Was indexiert wird

Sobald aktiviert und konfiguriert, ermöglicht die Volltextsuche:

* Die Suche über den gesamten Dokumentinhalt (nicht nur über Metadatenfelder).
* Das Auffinden von Dokumenten anhand von Text in hochgeladenen Dateien.
* Erweiterte Suchoperatoren für präzise Abfragen.
* Den direkten Zugriff auf Suchergebnisse aus dem Dashboard.
* Die semantische Suche (`vector:`-Präfix), wenn die Vektorindexierung für den jeweiligen Inhaltstyp aktiv ist.

Die vollständige Referenz der Abfragesprache — einschließlich Bereichsabfragen, intelligenter Filter und des KI-Suchmodus — finden Sie auf der Modulseite [Fulltext Search](../document-processing/module/fulltext-search.md).
