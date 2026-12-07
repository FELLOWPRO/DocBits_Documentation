# Alternativer Export

## Übersicht

Ein **alternativer Export** fügt dem Export-Dropdown des Bildschirms für den Bestellabgleich eine zweite Exportoption hinzu. Die Option erscheint nur, solange sich das Dokument in einem von Ihnen gewählten Status befindet, und exportiert mit einer von Ihnen gewählten Exportkonfiguration. Nutzen Sie sie, wenn Dokumente in einem bestimmten Status einen anderen Export als den Standardexport benötigen, zum Beispiel ein anderes Ziel oder eine andere Feldzuordnung für Dokumente, die genehmigt sind und auf den Export warten.

Die Einstellung liegt im Abschnitt **Einstellungen exportieren** (den Exporteinstellungen) des Dokumenttyps, nicht im Abschnitt Bestellung. Diese Seite erklärt, wie Sie sie einrichten.

## Aktivierungsschritte

1. Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Suchen Sie die Karte des Dokumenttyps und klicken Sie auf das Zahnradsymbol (**Weitere Einstellungen**).
3. Öffnen Sie den Abschnitt **Einstellungen exportieren** und schalten Sie **Alternativer Export** ein.

<figure><img src="../../../../../../.gitbook/assets/po-settings-alternate-export-20261103-de.png" alt="Bereich Einstellungen exportieren des Dokumenttyps Rechnung mit eingeschaltetem Alternativem Export, der Statusauswahl und der Auswahl der Exportkonfiguration"><figcaption><p>Der Schalter <strong>Alternativer Export</strong> im Bereich <strong>Einstellungen exportieren</strong>. Ist er eingeschaltet, erscheinen daneben <strong>Status</strong> und <strong>Exportkonfiguration</strong>.</p></figcaption></figure>

## So richten Sie es ein

Sobald die Einstellung aktiviert ist, können Sie einen Dokumentstatus auswählen und eine vordefinierte Exportkonfiguration zuweisen.

* **Status** – der Dokumentstatus, in dem die zusätzliche Exportoption angeboten wird.
* **Exportkonfiguration** – die Exportkonfiguration, die diese Option verwendet.

Informationen zum Erstellen oder Ändern von Exportkonfigurationen finden Sie unter [Export](../../../../document-processing/export/README.md).

Wählen Sie einen der folgenden Status. Status wie **Validiert, zum Export anstehend** oder **Genehmigt und zur Ausfuhr vorgesehen** sind typische Optionen, weil das Dokument in diesen Status zum Verlassen von DocBits bereit ist:

* Klassifiziert
* Bestätigung steht noch aus
* Genehmigung ausstehend
* Zweite Genehmigung ausstehend
* Validiert, zum Export anstehend
* Genehmigt und zur Ausfuhr vorgesehen
* Abgelehnt
* Abgeschlossen
* Exportiert
* In der Warteschleife
* Workflow
* Fehler
* In Überprüfung

Nach der Einrichtung erscheint die zusätzliche Exportoption im Bestellabgleich. Sie verwendet die angegebene Exportkonfiguration und wird nur angeboten, solange sich das Dokument im festgelegten Status befindet.
