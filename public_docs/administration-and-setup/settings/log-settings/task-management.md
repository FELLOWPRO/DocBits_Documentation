# Aufgabenverwaltung

Die **Aufgabenverwaltung** listet die geplanten Hintergrundaufgaben auf, die DocBits automatisch ausführt, zum Beispiel wiederkehrende Importe, Bereinigungen und Synchronisierungen. Zu jeder Aufgabe sehen Sie, wann sie zuletzt gelaufen ist, wie oft sie läuft und wann sie als Nächstes läuft. Sie können eine Aufgabe auch sofort starten. Verwenden Sie die Seite, wenn Sie prüfen müssen, ob ein wiederkehrender Job planmäßig läuft, oder um ihn außerhalb seines normalen Zeitplans erneut auszuführen.

Die Seite steht Administratoren unter `/settings/log-settings` zur Verfügung. Sie ist nicht im Einstellungsmenü aufgeführt; öffnen Sie sie daher über diese Adresse oder über einen Link, den Ihnen der DocBits-Support gibt.

## Die Aufgabenliste

| Spalte | Bedeutung |
| --- | --- |
| **Task** | Der Name der Hintergrundaufgabe. |
| **Ran for the last time** | Datum und Uhrzeit der letzten Ausführung, im konfigurierten Datumsformat. |
| **Interval** | Wie oft die Aufgabe läuft, zum Beispiel täglich zu einer festen Uhrzeit. |
| **Run next time** | Wann die Aufgabe als Nächstes geplant ist. |
| **Start now** | Die Aktualisieren-Schaltfläche führt die Aufgabe sofort erneut aus. |

* **Suchen**: Geben Sie im Feld **Search Task** einen Namen ein, um eine Aufgabe zu finden.
* **Sortieren**: Verwenden Sie die kleinen Pfeile neben einer Spaltenüberschrift, um die Liste zu sortieren.
* **Anordnen**: Ziehen Sie eine Spaltenüberschrift, um die Spalte zu verschieben.
* **Seitenaufteilung**: Wählen Sie unten **Tasks per Page** (10, 15, 20 oder 25) und blättern Sie mit den Seitensteuerungen durch die Liste.

## Eine Aufgabe manuell starten

Wählen Sie die Aktualisieren-Schaltfläche in der Spalte **Start now**. DocBits bestätigt mit der Meldung, dass die Aufgabe erneut ausgelöst wurde, oder mit einer Fehlermeldung, wenn sie nicht gestartet werden konnte. Der reguläre Zeitplan wird dadurch nicht geändert.

{% hint style="warning" %}
Eine von Hand gestartete Aufgabe läuft zusätzlich zu ihrem normalen Zeitplan für Ihre gesamte Organisation. Starten Sie eine Aufgabe nur, wenn Sie wissen, was sie tut, und starten Sie dieselbe Aufgabe nicht wiederholt, solange sie noch läuft. Wenn Sie nicht sicher sind, welche Aufgabe Sie ausführen sollen, fragen Sie zuerst den DocBits-Support.
{% endhint %}

**Passende Anleitungen** · [Aktivitätsprotokollierung](README.md)
