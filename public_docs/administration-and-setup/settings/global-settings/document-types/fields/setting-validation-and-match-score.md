# Festlegen von Validierung und Match Score

**Validierung erzwingen**, **OCR** und **Abgleichswert** (Match Score) entscheiden, wann ein Feldwert die Aufmerksamkeit einer Person braucht. Es sind getrennte Einstellungen, die Sie für jedes Feld eines Dokumenttyps festlegen können.

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie auf der Karte des Dokumenttyps **Felder** und suchen Sie mit **Suche nach Name** ein Feld, zum Beispiel `invoice_id` (angezeigt als **Rechnungsnummer**). Klicken Sie nach jeder Änderung auf **Einstellungen speichern**.

<figure><img src="../../../../../.gitbook/assets/dbdc-143-fields-overview-de-20261011.png" alt="Deutsche Feldeinstellungen mit getrennten Spalten für Validierung erzwingen, OCR und Abgleichswert."><figcaption><p>Validierung erzwingen, OCR und Abgleichswert sind getrennte Spalten in der Feldzeile.</p></figcaption></figure>

## Validierung erzwingen

Ist **Validierung erzwingen** eingeschaltet, muss ein Benutzer den Wert des Feldes in der Validierungsmaske bestätigen. Bis dahin wird das Feld als „erfordert Validierung“ gemeldet und das Dokument ist nicht bereit. Verwenden Sie die Option für Werte, bei denen ein Fehler teuer ist, etwa Beträge oder Bankdaten.

* Sie ist von **Erforderlich** getrennt. **Erforderlich** prüft nur, dass das Feld einen Wert hat; ein Feld als erforderlich zu markieren schaltet Validierung erzwingen nicht ein.
* Das Kontrollkästchen ist für **Versteckt**e Felder gesperrt; wenn Sie **Versteckt** einschalten, wird auch Validierung erzwingen ausgeschaltet.
* Es erstellt keine Vergleichsregel und keinen regulären Ausdruck. Eigene Prüfungen werden gesondert eingerichtet, siehe [Benutzerdefinierte Validierungsregeln](../custom-validation-rules.md).

## OCR-Schwellenwert

Der Wert **OCR** ist die minimale Erkennungskonfidenz (0 bis 100), die ein Wert benötigt. Ist die Konfidenz eines extrahierten Wertes niedriger und hat noch niemand das Feld bestätigt, markiert DocBits das Feld mit der Meldung „niedrige Konfidenz“, damit ein Benutzer es prüft.

## Match-Score-Schwellenwert

Der Wert **Abgleichswert** ist der minimale Abgleichswert (0 bis 100), den ein Wert benötigt. Ist der Wert eines extrahierten Wertes niedriger und hat noch niemand das Feld bestätigt, markiert DocBits das Feld mit der Meldung „niedriger Match Score“.

## Standardwerte und feldspezifische Werte

* Jede Feldzeile trägt ihren eigenen Wert für **OCR** und **Abgleichswert**, 50, sofern nicht geändert. Die Regler oben schreiben ihren Wert auf einmal in alle Zeilen und ersetzen feldspezifische Werte.
* Ein Wert in einer Feldzeile gilt nur für dieses Feld; es gibt keine Vererbung von den Reglern.
* Ein höherer Schwellenwert erzeugt mehr Warnungen und mehr manuelle Prüfungen, ein niedrigerer weniger. Beginnen Sie mit den Standardwerten und ändern Sie einen Schwellenwert nur für Felder, die regelmäßig falsche Werte oder unnötige Warnungen verursachen.
* **Standardwerte wiederherstellen** setzt alle Feldeinstellungen des Dokumenttyps zurück (nicht nur die Schwellenwerte), sofort und ohne Bestätigung. Verwenden Sie es nur, wenn Sie alle Ihre eigenen Einstellungen verwerfen möchten.

Ein Feld wird in dieser Reihenfolge geprüft: **Erforderlich** (Wert fehlt), dann **Validierung erzwingen**, dann die Schwellenwerte für OCR und Abgleichswert.

Zu den anderen Spalten siehe [Felder](README.md) und [Feldeigenschaften konfigurieren](configuring-field-properties-1.md).
