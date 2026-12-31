# Transformationsregeln

## Vom extrahierten Wert zur nachgelagerten Prüfung

<figure><img src="../../../../../.gitbook/assets/process-transformation-en-20261103.png" alt="How transformation rules work: An extracted value becomes a specifically processed value."><figcaption><p><em>Abbildung · Englisch</em> — Ein extrahierter Wert wird zu einem gezielt verarbeiteten Wert. Das Diagramm ist schematisch; das tatsächliche Verhalten bestimmen die aktiven Einstellungen Ihrer Organisation.</p></figcaption></figure>

Eine Transformation ändert vorhandene Daten; sie führt keine erneute OCR aus. Sie liest eine Eingabe, prüft ihre Bedingung, führt die konfigurierten Schritte aus und schreibt das Ergebnis zurück. Ist die Bedingung nicht erfüllt, wird die Regel übersprungen.

**Beispiel:** Eine Tabellenzelle enthält `STK`. Ein Werte-Mapping, das für den Lieferanten gilt, schreibt `PCE`. Das nachgelagerte PO matching verwendet dann den normalisierten Einheitencode. Testen Sie außerdem einen Wert, der bereits normalisiert ist, und einen Wert, für den die Regel nicht gelten soll.

1. **Auslöser:** Während der Verarbeitung können Regeln nach der Extraktion laufen. In neueren Versionen fügt **Run after lookup population (before PO match)** einen Durchlauf nach dem Lookup hinzu. Run-once-Regeln, die diese Option verwenden, werden während des Durchlaufs nach der Extraktion zurückgehalten. Das Speichern geänderter Extraktionsdaten kann Regeln ebenfalls erneut ausführen.
2. **Reihenfolge:** Innerhalb eines Laufs werden die Bereiche in dieser Reihenfolge verarbeitet: **Header field → Routing → Table rows → Table column**. Innerhalb jedes Bereichs bestimmen Priorität und Key die Reihenfolge.
3. **Wirkung:** Eine Regel für Datentabellen kann Positionen ändern oder entfernen. Dadurch können sich die Zeilenanzahl und die Voraussetzungen für das PO matching ändern. Werden bereits zugeordnete Zeilen ersetzt, kann eine bestehende Zuordnung verloren gehen.
4. **Kontrolle:** Vergleichen Sie Eingabe, Vorschau und gespeichertes Ergebnis. Ist die Ausführungsprotokollierung eingeschaltet, zeigt der Bedingungs-Trace, warum eine Regel angewendet oder übersprungen wurde.

**Prüfen Sie Wiederholungen:** Eine Regel sollte ihren bereits aufbereiteten Wert nicht bei jedem Speichern erneut ändern. Verwenden Sie geeignete idempotente Schritte, eine unveränderte Quelle oder die beabsichtigte einmalige Ausführung. Details und Beispiele folgen unten; [PO matching rules](../more-settings/purchase-order/purchase-order-matching-rules.md) erklären das nachgelagerte Mapping.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules/v1/de.mp4" %}

## Praxisbeispiel

[OCR-Fehler in einer PO-Nummer korrigieren](correct-po-number-ocr-error.md): Ändern Sie das betroffene Präfix `060` in `06O`, behalten Sie die übrigen Zeichen bei und prüfen Sie nicht betroffene Werte.

## Überblick

**Geltungsbereich:** Eine Regel gilt für eines der folgenden Ziele:

* ein **header field** (Rechnungsnummer, Währung, USt-IdNr. des Lieferanten …),
* eine **field group**: ein Feld innerhalb einer wiederholbaren Gruppe des Layouts, einmal je Kopie der Gruppe verarbeitet,
* eine **column** in jeder Zeile einer Datentabelle (Einheit, Artikelnummer, Preisbasis …),
* die **rows** einer Datentabelle (leeren, eine Zeile hinzufügen),
* ein **Attribut des Dokuments** — derzeit die Unterorganisation, zu der es gehört (**Routing**).

Jede Regel **liest** einen Wert, schickt ihn durch eine kurze **Pipeline** von Schritten und **schreibt** das Ergebnis zurück. Regeln laufen vor dem PO-Matching; die genauen Durchläufe stehen unter [Wann Regeln laufen](#wann-regeln-laufen). Muss eine Regel in einer festen Reihenfolge relativ zu Validierung oder Skripten laufen, prüfen Sie zuerst das Ausführungsprotokoll.

Transformationsregeln ersetzen die meisten kleinen Skripte, die Organisationen früher geschrieben haben, um „dieses Feld immer zu trimmen“, „die Einheitencodes dieses Lieferanten zuzuordnen“, „das Präfix hinzuzufügen, das unser ERP erwartet“ oder „die Positionen dieses Lieferanten zu einer Summenzeile zusammenzufassen“ — durch ein Formular, eine Live-Vorschau und ohne Code.

### Gelöste Probleme

| Anforderung                                                                                  | Regel                                                                                              |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Ein Lieferant druckt die Rechnungsnummer ohne das Präfix `INV-`, das unser ERP erwartet      | Header field _Invoice Number_, nur für diesen Lieferanten: Trim → UPPERCASE → Affix: add prefix `INV-` |
| Lieferanten senden deutsche Einheitencodes (`STK`, `Std`), das ERP erwartet UN/ECE-Codes (`PCE`, `HUR`) | Table column _UNIT_: Map values `STK → PCE`, `KG → KGM`, `Std → HUR`                        |
| Artikelnummern enthalten ein Präfix wie `Art.-Nr. 4711`                                      | Table column _ITEM\_NUMBER_: Affix: strip prefix `Art.-Nr.`                                        |
| USt-IdNrn. enthalten Leerzeichen und Punkte                                                  | Header field _Supplier Tax ID_: Sanitise, keep alphanumeric                                       |
| Ein Lieferant wird über die Summe zugeordnet, nicht über Positionen                         | Table rows: Clear all rows → Add a row with dem Nettobetrag                                        |
| Alle Dokumente bestimmter Lieferanten gehören zu einer Unterorganisation                     | Routing: Unterorganisation setzen, wenn _Supplier ID is one of …_                                |
| Datumswerte müssen in einem festen Format in ein Freitextfeld geschrieben werden             | Header field: Reformat date `%d.%m.%Y`                                                             |
| Die PO-Nummer steht im falschen Feld (zum Beispiel in _Invoice Number_)                      | Header field _Purchase Order_: aus _Invoice Number_ lesen, nur wenn _Purchase Order is empty_     |
| Die PO-Nummer trägt führende Nullen oder ein Präfix, das die Bestellung nicht hat             | Header field _Purchase Order_: Trim `0` links, oder Affix: strip prefix                           |
| Artikelnummern unterscheiden sich von den Bestellpositionen in Groß-/Kleinschreibung, Leerzeichen oder Präfixen | Table column _ITEM\_NUMBER_: Affix: strip prefix → Sanitise → UPPERCASE              |

## Transformationsregeln aktivieren

Transformationsregeln werden **pro Dokumenttyp** von einem **Organisationsadministrator** eingeschaltet. Der Schalter ist **standardmäßig aus**: Solange er für einen Dokumenttyp aus ist, läuft keine seiner Regeln, auch wenn Regeln existieren.

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Klicken Sie auf der Karte des Dokumentstyps auf das **settings**-Symbol (Zahnrad).
3. Öffnen Sie **Transformation Rules** und aktivieren Sie den Schalter (er ist aus, bis Sie ihn einschalten). Klicken Sie auf **Manage transformation rules**, um die Liste zu öffnen.

<figure><img src="../../../../../.gitbook/assets/doc-type-rule-toggles-20261207-de.png" alt="Die Regelschalter in den weiteren Einstellungen eines Dokumenttyps, darunter Transformationsregeln"><figcaption><p>Der Schalter Transformationsregeln in den weiteren Einstellungen eines Dokumenttyps</p></figcaption></figure>

Die Karte des Dokumentstyps zeigt nun einen Link **Transformation Rules** und einen Link **Logs** für die Ausführungsprotokolle.

## Die Regelliste

Die Liste zeigt alle Regeln des Dokumenttyps, sortiert nach **Priorität** und danach nach Name. Das ist **nicht** die Reihenfolge, in der die Regeln laufen: Bei der Verarbeitung eines Dokuments kommt zuerst der Geltungsbereich (siehe [Wann Regeln laufen](#wann-regeln-laufen)); die Priorität entscheidet nur über die Reihenfolge innerhalb eines Geltungsbereichs.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-list-20261207-de.png" alt="Die Liste der Transformationsregeln mit Rangnummern, Geltungsbereich-Filtern, den Schaltflächen Exportieren und Importieren und dem geöffneten Zeilenmenü einer Regel"><figcaption><p>Die Regelliste: Rang, Geltungsbereich-Chips und Filter oben, Exportieren und Importieren in der Werkzeugleiste und das Zeilenmenü einer Regel.</p></figcaption></figure>

### Was eine Regelkarte zeigt

* **Rangnummer und Ziehgriff** links (siehe [Reihenfolge ändern](#reihenfolge-andern)).
* Den **Namen** der Regel und die Zusammenfassung in einem Satz, was sie tut.
* **Chips**: den Geltungsbereich (**Header**, **Table rows**, **Table column**, **Field group**, **Routing**), die Anzahl der Schritte, **once per doc** (Run only once per document), **after lookup** (Also run after master data lookup), die Quelle der Regel (siehe unten), **created via assistant/MCP** (die Regel wurde vom Einstellungsassistenten oder über die MCP-Schnittstelle erstellt, nicht im Editor) und **Log execution**, wenn die Protokollierung eingeschaltet ist.
* Wer die Regel wann geändert hat.
* Einen Schalter **Active**. Das Ausschalten einer Regel behält sie, verhindert aber, dass sie läuft. Wenn Sie eine **System default**-Regel ein- oder ausschalten, entsteht Ihre eigene Kopie davon.
* Ein Menü **⋮** mit **Customize** (System-default-Regeln), **Duplicate**, **Reset to default** (angepasste Systemregeln) und **Delete**.

Über der Liste können Sie suchen, nach Geltungsbereich (**All**, **Header**, **Table**, **Column**, **Group**, **Routing**) und nach **Active / Inactive** filtern sowie **Exportieren**, **Importieren** und **Neue Regel** verwenden.

Regeln stammen wie bei den Validation Rules aus drei Quellen, die in drei Farben mit einer Legende dargestellt werden: **System default**-Regeln, die mit DocBits ausgeliefert werden (verwenden Sie **Customize**, um eine bearbeitbare Kopie zu erhalten), **Customized** Systemregeln (**Reset to default** stellt das Original wieder her) und **Custom** Regeln, die Sie selbst erstellt haben.

### Reihenfolge ändern

Ziehen Sie eine Regelkarte am Griff an eine neue Position. DocBits speichert die neue Reihenfolge als **Priorität** der Regeln (0, 1, 2 …); Regeln mit einer niedrigeren Zahl laufen innerhalb ihres Geltungsbereichs früher. Gespeichert werden nur Regeln, deren Position sich geändert hat. Das Ziehen ist nur möglich, solange keine Suche und kein Filter aktiv ist. Verschieben Sie eine **System default**-Regel, legt DocBits zuerst Ihre eigene Kopie davon an.

Nutzen Sie die Reihenfolge bewusst, wenn zwei Regeln dasselbe Ziel schreiben (siehe unten).

### Regeln exportieren und importieren

**Exportieren** öffnet eine Auswahl, in der Sie die zu exportierenden Regeln wählen; DocBits lädt sie als eine JSON-Datei herunter (`transformation_rules_<Dokumenttyp>_<Datum>.json`). **Importieren** nimmt eine solche Datei per Drag-and-drop oder Dateiauswahl entgegen. Existiert bereits eine Regel mit demselben Key, wählen Sie, wie der Konflikt behandelt wird:

* **Skip**: Die vorhandene Regel bleibt, die importierte wird ignoriert.
* **Rename**: Die Regel wird unter einem neuen Key neben der vorhandenen importiert.

Nach dem Import zeigt eine Ergebnisliste für jede Regel, ob sie **created**, **revived**, **renamed**, **skipped** oder **failed** ist. Mit Export und Import verschieben Sie Regeln zwischen Dokumenttypen oder Umgebungen. Prüfen Sie importierte Regeln in der Live-Vorschau, bevor Sie sich auf sie verlassen.

<figure><img src="../../../../../.gitbook/assets/transformation-export-picker-20261207-de.png" alt="Die Exportauswahl der Transformationsregeln zum Auswählen der zu exportierenden Regeln"><figcaption><p>Die Exportauswahl: Wählen Sie die Regeln, die in die JSON-Datei kommen.</p></figcaption></figure>

## Eine Regel erstellen

Klicken Sie auf **Neue Regel**. Der Editor hat links drei Schritte und rechts eine **Live preview**. Oben fasst er die Regel während des Erstellens in einem Satz zusammen.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-scope-20261207-de.png" alt="Die Karten für den Geltungsbereich im Regeleditor: Kopffeld, Tabellenzeilen, Tabellenspalte, Feldgruppe und Routing"><figcaption><p>Die fünf Karten für den Geltungsbereich im Regeleditor: Header field, Table rows, Table column, Field group und Routing.</p></figcaption></figure>

### Schritt 1 — Was & wo

**Was ändert diese Regel?** — der Geltungsbereich:

| Geltungsbereich  | Änderungen                                                | Ziel                                                | Ausführung        |
| ---------------- | --------------------------------------------------------- | --------------------------------------------------- | ----------------- |
| **Header field** | ein Wert pro Dokument                                     | ein Header field, z. B. _Invoice Number_            | einmal pro Dokument |
| **Table rows**   | ganze Positionszeilen — leeren oder Zeilen hinzufügen     | eine Datentabelle, z. B. `INVOICE_TABLE`            | einmal pro Dokument |
| **Table column** | ein Wert in jeder Positionszeile                          | eine Datentabelle und eine Spalte, z. B. `INVOICE_TABLE` / `UNIT` | einmal pro Zeile |
| **Field group**  | ein Feld innerhalb einer wiederholbaren Gruppe des Layouts (Untergruppe) | eine Field group und das Feld darin; die Quelle kann ein anderes Feld derselben Gruppe sein | einmal je Kopie der Gruppe |
| **Routing**      | ein Attribut des Dokuments — derzeit die Unterorganisation | _sub-organisation_                                  | einmal pro Dokument |

Bei **Field group** wählen Sie außerdem die Gruppe unter **Field group**; die Auswahl ist leer, wenn kein Layout des Dokumenttyps eine wiederholbare Gruppe hat. Geben Sie dann den **Regelname** ein (der **Regelschlüssel** wird daraus erzeugt), wählen Sie **Target field** / **Table name** / **Target column** und optional eine **Description**. **Log execution** schreibt einen Protokolleintrag pro Anwendung — nützlich, solange Sie eine Regel abstimmen.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-field-group-20261207-de.png" alt="Schritt 1 einer Transformationsregel mit gewähltem Geltungsbereich Feldgruppe und der Auswahl Feldgruppe"><figcaption><p>Schritt 1 mit dem Geltungsbereich Feldgruppe: erst die Gruppe wählen, dann das Zielfeld darin.</p></figcaption></figure>

### Schritt 2 — Wann sie läuft

* **Always** — die Regel läuft bei jedem Dokument des Typs.
* **Only when…** — die Regel läuft nur, wenn eine Bedingung erfüllt ist, zum Beispiel _Supplier ID is HP0000278_. Bei Regeln für **Table column** kann die Bedingung die Spalten der aktuellen Zeile verwenden und wird Zeile für Zeile geprüft. Alle Felder, Operatoren und Beispiele finden Sie unter [Rule Conditions (Applies when)](../rule-conditions-applies-when.md). Eine Bedingung kann auch den Text auf dem Dokument selbst betrachten (**Document text**-Felder wie _Document Content_ und _First Page Content_, gekennzeichnet mit **Slower**) — siehe [Dokumenttext](../rule-conditions-applies-when.md#document-text-doc).

Zwei Optionen steuern, wie oft die Regel angewendet wird:

| Option                                            | Wirkung                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Run only once per document**                    | Normalerweise laufen Regeln bei jedem Speichern erneut. Ist diese Option aktiv, wird die Regel **höchstens einmal** auf ein Dokument angewendet und ist dann damit abgeschlossen. Ein Durchlauf, in dem die Bedingungen nicht passen, zählt nicht, sodass die Regel bei einem späteren Speichern noch greifen kann. Erforderlich für Schritte, die den Wert bei jedem Speichern erneut ändern würden (siehe [Idempotenz](.#run-once-und-idempotenz)), und für Regeln für Datentabellen, die die Zeilen nicht erneut aufbauen sollen. |
| **Also run after master data lookup**             | Führt die Regel in einem zusätzlichen Durchlauf aus, nachdem die Lookup-Daten (zum Beispiel Lieferantenstammdaten) gefüllt wurden, und bevor das PO matching beginnt. Verwenden Sie die Option, wenn die Regel einen Wert braucht, den ein Lookup liefert. Die Regel läuft weiterhin auch zu den üblichen Zeitpunkten. Eine Run-once-Regel mit dieser Option wird während des Durchlaufs nach der Extraktion zurückgehalten; wird der Lookup übersprungen, kann ein späterer Durchlauf sie noch anwenden.      |

### Schritt 3 — Die Pipeline

<figure><img src="../../../../../.gitbook/assets/s150-transformation-rule-pipeline-de.png" alt="Pipeline mit Eingabefeld, Verarbeitungsschritt Trimmen und Ausgabefeld"><figcaption><p>Die Regel liest den Feldwert, entfernt Leerzeichen am Anfang und Ende und schreibt das Ergebnis in das Zielfeld.</p></figcaption></figure>

* **Read from** — **das Feld (oder die Spalte) selbst** oder **ein anderes Feld**. Lesen aus einem anderen Feld erlaubt es, ein Feld aus einem anderen zu füllen, zum Beispiel die Bestellnummer aus einem Freitextfeld zu kopieren.
* **Steps** — der Wert durchläuft die Schritte **von oben nach unten**; die Ausgabe eines Schritts ist die Eingabe des nächsten. Fügen Sie Schritte mit **+ Add a step** hinzu, ändern Sie die Reihenfolge mit den Pfeilen, entfernen Sie sie mit **✕**. Jeder Schritt zeigt rechts seinen Zwischenwert für das Beispiel.
* **Write to** — das Ziel aus Schritt 1. DocBits schreibt den gespeicherten Wert und aktualisiert danach automatisch den Anzeigewert.

### Die Schritte

In den folgenden Beispielen markiert `·` ein Leerzeichen, damit führende, abschließende und wiederholte Leerzeichen sichtbar bleiben. Geben Sie in DocBits ein echtes Leerzeichen ein, nicht das Symbol `·`.

<figure><img src="../../../../../.gitbook/assets/transformation-step-menu-20261207-de.png" alt="Das Schrittmenü des Regel-Builders mit allen Schritten, nach Zweck gruppiert"><figcaption><p>Alle Schritte, nach Zweck gruppiert</p></figcaption></figure>

| Schritt            | Einstellungen                                                                             | Beispiel Eingabe → Ausgabe                                                                 |
| ------------------ | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| **Change case**    | UPPERCASE, lowercase, Title Case, Capitalise first                                        | `inv-4711` → `INV-4711`                                                                    |
| **Trim**           | side (both, left, right); Zeichen (leer = Leerraum)                                       | `··4711·` → `4711`; mit Zeichen `0` und side left: `004711` → `4711`                   |
| **Pad**            | Länge, Füllzeichen, Seite                                                                 | Länge 10, `0`, left: `4711` → `0000004711`                                                |
| **Truncate**       | maximale Länge                                                                            | 10: `ABCDEFGHIJKL` → `ABCDEFGHIJ`                                                          |
| **Affix**          | add prefix, add suffix, strip prefix, strip suffix; Text                                  | add prefix `INV-`: `4711` → `INV-4711`; strip prefix `Art.-Nr.` : `Art.-Nr. 4711` → `4711` |
| **Sanitise**       | keep only (alphanumeric, letters, digits, alphanumeric + space) oder angegebene Zeichen entfernen | keep alphanumeric: `DE 123.456.789` → `DE123456789`                                |
| **Take a slice**   | start, length oder end                                                                    | start 0, length 4: `2026-09-29` → `2026`                                                   |
| **Extract**        | Muster, Capture-Gruppe                                                                    | Muster `PO[- ]?(\d+)`, group 1: `Order PO-45001234` → `45001234`                          |
| **Find & replace** | Muster, replace with, Anzahl (0 = alle)                                                   | Muster `\s+`, replace with ein Leerzeichen: `ACME····GmbH` → `ACME·GmbH`                        |
| **Map values**     | Zuordnungen (from → to), Wert ohne Treffer (leer = Eingabe behalten), ignore case          | `STK → PCE`: `stk` → `PCE`                                                                 |
| **Reformat date**  | Ausgabemuster (`%d.%m.%Y`, `%m/%d/%Y`, `%Y-%m-%d`, `%d %b %Y`)                            | `%d.%m.%Y`: `2026-09-29` → `29.09.2026`                                                    |
| **Format number**  | Locale (de\_DE, en\_US, en\_GB, fr\_FR), min. und max. Dezimalstellen                      | de\_DE, 2 Dezimalstellen: `1234.5` → `1234,50`                                                   |
| **Fix value**      | der Wert                                                                                  | schreibt immer den Wert, unabhängig vom bisherigen Inhalt des Feldes                      |
| **Clear**          | –                                                                                         | leert das Feld                                                                             |

**Capitalise first** macht aus `hELLO wORLD` den Wert `Hello world`; **Title Case** macht daraus `Hello World`. Beide Modi schreiben die übrigen Buchstaben klein.

Regeln für **Table rows** verwenden zwei andere Schritte, die auf Zeilen statt auf Werten arbeiten:

| Schritt            | Wirkung                                                                                                                                                                                                                                                         |
| ------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Clear all rows** | löscht jede extrahierte Zeile. Zeilen, die ein späterer Schritt hinzufügt, bleiben erhalten.                                                                                                                                |
| **Add a row**      | fügt eine Zeile **nach der letzten Zeile** oder **vor der ersten Zeile** hinzu. Wählen Sie je Spalte **Value** (ein fester Wert) oder **Field** (der Wert eines Header field). Spalten, die Sie auslassen, bleiben leer. |

{% hint style="info" %}
**Reformat date** erwartet das Datum so, wie DocBits es intern speichert (`YYYY-MM-DD`). Wenden Sie den Schritt auf das Feld selbst an, nicht auf einen Text, der bereits ein formatiertes Datum enthält.
{% endhint %}

### Live preview

Die Live-Vorschau führt die Regel während des Erstellens auf einem Beispiel aus:

* **Sample input** — geben Sie einen Wert ein, wie er aus dem Dokument käme. Bei Regeln für Datentabellen geben Sie die Anzahl der extrahierten Zeilen (**Sample table**) und Werte für die Felder ein, die neue Zeilen lesen (**Row source values**).
* **Condition values** — bei Regeln mit Bedingung geben Sie die Werte der Bedingungsfelder ein. Die Vorschau zeigt **Conditions match — rule runs** oder **Conditions do not match — rule is skipped**.
* Darunter sehen Sie den Wert nach **jedem Schritt** und das endgültige Ergebnis, das geschrieben würde („invoice\_id → INV-230620-03A“ oder „unchanged“).

**Leerzeichen in Beispielwerten:** `·` steht unten für ein gewöhnliches Leerzeichen. Die Markierungen machen die Eingabe lesbar; geben Sie in **Sample input** tatsächliche Leerzeichen ein.

| Schritt                              | Beispieleingabe (Leerzeichen als `·`) | Ergebnis    |
| ------------------------------------ | ---------------------------------- | ----------- |
| Trim, beide Seiten                   | `··4711·`                          | `4711`      |
| Find & replace: `\s+` durch ein Leerzeichen | `ACME····GmbH`                     | `ACME·GmbH` |

Trim entfernt Leerraum an den Enden; Leerzeichen zwischen Wörtern werden nicht zusammengefasst. Geben Sie bei Find & replace in **Replace with** ein tatsächliches Leerzeichen ein.

Während Sie die Vorschau verwenden, wird nichts gespeichert. Klicken Sie auf **Speichern**, um die Regel zu speichern.

## Beispiele

### Rechnungsnummer eines Lieferanten bereinigen

Header field **Invoice Number** · nur wenn _Supplier ID is HP0000278_ · Trim → Change case UPPERCASE → Affix add prefix `INV-`. Beispiel `··230620-03a·` → `INV-230620-03A` (`·` = ein Leerzeichen). Siehe den Screenshot der Pipeline oben.

### Einheitencodes zuordnen

Table column **INVOICE\_TABLE / UNIT** · always · Trim → Map values `STK → PCE`, `KG → KGM`, `Std → HUR`, **Ignore case when matching** on, Wert ohne Treffer leer (Eingabe behalten).

<figure><img src="../../../../../.gitbook/assets/s150-transformation-column-value-map-de.png" alt="Schritt zur Wertezuordnung nach dem Trimmen in der Transformationsregel"><figcaption><p>Ordnen Sie den Ausgangswerten die gewünschten Zielwerte zu. Legen Sie auch fest, was bei einer fehlenden Übereinstimmung passieren soll.</p></figcaption></figure>

### Eine Summenzeile für einen über die Summe zugeordneten Lieferanten

Table rows **INVOICE\_TABLE** · nur wenn _Supplier ID is HP0000278_ · Clear all rows → Add a row with `POSITION` = value `001`, `QUANTITY` = value `1`, `NET_AMOUNT` = field _Total Net Amount_.

<figure><img src="../../../../../.gitbook/assets/s150-transformation-add-row-columns-de.png" alt="Zeilenoperation für INVOICE_TABLE mit der Zuordnung zur Spalte CUSTOMER_DISCOUNT"><figcaption><p>Wählen Sie für jede Spalte der neuen Zeile ein Feld oder einen Festwert. Nicht zugeordnete Spalten bleiben leer.</p></figcaption></figure>

Die Reihenfolge ist wichtig: **Clear all rows** muss **vor** **Add a row** stehen. Der Editor warnt Sie, wenn das nicht der Fall ist („Clear all rows runs after Add a row …“), und er warnt auch, wenn einem Schritt **Add a row** kein **Clear all rows** vorausgeht, weil die Regel dann bei jedem Speichern eine weitere Kopie der Zeile anhängen würde. Kombinieren Sie diese Regel mit einer PO-matching-Regel für die Zuordnung über die Summe, die für Dokumente mit einer Position aktiv ist.

### Bestellung aus dem Feld für die Rechnungsnummer füllen

Header field **Purchase Order** · nur wenn _Purchase Order is empty_ · **Read from** _Invoice Number_ → Trim → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-po-from-invoice-number.png" alt="The rule builder for the rule that fills Purchase Order from Invoice Number, with the live preview"><figcaption><p>Die Regel und ihre Live-Vorschau: Aus <code>po-4711</code> wird <code>PO-4711</code> in <code>purchase_order</code>. Beispielregel mit einem Beispielwert.</p></figcaption></figure>

Manche Lieferanten drucken die Bestellnummer dort, wo die Extraktion die Rechnungsnummer erwartet. Dann enthält **Invoice Number** die PO-Nummer und **Purchase Order** ist leer, und der PO-Matcher findet nichts zum Zuordnen. Diese Regel kopiert den Wert, bevor die Zuordnung beginnt. Ein Dokument mit genau diesem Problem kann beim Speichern mit der Regel von _not matched_ zu _fully matched_ wechseln. Die Regel läuft nur, solange **Purchase Order** leer ist, und überschreibt daher nie eine korrekt extrahierte Nummer.

### Artikelnummern für das PO matching vergleichbar machen

Table column **INVOICE\_TABLE / ITEM\_NUMBER** · always · Affix: strip prefix `Art.-Nr.` → Sanitise: keep alphanumeric → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-item-number-compare.png" alt="The rule builder for the item number rule with the live preview"><figcaption><p>Die Live-Vorschau zeigt jeden Schritt: Aus <code>Art.-Nr. ab-12/3</code> wird <code>AB123</code></p></figcaption></figure>

Wenn die Rechnung `Art.-Nr. ab-12/3` schreibt und die Bestellung `AB123` enthält, passen die Positionen nicht zusammen. Die Regel bringt den Rechnungswert in die Form der Bestellung. Prüfen Sie, welche Form Ihre Bestellungen verwenden, und passen Sie die Schritte an.

### Weitere Beispiele

| Ziel                                              | Geltungsbereich                                   | Bedingung                                 | Schritte                                                |
| ------------------------------------------------ | ------------------------------------------------ | ----------------------------------------- | ------------------------------------------------------- |
| Leerzeichen und Punkte aus der USt-IdNr. entfernen | Header _Supplier Tax ID_                         | always                                    | Sanitise: keep alphanumeric                             |
| Artikelpräfix entfernen                          | Column _ITEM\_NUMBER_                            | always                                    | Affix: strip prefix `Art.-Nr.`                          |
| 10-stellige Lieferantennummern                   | Header _Supplier ID_                             | always                                    | Trim → Pad Länge 10 mit `0`, left                     |
| PO-Nummer aus einem Referenztext entnehmen       | Header _Purchase Order_, aus einem anderen Feld lesen | nur wenn _Purchase Order is empty_   | Extract `PO[- ]?(\d+)`, group 1                         |
| Für einen Lieferanten immer eine Währung verwenden | Header _Currency_                                | nur wenn _Supplier ID is 10040_          | Fix value `CHF`                                         |
| Einen falsch extrahierten Wert entfernen         | Header _Discount Term_                           | nur wenn _Supplier ID is 20723_          | Clear                                                   |
| Preisbasis pro Einheit                           | Column _UNIT\_PRICE\_PER_                        | nur wenn _row.UNIT\_PRICE\_PER is empty_ | Fix value `1`                                           |
| Lieferanten einer Unterorganisation zuordnen    | Routing                                          | _Supplier ID is one of_ `10040, 10041`    | eine feste Unterorganisation zuweisen                   |
| Führende Nullen aus der PO-Nummer entfernen      | Header _Purchase Order_                          | always                                    | Trim Zeichen `0`, side left                          |
| Nur die Ziffern der PO-Nummer behalten           | Header _Purchase Order_                          | always                                    | Sanitise: keep digits only (`PO-45001234` → `45001234`) |
| Eine zu lange PO-Referenz kürzen                 | Header _Purchase Order_                          | nur wenn _Supplier ID is 20723_          | Auf 10 Zeichen kürzen                                   |
| Das von Ihrem ERP erwartete Präfix an die PO-Nummer anhängen | Header _Purchase Order_                | nur wenn _Supplier ID is 10040_          | Affix: add prefix `4500`                                |
| Beträge so schreiben, wie Ihr ERP sie liest      | Header _Total Amount_                            | always                                    | Format number, locale `de_DE`, 2 Dezimalstellen         |
| Leerzeichen innerhalb von Artikelnummern entfernen | Column _ITEM\_NUMBER_                          | always                                    | Sanitise: die Zeichen entfernen (Leerzeichen)           |
| Artikelnummern in Großbuchstaben verwenden       | Column _ITEM\_NUMBER_                            | always                                    | Change case UPPERCASE                                   |
| Bestellungen eines Werks an eine Unterorganisation senden | Routing                                | _Purchase Order starts with_ `4500`       | eine feste Unterorganisation zuweisen                   |

## Routing-Regeln (Unterorganisation)

Eine Regel vom Typ **Routing** ändert kein Feld. Sie prägt dem Dokument ein Attribut auf, wenn ihre Bedingungen passen — derzeit die **sub-organisation**. Wählen Sie **Assign a fixed sub-organisation** und nehmen Sie den Eintrag aus der Liste, oder **Map from a field**, um Werte eines extrahierten Felds auf Unterorganisationen abzubilden. Das Dokument gehört danach zu dieser Unterorganisation, mit deren Benutzern, Berechtigungen und Einstellungen. Ein Wert, der keine gültige Unterorganisation ist, wird nie geschrieben.

## Wann Regeln laufen

* **Während der Verarbeitung**, nach der Extraktion, mit einem zusätzlichen Durchlauf nach dem Stammdaten-Lookup für Regeln, bei denen **Also run after master data lookup** eingeschaltet ist. Eine Run-once-Regel mit dieser Option wird während des Durchlaufs nach der Extraktion zurückgehalten; wird der Lookup übersprungen, kann ein späterer Durchlauf sie noch anwenden. Die relative Reihenfolge von Skripten hängt von ihrem Auslöser ab.
* Bei **jedem Speichern** des Dokuments, bei dem sich die extrahierten Daten geändert haben. Regeln ohne **Run only once per document** werden jedes Mal erneut angewendet.
* Innerhalb eines Durchlaufs laufen die Regeln in dieser Reihenfolge: **Header**- und **Field group**-Regeln zusammen (nach Priorität) → **Routing** → **Table rows** → **Table column**. Eine Spaltenregel gilt daher auch für Zeilen, die eine Regel für Datentabellen gerade hinzugefügt hat. Innerhalb eines Geltungsbereichs laufen die Regeln nach Priorität, dann nach Rule key. Die Reihenfolge der Liste auf der Einstellungsseite (Priorität über alle Geltungsbereiche) ist daher nicht die Ausführungsreihenfolge über Geltungsbereiche hinweg.

### Wenn mehrere Regeln dasselbe Ziel schreiben

DocBits hält nicht bei der ersten passenden Regel an. **Jede Regel, deren Bedingung zutrifft, läuft**, nacheinander, und jede schreibt ihr Ziel. Schreiben zwei Regeln dasselbe Feld, überschreibt die später laufende das Ergebnis der früheren. Bevorzugen Sie eine Regel je Ziel oder legen Sie die Priorität (Drag-and-drop) so fest, dass die Regel, die gewinnen soll, zuletzt läuft.

### Fehler

* Kann die Bedingung einer Regel nicht ausgewertet werden, gilt die Regel als **nicht zutreffend** und wird übersprungen; der Fehler wird in die Protokolle geschrieben.
* Braucht ein regulärer Ausdruck in einem Schritt **Extract** oder **Find & replace** zu lange, bricht DocBits ihn ab und lässt den Wert **unverändert**.

### Run once und Idempotenz

Die meisten Schritte liefern dasselbe Ergebnis, wenn sie auf ihre eigene Ausgabe angewendet werden — einen bereits getrimmten Wert trimmen, `PCE` erneut zuordnen, ein bereits vorhandenes Präfix hinzufügen. Solche Regeln können bedenkenlos bei jedem Speichern laufen.

Der aktuelle Editor behandelt **Take a slice**, **Extract** und **Find & replace** als positionsabhängige Schritte und verlangt **Read from another field**, damit ihre Eingabe vom Ziel getrennt bleibt. **Run only once per document** hebt diese Einschränkung nicht auf. Wenn Sie ein Präfix bedingt ersetzen müssen, verwenden Sie die [beiden Affix-Schritte im PO-Präfix-Beispiel](correct-po-number-ocr-error.md).

## Transformationsregeln und PO matching

Regeln laufen **vor** dem PO matching und können daher genau das vorbereiten, was der Matcher liest:

| Der Matcher liest                       | Eine Regel kann                                                                            | Beispiel                                                                                                           |
| --------------------------------------- | ------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Die Bestellnummer im Header | sie aus einem anderen Feld kopieren, aus einem Text extrahieren, Präfixe und führende Nullen entfernen | [Bestellung aus dem Feld für die Rechnungsnummer füllen](.#bestellung-aus-dem-feld-fur-die-rechnungsnummer-fullen) |
| Die Artikelnummern der Positionen           | Präfixe entfernen, Sonderzeichen entfernen, Groß-/Kleinschreibung vereinheitlichen                             | [Artikelnummern vergleichbar machen](.#artikelnummern-fur-das-po-matching-vergleichbar-machen)                       |
| Die Einheitencodes                          | die Codes des Lieferanten auf Ihre Codes abbilden                                                     | [Einheitencodes zuordnen](.#einheitencodes-zuordnen)                                                                               |
| Die Anzahl der Positionen                     | die Positionen zu einer Summenzeile zusammenfassen                                                | [Eine Summenzeile](.#eine-summenzeile-fur-einen-uber-die-summe-zugeordneten-lieferanten)                                           |

Regeln für Datentabellen und Spaltenregeln ändern, was der PO-Matcher sieht:

* Eine Regel für Datentabellen, die Positionen **neu aufbaut** (zum Beispiel alle Zeilen leeren und eine Summenzeile hinzufügen), behält eine bestehende Bestellzuordnung, solange sie **dieselben Positionen erneut** erzeugt — Werte werden inhaltlich verglichen, `1.0` und `1.00` sind also dieselbe Position. Die Positionen behalten ihre Identität, und die Zuordnung übersteht jedes Speichern.
* Wenn eine Regel **zugeordnete Positionen ersetzt oder entfernt**, kann die Zuordnung nicht erhalten bleiben. Das Dokument hält dann fest, welche Regel sie verworfen hat, der Bildschirm Purchase Order Matching zeigt dies als Grund (_The PO match could not be saved: the transformation rule "…" rebuilt the table_) und Administratoren erhalten einen Link zur Regel. Die **Zuordnungshistorie** des Dokuments zeigt vor der ersten Matching-Stufe einen Schritt _Transformation rules_ mit den Regeln, die gelaufen sind.
* Die Anzahl der Positionen nach den Regeln ist das, was die [Aktivierungsbedingungen](../more-settings/purchase-order/purchase-order-matching-rules.md#aktivierungsbedingungen) der Matching-Regeln zählen. Eine Regel, die eine Rechnung auf **eine** Position zusammenfasst, ist nur zusammen mit einer Regel sinnvoll, die über die Summe zuordnet und für Dokumente mit einer Position aktiv ist (`[[count(table_lines)]] >= 1`).

## Logs

Mit eingeschaltetem **Log execution** wird jede Anwendung der Regel in **Document Types → (document type) → Logs** geschrieben, mit dem Ergebnis (applied, no change, skipped), dem Dokument und — bei übersprungenen Regeln — dem Bedingungs-Trace, der erklärt, warum. Siehe [Regelausführungsprotokolle](../rule-execution-logs.md) und [Die Bedingungsspur in den Protokollen lesen](../rule-conditions-applies-when.md#die-bedingungsspur-in-den-protokollen-lesen).

## Bewährte Vorgehensweisen

* **Ein Zweck pro Regel.** „Rechnungsnummer bereinigen“ und „Einheitencodes zuordnen“ sind zwei Regeln, nicht eine.
* **Erstellen Sie mit der Live-Vorschau** und verwenden Sie echte Werte aus Dokumenten, auch ungewöhnliche (Leerzeichen, Kleinschreibung, Präfixe).
* **Beschränken Sie lieferantenspezifische Regeln mit einer Bedingung**, statt sie auf alles anzuwenden.
* **Bevorzugen Sie idempotente Schritte.** Verwenden Sie run once nur, wo Sie es brauchen.
* **Beobachten Sie die Bestellzuordnung** nach dem Hinzufügen von Regeln für Datentabellen; prüfen Sie die Zuordnungshistorie einiger Dokumente.
* **Schalten Sie Log execution aus**, sobald die Regel funktioniert.

## Fehlerbehebung

| Symptom                                                                 | Was zu prüfen ist                                                                                                                                                                                                                    |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Die Regel hat nichts geändert                                        | Ist sie aktiv, und ist die Funktion für den Dokumenttyp eingeschaltet? Ist die Bedingung für dieses Dokument erfüllt (exakter Wert, einschließlich Leerzeichen und Groß-/Kleinschreibung)? Wurde eine Regel mit **run once** bereits auf das Dokument angewendet? Prüfen Sie den Trace im Protokoll. |
| Der Wert ändert sich bei jedem Speichern erneut                                   | Prüfen Sie die Schritte und ihre Bedingungen. Positionsabhängige Schritte erfordern im aktuellen Editor ein separates Quellfeld; Run only once hebt diese Einschränkung nicht auf.                                                                |
| Eine Datentabelle bekommt bei jedem Speichern eine Zeile mehr                                 | Ein Schritt **Add a row** ohne vorausgehendes **Clear all rows**. Fügen Sie zuerst den Clear-Schritt hinzu, oder schalten Sie run once ein.                                                                                         |
| Die Bestellzuordnung geht nach dem Speichern verloren                           | Eine Regel für Datentabellen hat die zugeordneten Positionen ersetzt. Der Grund am Dokument nennt die Regel; sorgen Sie dafür, dass die Regel dieselben Positionen erzeugt, oder stellen Sie sie auf run once.                   |
| Eine Matching-Regel läuft nach der Transformation nie                     | Die Regel hat die Anzahl der Positionen geändert; passen Sie die Aktivierungsbedingung der Matching-Regel an.                                                                                                                                          |
| Die Regel braucht einen Wert aus den Lieferantenstammdaten, er bleibt aber leer | Schalten Sie **Also run after master data lookup** ein.                                                                                                                                                                         |
| Ein Feld hat einen anderen Wert, als die Regel schreiben sollte | Eine andere Regel schreibt dasselbe Ziel später. Prüfen Sie die Reihenfolge in der Liste (Rangnummer) und die Ausführungsreihenfolge nach Geltungsbereich; die spätere Regel gewinnt. |
| Ein Datum wird nicht umformatiert                                               | Reformat date erwartet `YYYY-MM-DD` als Eingabe.                                                                                                                                                                                         |

## Verwandte Themen

* [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) — Bedingungen im Detail
* [Custom Validation Rules](../custom-validation-rules.md) — die transformierten Werte prüfen
* [Layout Selection Rules](../layout-manager/layout-selection-rules.md) — das Layout wählen, das ein Dokument verwendet
* [Purchase Order Matching Rules](../more-settings/purchase-order/purchase-order-matching-rules.md)

## Ausführliche praktische Schulung

[Transformationsregeln: Praxisbeispiele](complete-practical-guide.md) sammelt getestete Eingaben und Ergebnisse je Schritt, Gegenbeispiele, die Grenzen der Vorschau und neun kurze Video-Tutorials.
