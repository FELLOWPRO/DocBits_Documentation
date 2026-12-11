# Die zwölf Fragen im Validierungs-Setup

Öffnen Sie unter [E-Rechnungs-Prüfung](README.md) die Karte **Validierungs-Setup**. Wählen Sie **Antworten bearbeiten** und dann **Eigene Konfiguration**. Der Assistent geht von **B2B Inland** aus. Die Fragen unten sind sinngemäß formuliert.

## Welche Dateien nehmen Sie an?

| Frage | Was Ihre Auswahl bewirkt |
| --- | --- |
| 1. Welche XRechnung-Versionen nehmen Sie an? | Wählen Sie die Versionen Ihrer Lieferanten aus. Fehlt eine Version, meldet DocBits `VAL-VERSION-NOT-ALLOWED` und beendet die Prüfung vor dem Schemaabgleich. |
| 2. Welche ZUGFeRD- und Factur-X-Profile erlauben Sie? | Prüfen Sie, ob Ihr Prozess Rechnungspositionen braucht. **MINIMUM** und **BASIC WL** enthalten keine Positionen. Für ein ausgeschlossenes Profil erscheint `VAL-PROFILE-NOT-ALLOWED`. |
| 3. Lassen Sie auch PDF/A-1 und PDF/A-2 zu? | Standardmäßig erwartet DocBits PDF/A-3. Lassen Sie ältere Varianten zu, meldet DocBits `PDFA-NOT-A3` als Warnung und prüft das eingebettete XML weiter. Prüfen Sie auch, ob Ihre Organisation diese Regel manuell verschärft hat. |

Die [Versions- und Profilliste](validation-setup.md) erklärt, wie DocBits die Versionsnummer in der Datei zuordnet.

## Welche Bankdaten brauchen Sie?

| Frage | Was Ihre Auswahl bewirkt |
| --- | --- |
| 4. Nehmen Sie Rechnungen ohne IBAN an? | Bei **Ja** stuft DocBits bestimmte fehlende Zahlungsangaben, etwa `BR-50`, zur Warnung herab. Eine angegebene IBAN kann weiterhin an der Prüfsumme scheitern. |
| 5. Akzeptieren Sie ausschließlich deutsche IBANs? | Bei dieser Einschränkung löst eine IBAN mit anderem Länderpräfix `VAL-IBAN-COUNTRY-NOT-ALLOWED` aus. Nehmen Sie vor der Auswahl eine Rechnung eines ausländischen Lieferanten zur Hand. |
| 6. Muss bei einer Überweisung ein BIC vorliegen? | Ist der BIC Pflicht, führen ein fehlender oder fehlerhafter BIC zu einem Fehler. Sonst darf das Feld leer bleiben. Bei einem ungültigen BIC erscheint eine Warnung. |

## Welche Steuerfälle und Rundungen kommen vor?

| Frage | Was Ihre Auswahl bewirkt |
| --- | --- |
| 7. Nehmen Sie Reverse-Charge-Rechnungen an? | Bei **Nein** meldet DocBits die Steuerkategorie `AE` als Fehler. |
| 8. Nehmen Sie innergemeinschaftliche Lieferungen an? | Bei **Nein** löst die Steuerkategorie `K` einen Fehler aus. Die Zuordnung zum [ERP-Steuercode](../tax-code-mapping.md) erfolgt später beim Export. |
| 9. Welche Rundungsdifferenz lassen Sie zu? | Bei **0,00 €** gelten die regulären Summenregeln. Bei **0,01 €** oder **0,05 €** vergleicht DocBits die nachrechenbaren Beträge für Steuer, Bruttosumme und Zahlbetrag mit der gewählten Toleranz. |

Angenommen, die Bruttosumme ergibt rechnerisch 119,00 €. Bei einer Toleranz von 0,01 € liegt 119,01 € noch innerhalb der Grenze. Bei 119,02 € erscheint `VAL-AMOUNT-SUM-MISMATCH`. Die zugehörigen Regeln `BR-CO-14`, `BR-CO-15` und `BR-CO-16` kann DocBits nur für Summen zur Warnung herabstufen, die es aus dem XML berechnen konnte.

## Welche Referenz und welche Folgeaktion brauchen Sie?

| Frage | Was Ihre Auswahl bewirkt |
| --- | --- |
| 10. Wann brauchen Sie die Käuferreferenz (BT-10)? | **Optional** macht `BR-DE-15` zur Warnung. In der Standardeinstellung bleibt die Referenz bei XRechnung Pflicht. Verlangen Sie sie immer, prüft DocBits das Feld auch bei anderen geprüften Formaten. Bei öffentlichen Auftraggebern steht hier häufig die Leitweg-ID. |
| 11. Was soll bei einem Fehler geschehen? | **Ablehnen** aktiviert die Blockierung. Beim Weiterverarbeiten mit Warnung bleiben Fehler im Bericht sichtbar. **Nur protokollieren** wandelt Fehler in Warnungen um, soweit die Prüfung weiterlaufen konnte. Dieser Modus blockiert keine Rechnung und löst keine Lieferantenbenachrichtigung aus. |
| 12. Soll DocBits den Lieferanten benachrichtigen? | Prüfen Sie diese Einstellung auch bei ausgeschalteter Blockierung. Unter [Aktionen](../notification-routing.md) legen Sie fest, welcher Agent den Befund bearbeitet. |

## Vor dem Speichern

Vergleichen Sie im Schritt **Prüfen** die neuen Werte mit Ihrer bisherigen Konfiguration. Manuelle [Regelanpassungen](validation-rule-severities.md) bleiben erhalten. Falls ein Befund danach unerwartet als Fehler erscheint, suchen Sie in der Regeltabelle nach seinem Code.
