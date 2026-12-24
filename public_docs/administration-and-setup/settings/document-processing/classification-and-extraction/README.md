# Klassifizierung und Extraktion

## Übersicht

**Classification and Extraction** steuert, wie DocBits erkennt, welche Art von Dokument eingegangen ist (Klassifizierung), und wie es die Werte und Tabellen daraus liest (Extraktion). Administratoren nutzen es, um Aufteilung, Tabellenextraktion, Betragsvergleich und die automatische Zuweisung des Dokumenttyps für die gesamte Organisation abzustimmen. Änderungen wirken auf Dokumente, die danach verarbeitet werden.

In diesen Einstellungen können Sie:

* steuern, wie hochgeladene Dokumente **aufgeteilt** werden und wie viele Seiten verarbeitet werden
* die **Betragsformatierung** für den Betragsvergleich konfigurieren
* die **Tabellenextraktion** einrichten, einschließlich des je Lieferant verwendeten KI-Modells
* die Verarbeitung nicht unterstützter **ZUGFeRD**-Dateien ein- oder ausschalten
* **Klassifizierungsregeln** definieren, die automatisch einen Dokumenttyp zuweisen
* die **AI Models** und ihre trainierten Labels prüfen

Die Seite hat **General** und **Classification Rules**, dazu **AI Models**, wenn das Modul für Modelle und Labels für Ihre Organisation aktiviert ist. Eigene Klassifizierungsmodelle und Labels unter **AI Models** sind vom Selektor der Extraktionsstufe unter **General → Extraction** getrennt.

| Tab | Inhalt |
|---|---|
| General | Document Splitting, Document Processing, Amount Formatting, Table Extraction, Electronic Document |
| Classification Rules | Regex-Regeln, die Dokumente anhand des Quellnamens klassifizieren |
| AI Models | Individuell trainierte Modelle mit ihren Labels, Dokumenttypen und Prioritäten |

## Zugriff auf die Einstellungen für Klassifizierung und Extraktion

Gehen Sie zu **Settings** → **Document Processing** → **Classification and Extraction**.

## Welche Einstellung wirkt an welchem Prozessschritt?

<figure><img src="../../../../.gitbook/assets/process-extraction-de-20261028.png" alt="Ablauf von der Datei bis zu den erkannten Daten: Eingabe, Dokumenttyp, extrahierte Werte und Ergebnis"><figcaption><p>Klassifizierung und Extraktion an den einzelnen Prozessschritten. Die Grafik ist schematisch; maßgeblich sind die aktiven Einstellungen Ihrer Organisation.</p></figcaption></figure>

Klassifizierung beantwortet die Frage **„Was für ein Dokument ist das?“**. Extraktion beantwortet **„Welche Werte enthält es?“**. Die Einstellungen dieser Seite wirken an unterschiedlichen Stellen der Verarbeitung und sollten nicht als ein einzelner KI-Schalter verstanden werden.

1. **Eingabe vorbereiten:** Bei PDFs kann vorhandener Text oder OCR verwendet werden; unterstützte elektronische Dokumente können strukturierte Werte liefern. Eine aktivierte Aufteilung kann ein eingehendes Dokument anhand der konfigurierten Barcode- oder QR-Kriterien trennen.
2. **Dokumenttyp bestimmen:** Klassifizierungsregeln und Modelle ordnen Dokumente einem Typ und bei Bedarf einem Untertyp zu. Diese Zuordnung ist von der späteren Feld- und Tabellenextraktion zu unterscheiden.
3. **Werte extrahieren:** Tabellen können je nach Konfiguration und geltenden gespeicherten Regeln unterschiedliche Wege nehmen. Kopffelder haben eigene Quellenkennzeichen. Das gewählte KI-Modell allein erklärt daher nicht jede Zeile oder jeden Feldwert.
4. **Ergebnis nachvollziehen:** Prüfen Sie im Validierungsbildschirm, welcher Tabellen-Tab die Zeilen enthält und welches Quellenkennzeichen ein Kopffeld trägt. Fehlt ein Verarbeitungsschritt, lesen Sie die Dokumentprotokolle, bevor Sie Einstellungen ändern.

### Regelpfad und KI-Pfad unterscheiden

Passende gespeicherte Tabellenregeln können die Tabellenextraktion für die betreffende Vorlage oder den betreffenden Lieferanten bestimmen. Ohne passende Regeln kann der KI-Pfad verwendet werden, wenn die KI-Tabellenextraktion aktiviert ist. Einzelne Spalten können eigene KI-Optionen haben. Ein Kopffeld, das von der KI gefüllt wurde, bedeutet nicht, dass auch die Tabelle per KI extrahiert wurde; Kopffelder und Tabellen werden getrennt entschieden.

Die Diagnoseanleitung [Welcher Extraktionspfad wurde verwendet?](../../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) erklärt Tabs, Quellenkennzeichen und Protokolle. Die Seite [KI-Modell](ai-model.md) erläutert den Organisationsstandard und vorlagenbezogene Überschreibungen.

<figure><img src="../../../../.gitbook/assets/settings-classification-20261208-de.png" alt="Klassifizierung und Extraktion mit den Reitern Allgemein, Klassifizierungsregeln und AI-Modelle sowie den Bereichen Aufteilung und Verarbeitung von Dokumenten"><figcaption><p>Unter Allgemein finden Sie die Einstellungen für die Aufteilung und Verarbeitung. Die beiden anderen Reiter verwalten Klassifizierungsregeln und KI-Modelle.</p></figcaption></figure>

## General

{% hint style="warning" %}
Die Einstellungen hier gelten für die gesamte Organisation und für Dokumente, die danach verarbeitet werden. Starten Sie ein Dokument neu, um es mit einer geänderten Einstellung erneut zu extrahieren.
{% endhint %}

Der Tab **General** fasst Einstellungen in aufklappbaren Abschnitten zusammen. Die meisten Steuerelemente speichern, sobald sich ihr Wert ändert. Ein geändertes, nicht leeres **Barcode Pattern** verwendet seine Aktion zur Validierung bzw. **Save**, und eine Änderung der Version der Tabellenextraktion erfordert eine Bestätigung. Prüfen Sie Organisation und beabsichtigtes Verhalten, bevor Sie ein Steuerelement bearbeiten.

### Dokumentenaufteilung

**Split** entscheidet, ob ein hochgeladenes Dokument in mehrere Dokumente aufgeteilt wird, wenn auf einer seiner Seiten ein Barcode erscheint. Das Dropdown bietet:

* **Do not split uploaded documents** – die Standardeinstellung; das Dokument wird als eine Datei verarbeitet.
* **Split by Barcode/QR-Code** – das Dokument wird an jedem erkannten Barcode geteilt.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-document-splitting-en-20261030.png" alt="Document Splitting mit Aufteilung nach Barcode und QR-Code, gewählten Barcode-Typen und dem unkenntlich gemachten Feld Barcode Pattern"><figcaption><p><em>Abbildung · Englisch</em> — Prüfen Sie die Aufteilungsmethode und die Barcode-Typen, bevor Sie sie ändern.</p></figcaption></figure>
<!-- English source image: dbdc-193-document-splitting-en-20261030.png -->

Ist **Split by Barcode/QR-Code** gewählt, erscheinen zwei weitere Felder:

* **Barcode Type** – ein oder mehrere zu erkennende Barcode-Typen, zum Beispiel *CODE-128* oder *QR-CODE*.
* **Barcode Pattern** – ein Regex, dem der Barcode-Wert entsprechen muss, bevor die Aufteilung ausgelöst wird. Lassen Sie das Feld leer, um bei jedem Barcode der gewählten Typen zu teilen. Das Muster wird vor dem Speichern validiert; ein ungültiger Ausdruck wird sofort gemeldet.

Nach einer erfolgreichen Aufteilung wird das Ausgangsdokument gelöscht, und die Seiten laufen als eigenständige Dokumente weiter, die denselben Batch teilen.

<figure><img src="../../../../.gitbook/assets/anatomy-barcode-split.svg" alt="Isometrische Darstellung von acht Blättern in einer Ablage, über denen ein Scanner den Barcode auf Blatt 6 liest. Trennkarten stehen vor Blatt 3 und Blatt 6 und teilen die Blätter in drei Dokumente, und ein Gummiband umschließt die gesamte Ablage."><figcaption><p>Prüfen Sie die Aufteilungsmethode und die Barcode-Typen, bevor Sie sie ändern.</p></figcaption></figure>

### Dokumentverarbeitung

**Pages to process** begrenzt, wie viele Seiten pro Dokument per OCR erkannt, klassifiziert und extrahiert werden.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-document-processing-en-20261030.png" alt="Document Processing mit Pages to process auf 10 und dem Hinweis, dass spätere Seiten gespeichert und schreibgeschützt bleiben"><figcaption><p><em>Abbildung · Englisch</em> — Dieses Beispiel hat ein Limit von 10 verarbeiteten Seiten. Das Feld erklärt, dass leer oder 0 alle Seiten bedeutet; der angezeigte Wert wurde nicht geändert.</p></figcaption></figure>
<!-- English source image: dbdc-193-document-processing-en-20261030.png -->

* Leer oder **0** bedeutet, dass alle Seiten verarbeitet werden.
* Eine Zahl *N* begrenzt OCR, Klassifizierung und Extraktion auf die ersten *N* Seiten. Das vollständige Dokument wird weiterhin gespeichert, angezeigt und exportiert; Seiten jenseits des Limits werden schreibgeschützt angezeigt.

### Betragsformatierung

Zwei Schalter steuern, wie Beträge gegen Stammdaten und Bestellungen verglichen werden.

<figure><img src="../../../../.gitbook/assets/settings-classification-amount-20261208-de.png" alt="Betragsformatierung mit den Schaltern Rundung beim Betragsvergleich zulassen und Genaue Übereinstimmung für Betragsvergleich erforderlich"><figcaption><p>Hier legen Sie fest, ob DocBits beim Betragsvergleich runden darf oder exakt vergleichen soll.</p></figcaption></figure>

| Allow Rounding | Require Exact Match | Zulässige Differenz beim Betragsvergleich |
| --- | --- | --- |
| aus | aus | ±0,05 (Standardverhalten) |
| ein | aus | ±0,5 |
| aus | ein | keine, Beträge müssen exakt übereinstimmen |

Nur einer der beiden Schalter kann gleichzeitig aktiv sein; das Einschalten des einen schaltet den anderen aus. Wählen Sie den exakten Abgleich nur, wenn Ihre Stammdaten und Bestellungen dieselben Beträge auf den Cent genau enthalten.

### Tabellenextraktion

{% hint style="info" %}
**Voraussetzungen für eine funktionierende Tabellenextraktion**

* Der Dokumenttyp hat **table columns** (Settings → Document Processing → Document Types → [Table Columns](../../global-settings/document-types/table-columns/README.md)). Ohne Spalten gibt es nichts, in das extrahiert werden könnte.
* **Table Extraction** oder **AI Table Extraction** ist unten für die gesamte Organisation eingeschaltet.
* Das Dokument hat lesbaren Text: OCR wurde ausgeführt, oder für digital erzeugte PDFs wird E-Text verwendet ([OCR Settings](../ocr-settings.md)).
* Training und abweichende KI-Modelle gelten **pro Layout**, nicht pro Lieferantenname. Eine trainierte Tabelle gilt für alle Dokumente, die DocBits diesem Layout zuordnet. Meist stammen sie von einem Lieferanten, können aber auch von einem anderen Lieferanten mit sehr ähnlichem Layout kommen.
{% endhint %}

Sie können Tabellen aus Dokumenten extrahieren, indem Sie entweder **Table Extraction** oder **AI Table Extraction** einschalten. Eine trainierte Tabelle (ob KI-basiert oder manuell) ist immer mit einem erkannten Layout verknüpft.

<figure><img src="../../../../.gitbook/assets/settings-classification-table-20261208-de.png" alt="Abschnitt Extraktion mit den Schaltern Tabelle Extraktion und AI-Tabellen-Extraktion"><figcaption><p>Die beiden Schalter aktivieren die regelbasierte beziehungsweise die KI-gestützte Tabellenextraktion. Die Einstellung für Vision wird darunter angezeigt.</p></figcaption></figure>

**Table Extraction:** Aktiviert die regelbasierte Tabellenextraktion. Tabellen werden pro Layout im Validierungsbildschirm trainiert (*Go to table extraction view*).\
Mehr zum Training erfahren Sie [hier](../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).

**AI Table Extraction:** Nutzt KI, um die Tabelle jedes Lieferanten ohne Training zu extrahieren. Sind die Ergebnisse für ein Layout nicht genau genug, trainieren Sie die Tabelle an einem Dokument mit diesem Layout; die gespeicherten Regeln haben dann für dieses Layout Vorrang vor der KI.

**Use Table Extraction Vision (AI):** Wählen Sie die Eingabe für die KI-Tabellenextraktion aus einem Dropdown mit vier Modi. Das ist eine Modusauswahl und kein eigener Ein-/Aus-Schalter. Ein Wechsel des gewählten Modus speichert die Einstellung sofort:

* **Off (text only)** – Es wird nur OCR-Text verwendet.
* **Images only** – Es wird nur das Seitenbild gelesen.
* **Hybrid (text and images)** – Textlayer und Seitenbild werden in derselben Anfrage kombiniert.
* **Auto (decided per document)** – DocBits wählt für jedes Dokument Texteingabe oder Hybrid.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-3-four-vision-options-en-20261031.png" alt="Aktuelles englisches Vision-Dropdown mit Off (text only), Images only, Hybrid (text and images) und Auto (decided per document)"><figcaption><p><em>Abbildung · Englisch</em> — Die vier Eingabemodi.</p></figcaption></figure>
<!-- English source image: dbdc-3-four-vision-options-en-20261031.png -->

**Use Structured Extraction (AI):** Der Schalter setzt den Organisationsstandard für strukturierte Ausgabe. Welche Spalten angefordert werden, hängt von der dreistufigen Use AI-Auswahl ab; auch Vorlagenüberschreibungen und Lieferantentraining wirken mit. Lesen Sie die vollständige [Anleitung zu Konfiguration, Vorschau und Beispiel](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md) für Structured Output für Tabellen.

<figure><img src="../../../../.gitbook/assets/structured-output-settings-de-20261104.png" alt="Aktuelle Extraktionssteuerelemente. Structured Output ist in dieser vorhandenen Konfiguration ausgeschaltet, daher wird keine Schema-Vorschau angezeigt."><figcaption><p>Aktuelle Extraktionssteuerelemente. Structured Output ist in dieser vorhandenen Konfiguration ausgeschaltet, daher wird keine Schema-Vorschau angezeigt.</p></figcaption></figure>

**Table Extraction for Costing Element:** Wenn aktiviert, kann DocBits Kostenelemente aus Tabellen auf Positionsebene extrahieren und entsprechend klassifizieren.\
Eine ausführliche Erklärung finden Sie [hier](table-extraction-for-costing-element.md).

**Auto Extract Tax Code:** Wenn aktiviert, füllt das System das Feld **Tax Code** im Validierungsbildschirm automatisch aus, sofern ein Steuercode-Feld konfiguriert ist.\
Weitere Informationen zu dieser Einstellung finden Sie [hier](auto-extract-tax-code.md).

**Save extraction rules (Admin only):** Nur Administratoren können im Tabellentraining auf *Save Rules* klicken. Schalten Sie die Einstellung ein, wenn Benutzer immer wieder Regeln speichern, die die Extraktion eines Lieferanten beeinträchtigen.

**Extract hidden fields:** Felder, die in den Feldeinstellungen als ausgeblendet markiert sind, werden ebenfalls extrahiert. Nutzen Sie das, wenn ein Wert für eine Regel oder einen Export benötigt wird, aber nicht im Validierungsbildschirm angezeigt werden soll.

**AI Model:** Legt das Organisationsmodell für Feld- und Tabellenextraktion fest. Das Menü bietet Full, Fast, Nexus, Nexus Flash, Auto und Auto Nexus. Prüfen Sie Verfügbarkeit, Qualität, Laufzeit und Kosten mit repräsentativen Dokumenten. Eine Stufe ist nicht für jedes Dokument die genaueste oder schnellste. Vorlagenbezogene Überschreibungen können die Organisationseinstellung ersetzen. Die Tabelle unter dem Selektor zeigt:

* welche **Lieferanten** welches KI-Modell verwenden
* ob sie strukturierte Extraktion (KI) und E-Text verwenden
* Optionen, um einen Eintrag zu löschen und den Lieferanten damit auf den Standard zurückzusetzen

Diese Einstellung wird [hier](ai-model.md) ausführlich erklärt.

#### Warum sieht die Tabelle pro Lieferant anders aus?

Die Tabellenverarbeitung hängt von gespeicherten Regeln und Einstellungen im jeweiligen Lieferanten- oder Vorlagenkontext ab:

* **Gespeicherte Regeln** (Tabellentraining): Position der Tabelle und Zuordnung ihrer Spalten im Layout dieses Lieferanten.
* **KI-Tabellen-Tags und Formatierungsregeln**: Hinweise, die der Benutzer für die KI-Tabelle dieses Layouts gespeichert hat.
* **Vorlagenbezogenes KI-Modell:** Die im Validierungsbildschirm getroffene Auswahl wird je Organisation und aktueller Extraktionsvorlage gespeichert. Sie ändert nicht automatisch jede Vorlage desselben Lieferanten. Ohne Überschreibung gilt die anwendbare Organisationseinstellung.

Lieferant A mit gespeicherten Regeln zeigt daher im Tab *Extracted table* des Validierungsbildschirms eine deterministische Tabelle, während Lieferant B ohne Regeln die *AI Extracted table* erhält. Damit Lieferant B sich wie A verhält, trainieren Sie die Tabelle von B einmal. Um einen Lieferanten zurückzusetzen, löschen Sie seine Regeln im Validierungsbildschirm oder setzen Sie seine Trainingsdaten in der Tabelle AI Model zurück. Das setzt voraus, dass DocBits A und B verschiedenen Layouts zuordnet: Teilen sich beide ein Layout, teilen sie sich auch die gespeicherten Regeln, und das Löschen der Regeln betrifft beide.

<a id="preference-keys"></a>

#### Preference-Schlüssel

Jeder Schalter in diesem Abschnitt wird als Organisations-Preference gespeichert. Verwenden Sie den Schlüssel, wenn Sie den Wert über die API (`/preferences/set_preference`), ein Skript oder über das DocBits MCP (`get_preference` / `set_preference`) setzen.

| Einstellung (UI-Bezeichnung) | Preference-Schlüssel | Werte | Standard | Geltungsbereich |
|---|---|---|---|---|
| Split | `SPLIT_DOCUMENT_ON_BARCODE` | `true` / `false` | `false` | Organisation |
| Barcode Type | `SPLIT_DOCUMENT_BARCODE_TYPE` | Liste von Barcode-Typnamen | leer | Organisation |
| Barcode Pattern | `SPLIT_DOCUMENT_BARCODE_PATTERN` | Regex-Zeichenfolge | leer | Organisation |
| Pages to process | `RESTRICT_TO_PAGES` | Zahl; leer oder `0` = alle Seiten | `150` (siehe Hinweise) | Organisation |
| Allow Rounding During Amount Comparison | `AMOUNTS_ROUNDING` | `true` / `false` | `false` | Organisation |
| Require Exact Match for Amount Comparison | `AMOUNTS_NO_ROUNDING` | `true` / `false` | `false` | Organisation |
| Table Extraction | `TABLE_EXTRACTION_SETTING` | `true` / `false` | `false` | Organisation |
| AI Table extraction | `USE_AI_TABLE_EXTRACTION` | `true` / `false` | `false` | Organisation |
| Use Table Extraction Vision (AI) | `TABLE_EXTRACTION_VISION_MODE` | `off`, `vision`, `hybrid`, `auto`; ohne Wert entscheidet die alte Preference über den Modus | leer, ergibt `off` (siehe Hinweise) | Organisation |
| Use Table Extraction Vision (AI) – alter Schalter | `TABLE_EXTRACTION_USE_VISION` | `true` / `false`; bedeutet effektiv `vision` | `false` | Organisation |
| Use Structured Extraction (AI) | `USE_STRUCTURED_EXTRACTION` | `true` / `false` | Vorgabe der Umgebung (siehe Hinweise) | Organisation; pro Layout überschreibbar |
| Table extraction for costing element | `CHARGES_TABLE_EXTRACTION` | `true` / `false` | `false` | Organisation |
| Auto extract tax code | `AUTO_EXTRACT_TAX_CODE` | `true` / `false` | `false` | Organisation |
| Save extraction rules (Admin only) | `ONLY_ADMIN_CAN_SAVE_RULES` | `true` / `false` | `false` | Organisation |
| Extract hidden fields | `EXTRACT_HIDDEN_FIELDS` | `true` / `false` | `true` | Organisation |
| AI Model | `AI_MODEL` | Name der Stufe: Full, Fast, Nexus, Nexus Flash, Auto, Auto Nexus (wird über die Auswahl AI Model gesetzt; die gespeicherten technischen Werte verwaltet DocBits) | Vorgabe der Umgebung (siehe Hinweise) | Organisation; pro Layout überschreibbar |
| Table extraction version (Bestätigungsdialog) | `TBL_EXT_VERSION` | Versionszeichenfolge | – | Organisation |
| OCR Settings → Use AI data for tables if available | `USE_AI_DATA_FOR_TABLE` | `true` / `false` | `true` | Organisation |
| OCR Settings → Use E-Text if available | `USE_ETEXT_IF_AVAILABLE` | `true` / `false` | `true` | Organisation; pro Layout überschreibbar |

Hinweise:

* Boolesche Preferences werden als Zeichenfolgen `true` / `false` gespeichert. Ein nicht gesetzter Schlüssel verwendet den Standard dieser Einstellung; in der Oberfläche erscheint **Extract hidden fields** als eingeschaltet, solange der Schlüssel nicht gesetzt ist. Gehen Sie nicht davon aus, dass jeder fehlende Schlüssel false bedeutet. Bei den meisten dieser Schlüssel wandelt DocBits `1` oder `0` in `true` / `false` um. Das geschieht nicht bei jedem Schlüssel: `USE_STRUCTURED_EXTRACTION`, `EXTRACT_HIDDEN_FIELDS` und `CHARGES_TABLE_EXTRACTION` zum Beispiel werden genau so gespeichert, wie Sie sie senden. Senden Sie immer `true` oder `false`.
* `RESTRICT_TO_PAGES`: Solange Ihre Organisation keinen eigenen Wert gespeichert hat, gilt der Standard von `150` Seiten. Ein gespeicherter leerer Wert oder `0` bedeutet alle Seiten.
* `AI_MODEL` und `USE_STRUCTURED_EXTRACTION` haben keinen festen Standardwert: Solange Ihre Organisation keinen eigenen Wert gespeichert hat, gilt die Vorgabe Ihrer DocBits-Umgebung. Die Einstellungsseite zeigt den wirksamen Wert. Bei einem neuen Layout ohne gespeicherte Tabellenregeln kann DocBits die strukturierte Extraktion automatisch einschalten und das für das Layout speichern, siehe [Structured Output für Tabellen](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Ein nicht gesetztes `TABLE_EXTRACTION_VISION_MODE` wird aus dem alten Schalter `TABLE_EXTRACTION_USE_VISION` aufgelöst: `true` ergibt `vision`, alles andere `off`.
* Das Ändern eines Schlüssels wirkt für Dokumente, die danach verarbeitet werden. Starten Sie ein Dokument neu, um es mit der neuen Einstellung erneut zu extrahieren.
* `AI_MODEL`, `USE_STRUCTURED_EXTRACTION` und `USE_ETEXT_IF_AVAILABLE` lassen sich für ein einzelnes Layout überschreiben: Ein Administrator öffnet ein Dokument mit diesem Layout im Validierungsbildschirm und ändert die Einstellung unter **Mehr Optionen**. Die Überschreibung hat dann Vorrang vor der Organisations-Preference, und das Dokument startet neu. Siehe [Lieferantenspezifisches KI-Modell](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md) und [Structured Output für Tabellen](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Über das [DocBits MCP](../../../../advanced-functions-and-tools/docbits-mcp/README.md) liest `get_preference` einen Schlüssel und `set_preference` schreibt ihn. Zum Schreiben sind Administratorrechte der Organisation nötig.

### Elektronisches Dokument

**Process Unsupported ZUGFeRD PDF:** Wenn aktiviert, werden nicht unterstützte **ZUGFeRD**-Versionen als Standard-PDFs verarbeitet, und das eingebettete XML wird ignoriert.

Die Liste der unterstützten **ZUGFeRD**-Versionen finden Sie [hier](../../global-settings/document-types/edi/zugferd/README.md).

<figure><img src="../../../../.gitbook/assets/settings-classification-e-doc-20261208-de.png" alt="Abschnitt Elektronisches Dokument mit dem Schalter Nicht unterstützte ZUGFeRD PDF verarbeiten"><figcaption><p>Der Schalter steuert, ob DocBits auch nicht unterstützte ZUGFeRD-PDFs verarbeitet.</p></figcaption></figure>

## Klassifizierungsregeln

Der Tab **Classification Rules** listet die Regeln, die während der Verarbeitung automatisch einen Dokumenttyp zuweisen. Jede Regel gleicht ein **Regex-Muster** mit dem Quellnamen des Dokuments ab und setzt bei einem Treffer den Dokumenttyp und optional einen Unterdokumenttyp.

Wechseln Sie zum Tab, indem Sie oben auf der Seite auf **Classification Rules** klicken.

<figure><img src="../../../../.gitbook/assets/settings-classification-rules-20261208-de.png" alt="Reiter Klassifizierungsregeln mit Spaltensuche, der Schaltfläche Hinzufügen und den Spalten Typ, Muster, Dokumenttyp, Unterdokumenttyp, Unterorganisation und Aktionen"><figcaption><p>Durchsuchen Sie die Regeltabelle nach Spalten oder öffnen Sie über Hinzufügen das Formular für eine neue Regel.</p></figcaption></figure>

Die Tabelle hat eine Zeile pro Regel mit diesen Spalten:

* **Type** – wo das Muster angewendet wird. Es gibt zwei Typen: **Barcode** und **E-Mail**.
* **Pattern** – der für die Regel gespeicherte Regex.
* **Document Type** – der Dokumenttyp, der zugewiesen wird, wenn das Muster passt.
* **Sub Document Type** – der Unterdokumenttyp, der zugewiesen wird, wenn das Muster passt.
* **Sub Organization** – die Unterorganisation, auf die die Regel beschränkt ist. Leer bedeutet, dass die Regel für alle Unterorganisationen gilt.
* **Actions** – das Zeilenmenü mit *Edit* und *Delete*.

Das Suchfeld über der Tabelle filtert alle Spalten, einschließlich der Anzeigelabels der Dropdown-Spalten.

### Neue Klassifizierungsregel hinzufügen

1.  Klicken Sie über der Tabelle auf **Add**.

    <figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-rule-add-en-20261030.png" alt="Leerer Dialog Configure classification Rule mit Pattern, Show help, Type, Organisation, Dokumenttyp, Cancel und Save"><figcaption><p><em>Abbildung · Englisch</em> — Add öffnet dieses leere Regelformular.</p></figcaption></figure>
    <!-- English source image: dbdc-193-rule-add-en-20261030.png -->
2. Füllen Sie die Felder aus:
   * **Pattern** (erforderlich) – der Regex, nach dem die Regel sucht.
   * **Type** (erforderlich) – **Barcode** oder **E-Mail**. Das entscheidet, gegen welchen Quellnamen das Muster abgeglichen wird.
   * **Sub Organization** *(optional)* – beschränkt die Regel auf eine Unterorganisation.
   * **Document Type** – der Dokumenttyp, der zugewiesen wird, wenn das Muster passt.
   * **Sub Document Type** *(optional)* – ein spezifischerer Typ; die Liste hängt vom gewählten Dokumenttyp ab. Ein Wechsel des Dokumenttyps leert den Unterdokumenttyp.
3.  Klicken Sie auf **Save**.

Der Dialog validiert das Muster vor dem Speichern. Ein Muster, das bereits eine andere Regel verwendet, wird mit *Pattern already exists* abgelehnt; ein leeres Muster wird mit der Meldung zum Pflichtfeld abgelehnt.

#### Musterhilfe

Der Schalter **Show help** unter dem Musterfeld öffnet eine Inline-Referenz mit den Quellnamen-Formaten, gegen die das Muster abgeglichen wird:

* **O365** – `Shared Email + Folder › Shared Email › Folder › Email › Id`
* **Gmail** – `Email + Folder › Folder › Email › Id`

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-193-rule-pattern-help-en-20261030.png" alt="Musterhilfe mit den Quellnamen-Formaten für O365 und Gmail, Beispielen für reguläre Ausdrücke und Hinweisen zum Abgleich"><figcaption><p><em>Abbildung · Englisch</em> — Add öffnet dieses leere Regelformular.</p></figcaption></figure>
<!-- English source image: dbdc-193-rule-pattern-help-en-20261030.png -->

Beispiele im Panel:

* `.*@acme\.de.*` – jede Quelle aus diesem Postfach
* `^ap@acme\.de:.*` – ein bestimmtes Postfach, jeder Ordner

Tipp: Verankern Sie mit `^` / `$` für exakte Treffer, maskieren Sie Punkte als `\.`, und verwenden Sie `:` als Feldtrenner. Der erste Satz von Feldern, der im Quellnamen vorhanden ist, gewinnt.

Wenn Sie den Typ **E-Mail** verwenden, wird das Muster gegen die Postfach- und Ordnernamen der importierten Mail abgeglichen, nicht gegen den Dokumentinhalt.

### Klassifizierungsregel bearbeiten

1.  Klicken Sie in der Spalte **Actions** der Regel, die Sie ändern möchten, auf die drei Punkte.
2.  Wählen Sie **Edit**. Der Dialog öffnet sich mit den aktuellen Werten der Regel.
3. Nehmen Sie Ihre Änderungen an Muster, Typ, Unterorganisation, Dokumenttyp oder Unterdokumenttyp vor.
4.  Klicken Sie auf **Save**.

Es gilt dieselbe Validierung wie beim Hinzufügen einer Regel: Das Muster darf nicht leer sein und darf das Muster einer anderen Regel nicht duplizieren.

### Klassifizierungsregel löschen

1. Klicken Sie in der Spalte **Actions** auf die drei Punkte.
2. Wählen Sie **Delete**.

Die Regel wird sofort aus der Liste entfernt. Das Löschen einer Regel ändert keine Dokumente, die bereits mit ihr klassifiziert wurden.

## KI-Modelle

Der Tab **AI Models** zeigt die individuell trainierten Modelle, die für die Dokumentklassifizierung verfügbar sind, und ihre Labels. Er erscheint nur, wenn das Modul für Modelle und Labels für Ihre Organisation aktiviert ist.

<figure><img src="../../../../.gitbook/assets/settings-classification-models-20261208-de.png" alt="Reiter AI-Modelle mit dem leeren Zustand Kein Datensatz gefunden"><figcaption><p>Der Reiter AI-Modelle zeigt die Klassifizierungsmodelle der Organisation. Gibt es keine Einträge, zeigt DocBits Kein Datensatz gefunden.</p></figcaption></figure>

Ist für die Organisation kein eigenes Modell verfügbar, zeigt der Tab *No Record Found!*.

### Modelle

Jedes Modell ist ein aufklappbarer Eintrag mit:

* dem **Modellnamen** und einem Badge **Default** an dem Modell, das verwendet wird, wenn nichts anderes zutrifft.
* der Anzahl der für dieses Modell trainierten **Labels**.
* pro Modell, nach dem Aufklappen: **Type**, **First page only** und **Version**.

Unter diesen Angaben werden die Labels des Modells aufgelistet.

### Labels

Labels sind das, was das Modell lernt. Jedes Label ordnet ein Muster, das das Modell erkennt, einem Dokumenttyp zu.

* **Name** – der Name des Labels.
* **Next model** – ein Modell, das die Ausgabe dieses Labels weiterverarbeitet.
* **DOC TYPE** – der Dokumenttyp, der durch das Label zugewiesen wird.
* **Sub Document Type** – ein spezifischerer Typ für das Label.
* **Priority** – die Reihenfolge, in der die Labels ausgewertet werden; niedrigere Zahlen zuerst.

Das Suchfeld über der Label-Tabelle filtert die Labels des ausgewählten Modells.

### Ein Label bearbeiten

Klicken Sie in einer Label-Zeile auf das Stiftsymbol, um den Bearbeitungsdialog zu öffnen. Er bietet **Next model** und **Document Type**; setzen Sie eines davon, denn der Dialog verlangt entweder ein nächstes Modell oder einen Dokumenttyp. Klicken Sie auf **Save**, um die Änderung anzuwenden.

## Verwandte Seiten

* [AI Table](../../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Structured Output für Tabellen](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)
* [AI Model](ai-model.md) – die sechs Extraktionsstufen und wie ein Lieferant sein eigenes Modell erhält
* [Auto Extract Tax Code](auto-extract-tax-code.md)
* [Table Extraction for Costing Element](table-extraction-for-costing-element.md)
* [OCR Settings](../ocr-settings.md)
