# Beispielskripte

Diese Beispiele zeigen typische Skriptaufgaben für die Dokumentenverarbeitung. Jedes hat eine kurze Beschreibung, den Auslöser, für den es gedacht ist, das vollständige Skript, eine Erklärung und die verwendeten Funktionen.

{% hint style="warning" %}
**Vor der Verwendung anpassen.** Die Beispiele sind Ausgangspunkte, keine fertigen Lösungen. Feldnamen (zum Beispiel `supplier_id`, `purchase_order`, `net_amount`), Tabellen- und Spaltennamen, Lookup-Tabellen, Benutzergruppen, Schwellenwerte, Währungen und Steuercodes sind Platzhalter, die Sie an Ihren eigenen Dokumenttyp und Ihre Organisation anpassen müssen. Testen Sie jedes Skript in einer Testorganisation mit repräsentativen Dokumenten, bevor Sie es für Live-Dokumente aktivieren.
{% endhint %}

## Wo Skripte erstellt werden

Skripte gehören zu einem Dokumenttyp. Öffnen Sie **Einstellungen → Dokumenttypen** (Gruppe **Dokumentenverarbeitung**), wählen Sie beim Dokumenttyp **Skripte** und verwenden Sie **Neu**. Der dort gewählte **Auslöser** legt fest, wann das Skript läuft. Siehe [Skriptaktivierung und -verwaltung](../../script-activation-and-management.md) und [Testen von Skripten](../../testing-scripts.md).

## Auslöser <a href="#triggers" id="triggers"></a>

Die unten genannten Auslösernamen sind die, die der Skript-Editor anbietet, mit einer Ausnahme: `ON_AUTO_LOOKUP_POPULATION` wird vom System gestartet, wenn ein Lookup Felder füllt, und **kann im Editor nicht ausgewählt werden**. Die Beispiele verwenden hauptsächlich `AFTER_FORMATTING` und `ON_FIELD_CHANGE`.

| Auslöser | Wann das Skript läuft |
| --- | --- |
| `AFTER_EXTRACTION` | Nachdem die Werte aus dem Dokument extrahiert wurden. |
| `BEFORE_TRANSFORMATION`, `AFTER_TRANSFORMATION` | Vor oder nach dem Transformationsschritt. |
| `BEFORE_PO_MATCHING` | Vor dem PO-Matching. |
| `BEFORE_VALIDATION`, `AFTER_VALIDATION` | Vor oder nach dem Validierungsschritt. |
| `BEFORE_FORMATTING`, `AFTER_FORMATTING` | Vor oder nach der Formatierung der Werte (Daten, Beträge). `AFTER_FORMATTING` ist die übliche Wahl für Prüfungen und Berechnungen bei frisch verarbeiteten Dokumenten; er läuft einmal pro Verarbeitungslauf. |
| `ON_FIELD_CHANGE` | Immer wenn ein Benutzer im Validierungsbildschirm ein Feld ändert, sodass Regeln wie „Pflichtfeld, wenn …“ aktuell bleiben, während Personen arbeiten. |
| `ON_TABLE_CHANGE` | Immer wenn ein Benutzer eine Tabelle ändert. |
| `ON_AUTO_LOOKUP_POPULATION` | Wenn ein Lookup Felder automatisch füllt. Im Editor nicht auswählbar. |
| `ON_SAVE` | Wenn ein Benutzer das Dokument speichert. |
| `APPROVAL` | Im Genehmigungsschritt. |
| `ALL` | An den meisten Auslösepunkten, und immer nach den Skripten der konkreten Auslöser. Mit Vorsicht verwenden, weil das Skript dann sehr oft läuft. |

## Beispiele nach Anwendungsfall

### Datenvalidierung
- [Lieferanten-Lookup-Validierung](lookup-supplier-validation.md) — Lieferant gegen Stammdaten validieren
- [Tabellensummen-Validierung](table-sum-validation.md) — Prüfen, ob die Zeilensummen zum Nettobetrag passen

### Automatisierung
- [Automatisches PO-Matching](auto-po-matching.md) — Automatisches PO-Matching starten
- [Auto-Export nach Bedingungen](status-auto-export.md) — Validierung für risikoarme Rechnungen überspringen (mit Vorsicht verwenden)
- [Fälligkeitsberechnung](due-date-calculation.md) — Zahlungsbedingungen berechnen und Wochenenden überspringen

### Geschäftsregeln
- [Steuercode-Erkennung](tax-code-detection.md) — Steuercode aus Dokumenttext und Beträgen ableiten
- [Aufgabe bei hohem Betrag](task-high-amount.md) — Genehmigungsaufgabe für große Rechnungen anlegen
- [Dynamische Pflichtfelder](dynamic-required-fields.md) — Pflichtfelder abhängig von der Währung ändern

### Volltext- und Vektorsuche
Diese Beispiele erfordern, dass die Volltextsuche für Ihre Organisation aktiviert ist (siehe [Volltext- und Vektorsuch-Funktionen](../fulltext-search-functions.md)).
- [Duplikat-Rechnungserkennung](duplicate-invoice-detection.md) — Mögliche doppelte Rechnungen finden
- [Ähnliche Dokumente erkennen](similar-document-detection.md) — Einen Hinweis bei sehr ähnlichen Dokumenten anzeigen
- [Compliance-Textsuche](compliance-text-search.md) — Mit dem Archiv Lieferanten finden, die zuvor eine Compliance-Formulierung verwendet haben
- [ERP-Lieferanten-Validierung](erp-vendor-validation.md) — Lieferant gegen ERP-Stammdaten validieren
- [Fehlende Felder aus Dokumenthistorie füllen](fill-missing-fields-from-history.md) — Einen Lieferantennamen aus früheren Dokumenten vorschlagen

### Weitere Beispiele
- [Berechnung der Gesamtkosten](calculating-total-charges-script-for-docbits-1.md) — Fracht- und Verpackungsbeträge addieren
- [Leere Zeilen löschen](delete-lines-with-empty-quantity-and-amount.md) — Leere Zeilen entfernen und den Nettobetrag prüfen
- [Felder formatieren und kombinieren](more-examples.md) — Referenznummern auffüllen, erweiterte Rechnungsnummern bilden
- [USD als Standardwährung](usd-as-default-currency.md) — Eine Standardwährung setzen und prüfen
