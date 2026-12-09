# M3-Export mit einer TOML-Zuordnung

Mit einer TOML-Zuordnung legen Sie fest, **welche Rechnungsdaten M3 erhalten soll und wie DocBits diese vorbereitet**. Beispielsweise können Sie Rechnungsnummer, Währung und Bestellpositionen den passenden M3-Feldern zuordnen. Außerdem lassen sich Regeln für bestimmte Abweichungen zwischen Rechnung und Bestellung festlegen.

Die TOML-Datei ist eine Anleitung zur Vorbereitung des Exports. Sie versendet selbst keine Rechnung. DocBits verwendet sie, wenn für das Dokument eine aktive Exportkonfiguration **Infor IDM + M3 (TOML)** vorgesehen ist.

## Was kann ich mit TOML machen?

| Ihr Ziel | Was Sie einstellen | Beispiel |
| --- | --- | --- |
| Rechnungsdaten an M3 übergeben | Ein DocBits-Feld einem M3-Kopffeld zuordnen. | Rechnungsnummer an `SINO` übergeben. |
| Bestellinformationen übergeben | Werte jeder vorbereiteten Wareneingangsposition zuordnen. | Die Bestellnummer der Position an `PUNO` übergeben. |
| Beträge und zusätzliche Positionen übergeben | Vorhandene Steuer-, Kosten- und Zuschlagspositionen zuordnen. | Einen anwendbaren Kostenbetrag einer M3-Kostenposition zuordnen. |
| Abweichungen zwischen Rechnung und Bestellung behandeln | Kriterien und Aktionen für die unterstützten Fälle festlegen. | Festlegen, was bei einem Preis außerhalb der vereinbarten Toleranz geschieht. |
| Belastungs- oder Gutschriften behandeln | Separate Zuordnungen für die im Ablauf erzeugten Belege konfigurieren. | Kopf und Positionen einer erzeugten Gutschrift zuordnen. |

Welche Felder und Werte erforderlich sind, hängt von Ihrer M3-Einrichtung ab. Stimmen Sie Regeln und Buchungsfolgen mit den Verantwortlichen für M3 und Finanzbuchhaltung ab. Nicht jede Rechnung erzeugt jede Positionsart.

## Eine Rechnung durch den Export begleiten

Stellen Sie sich eine Testrechnung mit der Rechnungsnummer **INV-1001** und einer Bestellposition vor:

1. DocBits liest die Rechnung und ihre extrahierten Felder.
2. Wird die Rechnung mit einer Bestellung abgeglichen, bestimmen die konfigurierten Regeln mit, welche Positionen und Werte für den Export vorbereitet werden.
3. Die TOML-Zuordnung überträgt diese Werte in M3-Felder. Im Beispiel wird die Rechnungsnummer `SINO` zugeordnet und die Bestellnummer jeder Wareneingangsposition `PUNO`.
4. Die aktive TOML-Exportkonfiguration sendet die vorbereiteten Daten an das konfigurierte Ziel. Prüfen Sie das Ergebnis in DocBits und bestätigen Sie Eingang und Buchung in M3.

Das Beispiel erläutert den Ablauf. Es bedeutet nicht, dass jeder Export eine Bestellposition erzeugt oder automatisch bucht. Eine Vorschau oder eine aktive Konfiguration allein belegt weder Eingang noch Buchung in M3.

## Schritt 1: Einen sicheren Test vorbereiten

1. Bestimmen Sie Organisation, Dokumenttyp und gegebenenfalls Unterorganisation für den Export.
2. Lassen Sie sich eine freigegebene TOML-Vorlage sowie die passenden Infor-Verbindungs- und IDM-Zuordnungsdateien geben. Die Verbindungsdatei kann Zugangsdaten enthalten und muss sicher behandelt werden.
3. Sichern Sie die funktionierende Zuordnung vor Änderungen. Bereiten Sie eine repräsentative Testrechnung und ein M3-**Testziel** vor. Berücksichtigen Sie die Bestell- und Abweichungsfälle Ihres Prozesses.

## Schritt 2: Die Daten für M3 festlegen

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Stammdaten → Regelverwaltung** und den betreffenden Regelsatz. Eine schreibgeschützte **Default**-Vorlage müssen Sie zuerst duplizieren. Der Bereich **TOML-Datei** zeigt die Zuordnung; die Regelliste zeigt Regeln, die die vorbereiteten Daten beeinflussen können.

Suchen Sie beispielsweise die Zuordnung für den Rechnungskopf und die Wareneingangspositionen. Dieser kleine Ausschnitt ist **keine vollständige Datei**:

```toml
[export_configuration.header.fields]
SINO = "[invoice_id]"

[export_configuration.receipt_lines.fields]
PUNO = "[[purchase_order]]"
```

Lesen Sie `SINO = "[invoice_id]"` so:

1. **`SINO`** ist das Zielfeld in M3.
2. **`[invoice_id]`** ist das auszulesende DocBits-Dokumentfeld.
3. Enthält dieses Feld der Testrechnung `INV-1001`, soll M3 unter `SINO` den Wert `INV-1001` erhalten.

Die zweite Zuordnung gilt für Wareneingangspositionen: `[[purchase_order]]` liest die Bestellnummer der **aktuellen Position**. In diesen Beispielen stehen einfache Klammern innerhalb der Anführungszeichen für ein Dokumentfeld, doppelte für einen Positionswert. Text ohne Klammern ist ein fester Wert. Die Klammern um eine Abschnittsüberschrift kennzeichnen dagegen den Teil der TOML-Datei.

Bestätigen Sie vor einer Änderung die DocBits-Feld-ID und das M3-Zielfeld mit Ihrem Integrationsverantwortlichen. Behalten Sie Anführungszeichen und Klammern bei. Auch gültiges TOML kann bei falschem Feldnamen oder falscher Positionsart einen falschen Wert liefern. Speichern Sie den Regelsatz nach Änderungen.

### Wo stehen die weiteren Einstellungen?

| Abschnitt | Zweck |
| --- | --- |
| `metadata` | Beschreibt die Datei, etwa ihre Version. Aktiviert keinen Export. |
| `export_configuration.header.fields` | Ordnet Daten für die gesamte Rechnung zu. |
| `export_configuration.receipt_lines.fields` | Ordnet Daten einzelner vorbereiteter Wareneingangspositionen zu. |
| `tax_lines`, `cost_lines`, `order_header_charges`, `order_line_charges` | Ordnen vorhandene Steuer-, Kosten- und Zuschlagspositionen zu. |
| `debit_note` und `credit_note` | Enthalten separate Zuordnungen für im Ablauf erzeugte Belastungs- und Gutschriften. |
| `conflict_resolution.rule` | Enthält Regeln mit Aktiv-Kennzeichen, Kriterien und Aktionen. |
| `enums` | Listet benannte Optionen auf; aktiviert diese nicht automatisch als Regeln. |

Wie Sie Kriterien und Aktionen bearbeiten, erklärt die [Regelverwaltung](../../../administration-and-setup/settings/document-processing/rule-manager/README.md). Prüfen Sie jeweils einen zutreffenden und einen nicht zutreffenden Fall. Das korrekte Ergebnis richtet sich nach der vereinbarten Regel.

## Schritt 3: TOML dem Export zuweisen

<figure><img src="../../../.gitbook/assets/s50-export_infor_idm_m3_toml_configuration-de.png" alt="Deutsches Exportformular für Infor IDM + M3 (TOML) mit TOML-Zuordnungsdatei."><figcaption><p>Deutsches Exportformular für Infor IDM + M3 (TOML) mit TOML-Zuordnungsdatei.</p></figcaption></figure>

1. Öffnen Sie **Einstellungen → Export** in der vorgesehenen Organisation. Erstellen oder öffnen Sie eine Konfiguration, die Sie bearbeiten dürfen.
2. Wählen Sie **Dokumenttyp** und gegebenenfalls **Unterorganisation**.
3. Wählen Sie unter **Export** den Eintrag **Infor** und als **Infotyp** **Infor IDM + M3 (TOML)**.
4. Hinterlegen Sie die benötigten Verbindungs- und IDM-Zuordnungsdateien. Laden Sie unter **TOML-Zuordnungsdatei** die freigegebene Datei hoch oder wählen Sie den gespeicherten Regelsatz über die TOML-Auswahl. Die abgebildete Schaltfläche heißt **Toml Sample auswählen**; andere Versionen verwenden **Select Toml Sample** oder **Select TOML**. Die `.properties`-Zuordnung der anderen M3-Variante ist eine andere Datei.
5. Prüfen Sie Dokumenttyp, Geltungsbereich und Dateien und speichern Sie. Öffnen Sie die Konfiguration erneut und kontrollieren Sie die zugewiesene TOML. Beachten Sie bei Aktivierung oder Änderung Ihren Freigabeprozess.

## Schritt 4: Den aktiven TOML-Export prüfen

Suchen Sie in der Exportliste die Zeile für den richtigen Dokumenttyp und die richtige Unterorganisation. Prüfen Sie alle drei Punkte:

1. Die Konfiguration ist **aktiv**: Der Indikator ist grün.
2. Als **Exportmethode** steht `infor-m3-toml-cloud`. Die ähnlich benannte Methode `infor-m3-cloud` gehört zur anderen M3-Zuordnungsvariante.
3. Die Konfiguration enthält die vorgesehene TOML-Datei beziehungsweise den gespeicherten Regelsatz. Prüfen Sie Methode und Datei; der frei wählbare Konfigurationstitel allein reicht nicht aus.

Eine aktive Zeile und eine zugewiesene Datei zeigen die aktuelle Konfiguration. Sie belegen nicht, welche Zuordnung ein früherer Export verwendet hat oder ob eine Rechnung M3 erreicht hat.

## Schritt 5: Werte und Übertragung testen

1. Speichern Sie den Regelsatz und weisen Sie ihn der passenden Exportkonfiguration zu in einer Nichtproduktionsumgebung. Öffnen Sie in der Regelverwaltung **Test Export Json**, geben Sie die ID des Testdokuments ein und wählen Sie **Test**. Verwendet wird die gespeicherte, zugewiesene Exportkonfiguration; ungespeicherte Editoränderungen werden nicht berücksichtigt.
2. Vergleichen Sie die Werte mit der Testrechnung. Beginnen Sie mit Rechnungsnummer, Lieferant, Währung, Datum und Gesamtbetrag. Prüfen Sie danach alle relevanten Wareneingangs-, Steuer-, Kosten- und Zuschlagspositionen. Im Beispiel muss `SINO` den Wert `INV-1001` enthalten.
3. Testen Sie die für Ihren Prozess wichtigen Bestell- und Abweichungsfälle. Ein korrekter Kopf bestätigt noch keine korrekten Positionen oder Regeln.
4. Führen Sie den vereinbarten vollständigen Export an ein freigegebenes Testziel aus. Prüfen Sie das Ergebnis in DocBits und lassen Sie **Eingang und Buchung getrennt** in M3 bestätigen. Eine angenommene Anfrage allein bestätigt keine Buchung.

## Wenn das Ergebnis nicht der Erwartung entspricht

| Beobachtung | Zuerst prüfen |
| --- | --- |
| Ein M3-Feld ist leer oder falsch | DocBits-Feld-ID, Klammern, Positionsart und gespeicherte TOML der aktiven Konfiguration prüfen. |
| Eine Position fehlt oder ein Betrag weicht ab | Quelldokument, vorbereitete Positionen und Regelresultat prüfen, bevor Sie die Zuordnung ändern. |
| M3 lehnt die Übertragung ab | Antwort mit Zielfeldanforderungen und Integrationseinstellungen vergleichen. Vor erneutem Versand prüfen, ob der Beleg bereits empfangen wurde. |

Siehe auch [M3-Integration](README.md).
