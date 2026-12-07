# Fehlerbehebung

Typische Probleme mit Feldern und wie Sie die zugehörige Einstellung finden. Alle Einstellungen stehen auf der Seite **Feldeinstellungen**: **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, dann **Felder** auf der Karte des Dokumenttyps.

| Symptom | Was Sie prüfen sollten |
| --- | --- |
| Ein Feld bleibt nach der Extraktion leer | Prüfen Sie in der Feldzeile **KI nutzen**. **No** bedeutet, dass die KI-Extraktion das Feld nicht füllt; **Default** behält das eingebaute Verhalten des Feldes bei. |
| Ein Dokument lässt sich nicht validieren und ein Feld ist als erforderlich markiert | Das Feld ist **Erforderlich** und hat keinen Wert. Füllen Sie das Feld oder schalten Sie **Erforderlich** für den Dokumenttyp aus, wenn der Wert nicht immer vorhanden ist. |
| Ein Feld zeigt „erfordert Validierung“ | **Validierung erzwingen** ist für das Feld eingeschaltet. Ein Benutzer muss den Wert in der Validierungsmaske bestätigen. Schalten Sie die Option nur aus, wenn der Wert keine manuelle Prüfung braucht. |
| Ein Feld zeigt eine Meldung zu niedriger Konfidenz oder niedrigem Match Score | Die Erkennungskonfidenz liegt unter dem Schwellenwert **OCR** oder der Abgleich unter dem Schwellenwert **Abgleichswert** des Feldes (oder der Standardregler oben). Prüfen Sie den Wert; senken Sie den Schwellenwert nur, wenn die Warnungen nicht hilfreich sind. |
| Ein Feld lässt sich nicht bearbeiten | **Schreibgeschützt** ist für das Feld eingeschaltet. |
| Ein Feld wird nicht angezeigt | **Versteckt** ist für das Feld eingeschaltet. Das Einschalten von Versteckt schaltet auch Erforderlich und Validierung erzwingen aus. |
| Eine Änderung hat keine Wirkung | **Einstellungen speichern** wurde nicht angeklickt, oder Sie haben einen anderen Dokumenttyp geändert. Einstellungen werden je Dokumenttyp gespeichert. |
| Viele Felder haben sich gleichzeitig geändert | Das Kontrollkästchen in einer Spaltenüberschrift schaltet diese Spalte für alle Felder des Dokumenttyps ein oder aus. Prüfen Sie die Zeilen vor dem Speichern, und beachten Sie, dass **Standardwerte wiederherstellen** alle Feldeinstellungen des Dokumenttyps sofort und ohne Bestätigung zurücksetzt. Die Regler für OCR und Abgleichswert überschreiben den Wert jeder Zeile. |

Die Bedeutung jeder Spalte steht unter [Felder](README.md) und [Validierung und Match Score festlegen](setting-validation-and-match-score.md).
