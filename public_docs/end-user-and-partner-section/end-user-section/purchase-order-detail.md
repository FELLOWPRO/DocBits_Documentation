# Bestelldetails

Stimmt die gelieferte Menge mit der Bestellung überein? In den Bestelldetails vergleichen Sie für jede Position die bestellte mit der bereits empfangenen Menge. Die Dokumentvorschau hilft Ihnen, Abweichungen direkt am Original zu prüfen.

## Eine Bestellung öffnen

1. Öffnen Sie im Hauptmenü die Bestellübersicht.
2. Suchen Sie nach der Bestellnummer oder grenzen Sie die Liste mit Filtern ein.
3. Wählen Sie in der betreffenden Zeile die Aktion zum Anzeigen der Bestellung. Achten Sie auf das Augensymbol oder die Spalte für Aktionen.

Prüfen Sie die Bestellnummer in der Überschrift, bevor Sie die einzelnen Positionen vergleichen.

<figure><img src="../../.gitbook/assets/purchase-order-detail-de.png" alt="Deutsche Bestelldetails mit acht Bestellfeldern und den Spalten für Menge, empfangene Menge und Preise"><figcaption><p>Oben stehen die Bestelldaten, darunter die Spalten der Positionen. Die Werte sind verdeckt. Die einzelnen Positionen und der Originalbeleg liegen außerhalb des Bildausschnitts.</p></figcaption></figure>

## Bestelldaten

| Feld | Bedeutung |
| --- | --- |
| **Status der Bestellung** | Aktueller Bearbeitungsstand, zum Beispiel OPEN für eine offene Bestellung. |
| **Bestellnummer** | Eindeutige Nummer der Bestellung. |
| **Bestelldatum** | Tag, an dem die Bestellung aufgegeben wurde. |
| **Gewünschtes Lieferdatum** | In der Bestellung angegebener Lieferwunsch. |
| **Gesamtbetrag** | Wert der gesamten Bestellung. |
| **Name des Empfängers** | Empfänger der Lieferung. |
| **Lagerhaus** | Lager, für das die Waren bestellt wurden. |
| **Geocode** | Standortcode des Lagers. |

## Bestellpositionen prüfen

Jede Zeile steht für eine Position. Ein grünes Häkchen neben der empfangenen Menge bedeutet, dass die gesamte bestellte Menge dieser Position eingegangen ist.

| Spalte | Bedeutung |
| --- | --- |
| **Status** | Bearbeitungsstand der Position, zum Beispiel OPEN. |
| **Zeilennummer** | Nummer der Position in der Bestellung. |
| **Artikel-ID** | Interne Artikelnummer. |
| **Lieferantenartikel-ID** | Artikelnummer beim Lieferanten. |
| **Beschreibung** | Bezeichnung der Ware oder Dienstleistung. |
| **Menge** | Bestellte Anzahl. |
| **Empfangene Menge** | Bisher eingegangene Anzahl. |
| **Einzelpreis** | Preis pro Einheit. |
| **Gesamtbetrag** | Wert dieser Position. |

### Gebühren einer Position

Ist einer Position beispielsweise ein Anteil der Fracht- oder Bearbeitungskosten zugeordnet, erscheint in der ersten Spalte ein Gebührensymbol. Wählen Sie es, um die Gebühren der Position ein- oder auszublenden. Die zusätzliche Tabelle zeigt die Gebühren-ID, den Betrag, die Gebührenart und die zugehörige Bestellnummer. Fehlen zugeordnete Gebühren, erscheint kein Symbol.

DocBits liest die Gebühren aus dem Bestelldokument aus. Wie Sie die Beträge mit der Rechnung abgleichen, erfahren Sie unter [Werkzeuge für den Bestellabgleich](purchase-order-matching/purchase-order-matching-tools.md) und [Gesamtgebühren vergleichen](../../administration-and-setup/workflow/cards-overview/and/compare-with-purchase-order/compare-total-charges.md).

## Dokumentvorschau

Vergleichen Sie die erfassten Werte mit der PDF-Vorschau der Originalbestellung. Wenn die Vorschau nicht neben den Bestelldaten steht, scrollen Sie unter die Positionen.

## Bestellung nicht gefunden

Gehört die Bestellnummer in der Adresse zu keiner Bestellung Ihrer Organisation, zeigt DocBits an, dass keine Daten gefunden wurden. Kehren Sie zur [Bestellübersicht](purchase-order-dashboard.md) zurück und öffnen Sie die Bestellung aus der Liste.

## Weitere Anleitungen

- [Bestellübersicht](purchase-order-dashboard.md) zum Suchen und Filtern von Bestellungen
- [Bestellabgleich](purchase-order-matching/README.md) zum Vergleichen einer Rechnung mit einer Bestellung
