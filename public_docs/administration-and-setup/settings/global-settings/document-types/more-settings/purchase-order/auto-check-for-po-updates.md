# Automatische Prüfung auf PO-Aktualisierungen

Bestellungen ändern sich im ERP, nachdem DocBits sie geladen hat: Zeilen kommen hinzu, Mengen oder Preise werden angepasst, oder andere Rechnungen verbrauchen einen Teil der Bestellung. **Automatische Prüfung auf PO-Aktualisierungen** stellt sicher, dass Personen, die eine Rechnung abgleichen, mit den aktuellen Bestelldaten arbeiten und nicht mit einer veralteten Kopie.

## Wo Sie die Einstellung finden

**Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie auf der Karte des Dokumenttyps das Zahnradsymbol (**Weitere Einstellungen**), öffnen Sie den Abschnitt **Bestellung** und schalten Sie **Automatische Prüfung auf PO-Aktualisierungen** ein.

<figure><img src="../../../../../../.gitbook/assets/docbits_purchase_order_settings_2.jpg" alt="Schalter Automatische Prüfung auf PO-Aktualisierungen eingeschaltet, mit einem Pfeil darauf"><figcaption><p>Der Schalter <strong>Automatische Prüfung auf PO-Aktualisierungen</strong> im Abschnitt Bestellung.</p></figcaption></figure>

## Was passiert, wenn die Einstellung eingeschaltet ist

Bei jedem Öffnen des Bildschirms **Bestellabgleich** für ein Dokument vergleicht DocBits die im Dokument gespeicherten Bestelldaten mit den aktuellen Bestelldaten. Eine Bestellung gilt als **aktualisiert**, wenn

* sich die Anzahl der Zeilen unterscheidet oder
* eine Zeile seit dem Laden geändert wurde oder ihr berechneter Stückpreis abweicht.

Die verbrauchte Menge der Zeilen (wie viel einer Zeile bereits durch andere Dokumente abgeglichen ist) wird stillschweigend aktualisiert und zählt nicht als Aktualisierung.

Bei einer aktualisierten Bestellung erscheint neben dem Aktualisierungssymbol an der Bestellnummer ein **Info-Symbol**. Es weist den Benutzer darauf hin, dass die Bestellung aktualisiert werden sollte, bevor Entscheidungen getroffen werden.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/docbits_purchase_order_4.png" alt="Bestellnummer mit einem Pfeil auf das Info-Symbol neben dem Aktualisierungssymbol"><figcaption><p>Das Info-Symbol neben dem Aktualisierungssymbol kennzeichnet eine aktualisierte Bestellung.</p></figcaption></figure></div>

Um die aktuellen Daten zu laden, klicken Sie auf das **Aktualisierungssymbol** neben der Bestellnummer.

## Automatisch aktualisieren

Ist **Automatische Prüfung auf PO-Aktualisierungen** eingeschaltet, erscheint darunter ein zweiter Schalter, **PO-Daten automatisch aktualisieren**. Ist dieser eingeschaltet, aktualisiert DocBits aktualisierte Bestellungen selbstständig und führt den automatischen Bestellabgleich erneut aus, sodass Benutzer nicht auf das Aktualisierungssymbol klicken müssen. Solange eine Bestellung auf die Aktualisierung wartet, wird der automatische Export des Dokuments zurückgehalten.

## Wann sie sinnvoll ist

* Schalten Sie sie ein, wenn sich Bestellungen in Ihrem ERP zwischen Rechnungseingang und Abgleich häufig ändern.
* Lassen Sie sie aus, wenn Bestellungen stabil sind. Die Prüfung fügt bei jedem Öffnen des Abgleichbildschirms eine Abfrage der aktuellen Bestelldaten hinzu.

{% hint style="warning" %}
Eine Aktualisierung ersetzt die Bestelldaten im Dokument durch die aktuellen Daten aus dem ERP. Prüfen Sie das Abgleichergebnis nach einer Aktualisierung, besonders wenn **PO-Daten automatisch aktualisieren** eingeschaltet ist.
{% endhint %}

**Passende Anleitungen** · [Regeln für die Übereinstimmung von Bestellungen](purchase-order-matching-rules.md) · [Toleranzen und PO-Vergleich mit eindeutiger Referenz](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
