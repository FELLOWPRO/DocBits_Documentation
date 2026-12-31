# Leistungskennzahlen

Wie lange warten Dokumente nach der Validierung auf eine Freigabe? Verarbeitet die Texterkennung heute mehr Dokumente als in der Vorwoche? Der Bericht **Leistungskennzahlen** zeigt die Zeit zwischen zwei Bearbeitungsschritten und die Auslastung einzelner Dienste.

<figure><img src="../.gitbook/assets/performance-metrics-business-de-20261231.png" alt="Geschäftsansicht mit der Zeiteinheit Letzte 30 Tage und den Schaltflächen Filter und Löschen"><figcaption><p>In der Geschäftsansicht wählen Sie den Zeitraum für den Vergleich der Bearbeitungsschritte.</p></figcaption></figure>

## Bericht öffnen

Sie benötigen Administratorrechte. Der Bericht hat keinen eigenen Eintrag in der Seitenleiste der Einstellungen. Sie können ihn auf drei Wegen öffnen.

1. Öffnen Sie über die Lupe unten in der linken Seitenleiste die [Sitemap](../end-user-and-partner-section/end-user-section/sitemap.md). Suchen Sie unter den erweiterten Einstellungen nach dem Bericht zu den Leistungskennzahlen.
2. Drücken Sie **Strg+K**, auf dem Mac **Cmd+K**. Suchen Sie in der [globalen Schnellsuche](../end-user-and-partner-section/end-user-section/global-quick-search.md) nach dem Bericht und öffnen Sie den Treffer mit der **Eingabetaste**.
3. Rufen Sie in Ihrer DocBits-Umgebung den Pfad `/settings/performance-metrics` auf. Auch die ältere Adresse `/performance_report` führt zum Bericht.

## Filter einstellen

| Bedienelement | Funktion |
| --- | --- |
| **Zeiteinheit** | Wählen Sie **Letzte 7 Tage**, **Letzte 30 Tage** oder **Zeitbereich wählen**. Für einen eigenen Zeitraum klicken Sie auf das Kalendersymbol, wählen Anfangs- und Enddatum und bestätigen mit **Ok**. |
| **Microservice** | Nur in der IT-Ansicht. Wählen Sie einen Dienst wie die Texterkennung (OCR) aus. Lassen Sie das Feld leer, um alle Dienste zu vergleichen. |
| **Zeitgruppen (nur für Frequenz)** | Nur in der IT-Ansicht. Wählen Sie **1 Stunde**, **1 Tag**, **1 Woche** oder **1 Monat** als Intervall für die Verarbeitungshäufigkeit. Die Gruppierung ändert die Zeitmessung pro Dienst nicht. |
| **Filter** | Wendet Ihre Auswahl auf die Diagramme an. Klicken Sie nach jeder Änderung erneut auf **Filter**. |
| **Löschen** | Setzt die Filter zurück. Ihre Dokumente bleiben erhalten. |

## Geschäftsansicht

In der **Geschäftsansicht** sehen Sie, zwischen welchen Schritten besonders viel Zeit vergeht. Die Zeitangaben erfolgen in Stunden, Minuten und Sekunden.

| Auswertung | So lesen Sie die Werte |
| --- | --- |
| Durchschnittliche Dauer | Vergleichen Sie die Zeit von der Validierung bis zur Bereitschaft, von der Bereitschaft bis zur abgeschlossenen Validierung, von der Validierung bis zur Freigabe, von der zweiten Freigabestufe bis zur Freigabe und von der Freigabe bis zum Abschluss. |
| Durchschnittliche Dauer anderer Organisationen | Vergleichen Sie dieselben Schritte mit den Durchschnittswerten anderer Organisationen. Berücksichtigen Sie dabei Unterschiede im Freigabeprozess. |
| Zusammenfassung | **Minimum** und **Maximum** zeigen die kürzeste und die längste Dauer je Schritt. Ein hohes Maximum bei niedrigem Durchschnitt kann auf einzelne lange Wartezeiten hinweisen. |

## IT-Ansicht

<figure><img src="../.gitbook/assets/performance-metrics-it-de-20261231.png" alt="Aktive IT-Ansicht mit den zusätzlichen Feldern Microservice und Zeitgruppen (nur für Frequenz)"><figcaption><p>Grenzen Sie die Auswertung auf einen Dienst ein und wählen Sie, wie die Aufrufe zeitlich gruppiert werden.</p></figcaption></figure>

In der **IT-Ansicht** vergleichen Sie die technische Verarbeitung, etwa die Texterkennung, die Datenextraktion und den Export.

| Auswertung | So lesen Sie die Werte |
| --- | --- |
| Durchschnittliche Dauer | Zeigt, wie lange ein Dienst im Mittel für die Verarbeitung benötigt. |
| Verarbeitungshäufigkeit | Zeigt, wie viele Dokumente jeder Dienst im gewählten Zeitintervall verarbeitet hat. Wählen Sie beispielsweise **1 Tag**, um die einzelnen Tage des Monats zu vergleichen. |
| Zusammenfassung | Vergleichen Sie **Minimum** und **Maximum** je Dienst, um ungewöhnlich lange Verarbeitungsvorgänge zu erkennen. |

Über das Menü oben rechts am jeweiligen Diagramm können Sie die Grafik als SVG oder PNG und die Daten als CSV herunterladen.

## Lange Wartezeiten eingrenzen

* Beginnen Sie in der **Geschäftsansicht**. Vergeht zwischen Validierung und Freigabe viel Zeit, prüfen Sie, ob Dokumente auf eine manuelle Prüfung warten.
* Stellen Sie in der **IT-Ansicht** denselben Zeitraum ein. Vergleichen Sie die Dauer von OCR und Extraktion mit der Anzahl verarbeiteter Dokumente. Ein Anstieg der Dokumentenzahl allein belegt keine Störung.
* Bleibt ein Diagramm leer, erweitern Sie die **Zeiteinheit** und klicken Sie auf **Filter**. Alternativ setzen Sie die Auswahl mit **Löschen** zurück.
* Erscheint eine Fehlermeldung wie „Not Found“, ist der Abruf fehlgeschlagen. Daraus lässt sich keine Bearbeitungszeit von null ableiten. Notieren Sie für den Support die Fehler-ID, den Zeitraum und die betroffene Ansicht.

## Weiterführende Seiten

* [Analyse-Dashboard](analytics-dashboard/README.md) zeigt Bearbeitungszeiten nach Dokument, Lieferant und Dokumententyp.
* [Aktivitätsprotokollierung](settings/log-settings/README.md) erklärt, wie Sie Ereignisse filtern und exportieren.
* [Berichtsseite](report-page.md) beschreibt Dokumentenzahlen, geänderte Felder und Exportstatistiken.
