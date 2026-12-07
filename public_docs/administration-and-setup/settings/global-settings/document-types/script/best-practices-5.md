# Bewährte Vorgehensweisen

Empfehlungen für Skripte, die in der Dokumentenverarbeitung von DocBits laufen. Die technischen Grundlagen finden Sie unter [Skriptaktivierung und -verwaltung](script-activation-and-management.md) und [Skripterstellung in DocBits](scripting-in-docbits/README.md).

## Jedes Skript klein halten und auf eine Aufgabe beschränken

* Ein Skript pro Aufgabe, zum Beispiel „Fälligkeitsdatum berechnen“ oder „Lieferanten prüfen“. Kleine Skripte lassen sich leichter testen, ausschalten und erklären.
* Mehrere Skripte eines Dokumenttyps laufen nacheinander. Legen Sie die **Execution order** fest, wenn ein Skript vom Ergebnis eines anderen Skripts mit demselben Auslöser abhängt (kleinere Zahlen laufen zuerst). Skripte mit unterschiedlichen Auslösern laufen in der Reihenfolge der Verarbeitungsschritte.
* Geben Sie jedem Skript einen Namen, der sagt, was es tut.

## Den Auslöser bewusst wählen

* Verwenden Sie `AFTER_FORMATTING` für Prüfungen und Berechnungen bei frisch verarbeiteten Dokumenten; er läuft einmal pro Verarbeitungslauf.
* Verwenden Sie `ON_FIELD_CHANGE` nur für Regeln, die reagieren müssen, während eine Person ein Dokument bearbeitet, etwa „Pflichtfeld, wenn …“. Er läuft bei jeder Feldänderung, halten Sie diese Skripte daher kurz.
* Die Liste der Auslöser steht unter [Beispielskripte](scripting-in-docbits/sample-scripts/README.md#triggers).

## Die von DocBits bereitgestellten Funktionen nutzen

* Lesen und schreiben Sie Werte mit `get_field_value()` und `set_field_value()` und kennzeichnen Sie das Ergebnis mit `set_field_as_invalid()` und `set_field_as_valid()`, damit Benutzer eine klare Meldung am Feld sehen.
* Sichern Sie Berechnungen ab: Ein Feld kann leer sein, und `float("abc")` löst einen Fehler aus. Umschließen Sie Umwandlungen mit `try` / `except ValueError` und verwenden Sie Standardwerte.
* Verlassen Sie sich nicht auf `print()`; die Ausgabe geht ins Server-Log und ist im Editor nicht sichtbar.

## Vor der Aktivierung testen

* Testen Sie jedes neue oder geänderte Skript in einer Testorganisation mit repräsentativen Dokumenten, auch mit Dokumenten mit leeren Feldern und ungewöhnlichen Werten.
* Eine veröffentlichte Version ist schreibgeschützt. Ändern Sie sie, indem Sie im **Versionsverlauf** einen Entwurf erstellen, den Entwurf testen und ihn dann zur aktiven Version machen. Halten Sie die vorherige Version bereit, um zurückzugehen.
* Skripte, die Status ändern, Aufgaben anlegen oder Dokumente exportieren, haben Auswirkungen auf nachfolgende Schritte. Testen Sie sie mit besonderer Sorgfalt.

## Skripte sicher und nachvollziehbar halten

* Legen Sie keine Passwörter, Token oder andere Geheimnisse in einem Skript ab.
* Schalten Sie ein nicht mehr benötigtes Skript aus (**Inaktiv**), statt es mit unklarem Zweck aktiv zu lassen.
* Fügen Sie kurze Kommentare hinzu, die den fachlichen Grund erklären („Lieferant X sendet den Nettobetrag immer ohne Fracht“), nicht nur, was der Code tut.
