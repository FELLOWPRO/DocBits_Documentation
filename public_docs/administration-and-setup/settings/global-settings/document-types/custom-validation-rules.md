# Benutzerdefinierte Validierungsregeln

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/custom-validation-rules/v1/de.mp4" %}

## Überblick

Mit benutzerdefinierten Validierungsregeln kann ein Administrator **eigene Prüfungen** für die Daten definieren, die DocBits aus einem Dokument extrahiert — ohne ein Skript zu schreiben und ohne auf eine Produktänderung zu warten.

Eine Regel beantwortet drei Fragen:

1. **Wo** wird das Problem angezeigt? An einem Kopffeld oder an einer Zelle einer Tabellenzeile.
2. **Wann** gilt die Regel? Immer oder nur für Dokumente (oder Zeilen), die eine Bedingung erfüllen — siehe [Rule Conditions (Applies when)](rule-conditions-applies-when.md).
3. **Was** muss zutreffen? Ein Feld muss gefüllt sein, einem Format entsprechen, in einem Bereich liegen, in einer Liste vorkommen, sich korrekt mit einem anderen Feld vergleichen lassen oder sich aufsummieren.

Schlägt die Prüfung fehl, markiert DocBits das Feld oder die Zelle auf dem **Validierungsbildschirm** und zeigt Ihre Meldung an — genau wie bei einer integrierten Prüfung. Bei der Schwere **Error** kann das Dokument nicht validiert werden, bis das Problem behoben ist. Bei **Warning** wird das Dokument ebenfalls angehalten, der Benutzer kann es jedoch aufheben, indem er die Meldung am Feld bestätigt, ohne den Wert zu ändern — siehe [Eine Warnung auf dem Validierungsbildschirm bestätigen](custom-validation-rules.md#eine-warnung-auf-dem-validierungsbildschirm-bestatigen).

Regeln werden pro **Dokumenttyp** definiert und laufen für jedes Dokument dieses Typs: während der Verarbeitung und bei jedem Speichern des Dokuments.

Jeder, der die Einstellungen öffnen kann, kann die Regeln lesen und testen. Zum Erstellen, Bearbeiten, Aktivieren, Importieren und Löschen von Regeln ist ein **Organisationsadministrator** erforderlich; andere Benutzer erhalten die Fehlermeldung „Organisationsadministrator erforderlich“.

### Probleme, die sie lösen

| Geschäftliche Anforderung                                         | Ohne benutzerdefinierte Regeln         | Mit einer benutzerdefinierten Regel                                                                                    |
| ------------------------------------------------------------ | -------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Deutsche Rechnungen über 250 EUR müssen die Steuernummer des Lieferanten zeigen | ein Skript, oder Benutzer müssen daran denken | **Required** für Supplier Tax ID, _applies when_ Herkunft DE ist und der Gesamtbetrag größer als 250 ist |
| Die Rechnungsnummern eines Lieferanten sehen immer aus wie `INV-123456`   | Tippfehler gelangen ins ERP                    | **Pattern** `^INV-\d{6}$` für Invoice Number bei diesem Lieferanten                                     |
| Jede Artikelzeile braucht eine Menge größer als null               | Zeilen mit Menge 0 werden exportiert     | **Range** (Minimum 0.01) für die Spalte Quantity                                                   |
| Das Fälligkeitsdatum darf nicht vor dem Rechnungsdatum liegen             | falsche Zahlläufe                     | **Compare fields**: Due Date am oder nach Invoice Date                                             |
| Die Zeilen müssen sich zum Nettobetrag aufsummieren                      | nur die feste integrierte Prüfung          | **Formula** `sum(row.NET_AMOUNT) == header.total_net_amount` mit eigener Toleranz              |
| Nur Währungen, die Ihr ERP kennt, sind erlaubt                   | Exportfehler im ERP               | **List of Values** für Currency                                                                    |
| Ungewöhnliche Werte kennzeichnen, ohne eine Korrektur zu erzwingen             | ein Skript, oder Benutzer müssen daran denken | jede Regel mit der Schwere **Warning** — der Benutzer bestätigt den Wert mit **Acknowledge**         |

## Benutzerdefinierte Validierungsregeln aktivieren

Benutzerdefinierte Validierungsregeln werden **pro Dokumenttyp** eingeschaltet. Es gibt keinen organisationsweiten Schalter.

1. Gehen Sie zu **Settings → Document Processing → Document Types**.
2. Klicken Sie auf der Karte des Dokumenttyps auf das Symbol **settings** (Zahnrad).
3. Öffnen Sie den Abschnitt **Custom Validation Rules** und schalten Sie den Schalter ein.
4. Klicken Sie auf **Manage validation rules**, um die Regelliste zu öffnen.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207-de.png" alt="Zusätzliche Einstellungen eines Dokumenttyps mit Schaltern für Layouts, Validierungsregeln und Transformationsregeln"><figcaption><p>Aktivieren Sie die benutzerdefinierten Validierungsregeln für den Dokumenttyp. Über „Validierungsregeln verwalten“ öffnen Sie die Regelliste.</p></figcaption></figure>

Ab sofort zeigt die Karte des Dokumenttyps auch einen Link **Validation Rules** und einen Link **Logs** für die Ausführungsprotokolle.

<figure><img src="../../../../.gitbook/assets/doc-types-rules-links.png" alt="The document type card with the Validation Rules link"><figcaption><p>Die Links auf der Dokumenttyp-Karte</p></figcaption></figure>

{% hint style="warning" %}
**Der Schalter ändert, wie die Betragsprüfungen laufen.** Solange benutzerdefinierte Validierungsregeln für einen Dokumenttyp aktiviert sind, werden die Betragsprüfungen von Regeln übernommen: Die Summenprüfung („Gesamtbetrag = Nettobetrag + Steuerbetrag“) kommt als **aktive System-Standardregel** (`totals_sum_check_us` / `totals_sum_check_eu`) zurück, Sie müssen sie also nicht neu anlegen. Die Prüfungen für Zeilenbetrag und Rabatt (`line_total_math*`) sind System-Standardregeln, die standardmäßig **inaktiv** sind; aktivieren Sie die passende, wenn Sie sich auf sie verlassen. Siehe [Katalog der System-Standardregeln](custom-validation-rules.md#katalog-der-system-standardregeln). Alle übrigen Feldvalidierungen (Pflichtfelder, Formate, Stammdaten) laufen weiterhin.
{% endhint %}

## Die Regelliste

**Document Types → (document type) → Validation Rules** listet jede Regel des Dokumenttyps auf.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207.png" alt="The Custom Validation Rules list with the Field group level filter, the Import and Export buttons and the open row menu of a rule"><figcaption><p>Die Regelliste: Filter nach Ebene und Status, Import und Export in der Werkzeugleiste und das Zeilenmenü mit Edit, Duplicate, Export und Delete.</p></figcaption></figure>

Jede Karte zeigt den Namen und die Beschreibung der Regel sowie die Badges für ihre **Ebene** (Header / Line / Table / Field group), **Schwere** (Error / Warning), das **Feld**, an dem der Fehler hängt, und ihre **Quelle**. Mit dem Schalter rechts aktivieren oder deaktivieren Sie eine Regel, mit dem Menü **⋮** bearbeiten, duplizieren, exportieren oder löschen Sie sie. Filtern Sie die Liste nach Ebene (**All / Header / Line / Table / Field group**) und Status (**All / Active / Inactive**) oder durchsuchen Sie sie. Jede Karte zeigt außerdem, wer die Regel zuletzt geändert hat und wann. Der Schalter wird sofort gespeichert.

Die Werkzeugleiste hat die Schaltflächen **Import** und **Export**. Export schreibt die Regeln des Dokumenttyps in eine Datei; Import liest eine solche Datei in denselben oder einen anderen Dokumenttyp oder eine andere Organisation ein. Das Menü **⋮** einer Regel bietet außerdem **Export** für diese einzelne Regel. Prüfen Sie importierte Regeln mit **Test rule**, bevor Sie sich auf sie verlassen.

### System default, Customized und Custom rules

| Quelle             | Was es ist                                                           | Was Sie tun können                                                                                                                                                                                                 |
| ------------------ | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **System default** | Eine Regel, die mit DocBits für alle Organisationen ausgeliefert wird.                   | Sie kann nicht direkt bearbeitet werden — der Builder zeigt „This is a system default rule and cannot be edited.“ Klicken Sie auf **Customize**, um eine eigene bearbeitbare Kopie zu erstellen, oder schalten Sie sie aus, um sie für Ihre Organisation zu deaktivieren. |
| **Customized**     | Eine System-Standardregel, die Ihre Organisation geändert oder ausgeschaltet hat. | Bearbeiten Sie sie wie Ihre eigene Regel. **Reset to Default** löscht Ihre Kopie und stellt das Original wieder her.                                                                                                                |
| **Custom**         | Eine Regel, die Ihre Organisation erstellt hat.                                    | Edit, **Duplicate**, **Delete**.                                                                                                                                                                                |

Änderungen an System-Standardregeln wirken sich nie auf andere Organisationen aus.

### Katalog der System-Standardregeln

DocBits liefert diese System-Standardregeln für den Dokumenttyp Invoice (mehrere gibt es auch für andere Dokumenttypen wie Gutschriften). Schalten Sie die ein, die Sie brauchen; Active bedeutet, dass die Regel ohne Ihr Zutun läuft.

| Regelschlüssel | Prüft | Standardzustand |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Gesamtbetrag = Nettobetrag + Steuerbetrag (Toleranz 0.05 / 0.10; bei elektronischen Dokumenten übersprungen) | **Active** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Zeilensumme = Menge × Stückpreis, mit den Rabattvarianten | Inactive |
| `lines_sum_matches_net` | Die Zeilen ergeben zusammen den Nettobetrag (Warning) | Inactive |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | Format der deutschen USt-IdNr., SEPA-IBAN-Format, zulässige deutsche Steuersätze | Inactive |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Plausibilität von Datumsangaben | Inactive |
| `line_quantity_positive` | Menge in Zeilen größer als null | Inactive |

## Eine Regel erstellen

Klicken Sie auf **New rule**. Der Builder hat drei Schritte. **Test rule** und **Save** befinden sich oben rechts. **Save** speichert die Regel und aktiviert sie sofort; schalten Sie sie in der Liste aus, wenn sie noch nicht laufen soll.

### Schritt 1 — Name & Geltungsbereich

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207-de.png" alt="Auswahl der Regelebene im ersten Schritt für eine neue Kopffeldregel"><figcaption><p>Wählen Sie unter „Name und Geltungsbereich“ die passende Ebene. Sie bestimmt, welche Werte die Regel prüfen kann und wo Fehler erscheinen.</p></figcaption></figure>

| Einstellung                            | Was sie bewirkt                                                                                                                                                                      |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Rule level**                     | Worauf die Regel schaut und wo der Fehler angezeigt wird — siehe [Regelebenen](custom-validation-rules.md#regelebenen).                                                                  |
| **Severity**                       | **Error** markiert das Feld als ungültig und blockiert die Validierung, bis der Wert korrigiert ist. **Warning** hält das Dokument ebenfalls an, der Benutzer kann es jedoch mit **Acknowledge** auf dem Validierungsbildschirm aufheben, ohne den Wert zu ändern. |
| **Rule Name**                      | Wird in der Liste, in den Protokollen und für Administratoren angezeigt. Lassen Sie ihn die Regel beschreiben („Steuernummer des Lieferanten für deutsche Rechnungen erforderlich“).                                                 |
| **Rule key**                       | Ein technischer Schlüssel, der aus dem Namen erzeugt wird. Er bleibt gleich, wenn Sie die Regel später umbenennen. Klicken Sie auf den Stift, um vor dem ersten Speichern einen eigenen Schlüssel zu wählen; danach ist er fest. |
| **Description**                    | Optionale Erläuterung für andere Administratoren.                                                                                                                                    |
| **Table name**                     | _Nur Table line._ Die Tabelle, deren Zeilen geprüft werden, zum Beispiel `INVOICE_TABLE`.                                                                                                 |
| **Attach error to field / column** | Das Feld (bei Tabellenzeilen die Spalte), das den Fehler auf dem Validierungsbildschirm anzeigt.                                                                                        |
| **Log execution**                  | Schreibt pro Auswertung einen Protokolleintrag, einschließlich der Begründung, warum die Regel galt oder nicht. Siehe [Rule Execution Logs](rule-execution-logs.md).                                                          |

#### Regelebenen

| Ebene            | Läuft                                            | Fehler wird angezeigt an           | Kann lesen                                                                         | Typische Regel                                         |
| ---------------- | ----------------------------------------------- | --------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------- |
| **Header field** | einmal pro Dokument                               | einem Kopffeld              | `header.*`, `doc.*`                                                              | „Die Steuernummer des Lieferanten ist für deutsche Rechnungen erforderlich“    |
| **Table line**   | einmal für jede Zeile der ausgewählten Tabelle        | der Zelle der fehlerhaften Zeile | `row.*` (die aktuelle Zeile), `header.*`, `doc.*`                                   | „Die Menge muss größer als null sein“                 |
| **Whole table**  | einmal pro Dokument, über alle Zeilen zusammen | einem Kopffeld              | Summen über die Zeilen (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | „Die Zeilennettobeträge müssen sich zum Nettobetrag aufsummieren“ |
| **Field group**  | einmal für jede Instanz einer Feldgruppe       | die Feldgruppen-Instanz    | die Felder der Gruppe (`group.*`), `header.*`, `doc.*`                         | eine Prüfung, die für jede Instanz einer wiederholten Feldgruppe gilt |

**Whole table**-Regeln bieten nur die Prüfung **Formula**; die anderen Prüfungen sind auf dieser Ebene nicht verfügbar. Bei einer **Field group**-Regel zeigt Schritt 1 eine Auswahl **Field group** (die Regel wird mit dem Badge *Field group · name* aufgelistet).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207-de.png" alt="Auswahl einer Feldgruppe und Zuordnung des Fehlers zu einem Feld"><figcaption><p>Eine Feldgruppenregel prüft jede Wiederholung der Gruppe. Ohne wiederholbare Gruppe im Layout bleibt die Auswahl leer.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207-de.png" alt="Regel für eine Tabellenzeile mit Auswahl der Tabelle und Fehlerspalte"><figcaption><p>Legen Sie fest, welche Tabelle die Regel prüft und in welcher Spalte der Fehler erscheinen soll.</p></figcaption></figure>

### Schritt 2 — Applies when

Legen Sie fest, ob die Regel für jedes Dokument oder nur für einige gilt. Lassen Sie es leer, um jedes Dokument zu prüfen. Andernfalls fügen Sie Bedingungszeilen hinzu — zum Beispiel „Document Origin is Deutsch“ und „Total Amount greater than 250“ — und kombinieren Sie diese mit **All** / **ANY** und verschachtelten Gruppen.

<figure><img src="../../../../.gitbook/assets/applies-when-nested-example.png" alt="An Applies when condition"><figcaption><p>Die Prüfung läuft nur für deutsche Dokumente über 250 mit EUR oder ohne Währung</p></figcaption></figure>

Bei Table line-Regeln kann die Bedingung auch die Spalten der aktuellen Zeile verwenden und wird **Zeile für Zeile** ausgewertet: Zeilen, die nicht zutreffen, werden einfach nicht geprüft.

<figure><img src="../../../../.gitbook/assets/applies-when-row-condition-de.png" alt="Zeilenbedingung für eine nicht leere Artikelnummer im Feld ITEM_NUMBER"><figcaption><p>Die Prüfung gilt nur für Zeilen mit einer Artikelnummer. Der Operator „is not empty“ schließt leere Felder aus.</p></figcaption></figure>

Bedingungen werden ausführlich — jedes Feld, jeder Operator und jede Vergleichsregel, mit vielen Beispielen — auf [Rule Conditions (Applies when)](rule-conditions-applies-when.md) erklärt. Eine Bedingung am Kopf oder an der ganzen Tabelle kann auch den Text auf dem Dokument selbst prüfen (**Document text**-Felder wie _Document Content_ und _First Page Content_, markiert als **Slower**) — siehe [Dokumenttext](rule-conditions-applies-when.md#document-text-doc).

### Schritt 3 — Prüfung: Was muss zutreffen

Wählen Sie eine Prüfung. Die Einstellungen unter den Karten ändern sich je nach gewählter Prüfung.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207-de.png" alt="Sieben Prüfarten im dritten Schritt mit der ausgewählten Option Erforderlich"><figcaption><p>„Erforderlich“ prüft, ob das Zielfeld einen Wert enthält. Weitere Einstellungen sind dafür nicht nötig.</p></figcaption></figure>

#### Required — Feld muss einen Wert haben

Schlägt fehl, wenn das Feld leer ist (fehlt oder enthält nur Leerzeichen). Keine weiteren Einstellungen.

Verwenden Sie sie zusammen mit **Applies when**, um ein Feld **bedingt** erforderlich zu machen. Ein Feld, das immer gefüllt sein muss, konfigurieren Sie besser als Pflichtfeld in den Feldeinstellungen.

> _Supplier Tax ID ist erforderlich_ — gilt, wenn _Document Origin_ _Deutsch_ ist und _Total Amount_ größer als _250_ ist.

#### Formula — Beträge müssen sich aufsummieren

Ein arithmetischer Vergleich. Der Ausdruck enthält genau **einen** Vergleich (`==`, `!=`, `>`, `>=`, `<`, `<=`); beide Seiten können `+ - * /`, Zahlen, Klammern und Feldverweise verwenden.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207-de.png" alt="Formelprüfung für die gesamte Tabelle mit Toleranz und Platzhaltern in der Fehlermeldung"><figcaption><p>Vergleichen Sie die Summe der Zeilen mit dem Kopfwert. Die Toleranz legt fest, welche Abweichung die Regel zulässt.</p></figcaption></figure>

* Klicken Sie auf die Chips unter dem Ausdruck, um Funktionen und Feldpräfixe einzufügen: `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. Während Sie einen Feldnamen tippen, öffnet sich eine Liste passender Felder.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` arbeiten über alle Zeilen und sind nur auf der Ebene **Whole table** verfügbar. `count()` zählt die Zeilen, in denen die Spalte gefüllt ist.
* `default(header.discount, 0)` verwendet `0`, wenn das Feld leer ist; `coalesce(header.a, header.b, 0)` verwendet den ersten gefüllten Wert.
* **Tolerance**: Bei `==` und `!=` gelten Abweichungen bis zu diesem Betrag als gleich. Verwenden Sie `0.01` oder `0.05`, um Rundungsdifferenzen aufzufangen. Bei `<`, `>`, `<=` und `>=` hat sie keine Wirkung.
* Leere oder nicht lesbare Beträge zählen als `0`. Eine Division durch null überspringt die Regel, anstatt einen Fehler zu melden.
* In der Fehlermeldung wird `{actual}` durch das Ergebnis der linken Seite und `{expected}` durch das Ergebnis der rechten Seite ersetzt.

Beispiele:

| Zweck                                    | Ebene        | Ausdruck                                                                 | Toleranz |
| ------------------------------------------ | ------------ | -------------------------------------------------------------------------- | --------- |
| Kopfsummen sind konsistent               | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01      |
| Zeilen ergeben den Nettobetrag             | Whole table  | `sum(row.NET_AMOUNT) == header.total_net_amount`                           | 0.05      |
| Zeilenbetrag = Menge × Stückpreis        | Table line   | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`                          | 0.01      |
| Steuer nicht höher als 19 % des Nettobetrags | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19`                | –         |
| Mindestens eine Zeile                          | Whole table  | `count(row.ITEM_NUMBER) >= 1`                                              | 0         |

#### Pattern — einem Format / regulärem Ausdruck entsprechen

Der Wert muss einem **regulären Ausdruck** entsprechen. Der Ausdruck durchsucht den Wert; verankern Sie ihn daher mit `^` (Anfang) und `$` (Ende), wenn der gesamte Wert passen muss. Aktivieren Sie **Case-insensitive match**, wenn die Groß-/Kleinschreibung keine Rolle spielt.

| Format                                             | Regulärer Ausdruck               |
| -------------------------------------------------- | -------------------------------- |
| `INV-` gefolgt von sechs Ziffern                      | `^INV-\d{6}$`                    |
| Deutsche USt-IdNr.                                      | `^DE\d{9}$`                      |
| Bestellung, die mit 45 beginnt und 10 Ziffern lang ist | `^45\d{8}$`                      |
| Nur Ziffern                                        | `^\d+$`                          |
| IBAN (grobe Prüfung)                                 | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

#### Range — zwischen Minimum und Maximum

Der Wert muss eine Zahl zwischen **Minimum** und **Maximum** sein (beide eingeschlossen). Füllen Sie eines oder beide aus. Ein Wert, der keine Zahl ist, schlägt fehl. Formatierte Beträge wie `1.234,56` werden verstanden.

Die Grenzen selbst werden als einfache Zahlen eingegeben: ein optionales Vorzeichen und Ziffern, wobei ein Komma als Dezimaltrennzeichen akzeptiert wird (`0,5`). Tausendertrennzeichen, Exponenten und Wörter werden beim Speichern abgelehnt, mit dem Hinweis, dass die Grenze keine Zahl ist. Tragen Sie mindestens eine Grenze ein, denn ein Bereich ohne Minimum und Maximum wird nicht gespeichert, und halten Sie das Minimum gleich oder unter dem Maximum.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207-de.png" alt="Bereichsprüfung der Spalte QUANTITY mit einer Untergrenze von 0,01"><figcaption><p>Die Regel prüft jede Zeile. Eine Menge unter 0,01 löst einen Fehler in der Mengenspalte aus.</p></figcaption></figure>

#### Compare fields — z. B. Fälligkeitsdatum ≥ Rechnungsdatum

Vergleicht den Wert eines Feldes mit einem anderen Feld, mit **heute** oder mit einem festen Wert, mithilfe von _equal to_, _not equal to_, _greater than_, _less than_, _on or after (≥)_ oder _on or before (≤)_. Zahlen werden als Zahlen und Datumsangaben als Datumsangaben verglichen.

* Due Date **on or after (≥)** Invoice Date
* Invoice Date **on or before (≤)** heute — keine Rechnungen mit Datum in der Zukunft
* Discount **less than** 100

#### Allowed values — aus einer festen Liste

Der Wert muss einer der Werte sein, die Sie eingeben, **ein Wert pro Zeile**. Optional ohne Beachtung der Groß-/Kleinschreibung. Geeignet für kurze, stabile Listen (`EUR`, `CHF`, `USD`).

#### List of Values — aus einer benannten LOV

Wie _Allowed values_, aber die Werte stammen aus einer gemeinsamen **List of Values**, die unter **Settings › List of Values** verwaltet wird. Wählen Sie die Liste aus, anstatt sie neu einzutippen; wenn sich die Liste ändert, verwendet die Regel die neuen Werte (nach einer kurzen Verzögerung durch Caching). Es zählen nur die Werte der Listeneinträge, nicht ihre Bezeichnungen.

{% hint style="info" %}
Mit Ausnahme von **Required** **besteht jede Prüfung, wenn der Wert leer ist**. Eine Pattern-Regel für die Purchase Order beanstandet keine Rechnungen ohne Bestellnummer. Wenn auch ein leerer Wert ein Problem ist, fügen Sie eine Required-Regel hinzu, oder beschränken Sie die Regel mit _Applies when … is not empty_.
{% endhint %}

#### Fehlermeldung und Fehlercode

* **Error message shown to the processing user** — der Text auf dem Validierungsbildschirm. Sagen Sie, was falsch ist **und** was zu tun ist: „Die Steuernummer des Lieferanten fehlt. Deutsche Rechnungen über 250 EUR müssen sie zeigen.“
* **Error code** — ein kurzer technischer Code, zum Beispiel `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. Er erscheint in Exporten und Protokollen und ermöglicht Ihnen, Fehler zu gruppieren.

#### Wenn ein Speichern ein Feld überspringt

Eine Validierungsregel braucht eine Position auf der Dokumentseite. Trägt ein Feld einen Wert, hat aber keine Position auf der Seite, kann keine Regel daran gehängt werden — und das Speichern meldet dann keinen einfachen Erfolg: DocBits nennt jedes übersprungene Feld und sagt, dass die Regel für es nicht gespeichert wurde.

Geben Sie dem Feld eine Position in der Vorlage oder im Mapping und speichern Sie die Regel dann erneut.

## Test rule

Klicken Sie auf **Test rule**, um die aktuelle Version der Regel — gespeichert oder nicht — an einem Dokument auszuführen. Geben Sie eine **Document ID** ein oder wechseln Sie zu **By Document JSON** und fügen Sie extrahierte Daten ein. **Nothing is saved**, und das Dokument wird nicht verändert.

Das Ergebnis ist eines von drei Resultaten:

| Ergebnis                              | Bedeutung                                                                                                              |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------- |
| **Rule failed — error raised**       | Die Bedingung traf zu und die Prüfung schlug fehl. Die Meldung wird genau so angezeigt, wie der Benutzer sie sehen würde.                   |
| **Rule passed**                      | Die Bedingung traf zu und die Prüfung bestand. Table line-Regeln zeigen das Ergebnis pro Zeile („4 of 4 checked rows passed“). |
| **Rule skipped — scope not matched** | Die Bedingung _Applies when_ war für dieses Dokument falsch, daher wurde nichts geprüft und kein Fehler ausgelöst.            |

<figure><img src="../../../../.gitbook/assets/validation-rule-test-failed-20261207.png" alt="Test rule dialog showing Rule failed with the configured error message"><figcaption><p>Das Testdokument hat keine Bestellnummer: Die Regel schlägt fehl und zeigt die konfigurierte Meldung.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped-20261207.png" alt="Test rule dialog showing Rule skipped, scope not matched"><figcaption><p>Die Bedingung Applies when trifft auf das Testdokument nicht zu, daher wird die Regel übersprungen und kein Fehler ausgelöst.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test rule: per-row results"><figcaption><p>Eine Table line-Regel meldet jede geprüfte Zeile</p></figcaption></figure>

Testen Sie jede neue Regel an mindestens einem Dokument, das fehlschlagen soll, einem, das bestehen soll, und einem, das übersprungen werden soll.

## Wann Regeln laufen

* **During processing**, zusammen mit den anderen Validierungen, nach den Extraktions- und Transformationsregeln.
* **On every save** des Dokuments auf dem Validierungsbildschirm.
* **After a rule change** werden bestehende Dokumente **nicht** alle auf einmal erneut geprüft. Jedes Dokument wird beim nächsten Speichern oder bei der nächsten erneuten Verarbeitung mit den neuen Regeln erneut geprüft. Bereits exportierte Dokumente sind nicht betroffen.
* Regeln mit der Schwere Error laufen vor Regeln mit der Schwere Warning; innerhalb jeder Gruppe legt der Regelschlüssel die Reihenfolge fest. Es gibt keine Prioritätseinstellung. Ein Feld zeigt **einen** Fehler: Schlagen zwei Regeln für dasselbe Feld fehl, gewinnt die erste; spätere Regeln überschreiben sie nicht.
* Warnungen werden separat gesammelt und verdecken nie einen Fehler: Ein Feld, das auch eine harte Regel verletzt, zeigt nur den Fehler, und dort gibt es nichts zu bestätigen.
* Kann eine Regel nicht ausgewertet werden — zum Beispiel wegen einer Division durch null in einer Formel — wird sie übersprungen. Eine defekte Regel markiert ein Dokument nie versehentlich als ungültig.

## Eine Warnung auf dem Validierungsbildschirm bestätigen

Eine fehlgeschlagene Regel mit der Schwere **Warning** hält das Dokument genauso an wie ein Fehler: Solange das Feld nicht bestätigt ist, kann das Dokument nicht validiert werden. Der Unterschied liegt darin, was der Benutzer tun muss.

Auf dem Validierungsbildschirm erscheint die Meldung der Regel unter dem Feld, zusammen mit der Schaltfläche **Acknowledge**. Ein Klick bestätigt jede Warnung an diesem Feld, ohne seinen Wert zu ändern. Die Meldung wird dann durch den Hinweis **Acknowledged. Changing the value asks again.** ersetzt.

Die Bestätigung gehört zu dem Wert, für den sie gegeben wurde. Ändert der Benutzer den Wert, wird er neu extrahiert oder wird das Feld mit einem anderen Ergebnis erneut geprüft, kommt die Warnung zurück und muss erneut bestätigt werden. Ein Feld, das stattdessen einen harten Fehler zeigt, ist nicht bestätigbar — dort korrigieren Sie den Wert.

Bei einem schreibgeschützten Dokument wird die Schaltfläche nicht angezeigt, daher muss eine Warnung dort von jemandem aufgelöst werden, der das Feld bearbeiten kann.

Die Schaltfläche **Acknowledge** wird für Kopffelder angeboten.

## Logs

Schalten Sie **Log execution** in einer Regel ein, um ihre Auswertungen aufzuzeichnen. Die Option ist standardmäßig aus. Jede Auswertung erscheint dann unter **Document Types → (document type) → Logs**, mit dem Ergebnis (**passed**, **failed** oder **skipped**), dem Dokument und der Bedingungsverfolgung, die erklärt, warum. Dieselbe Seite zeigt auch die Protokolle der Transformations- und Layout-Auswahlregeln.

Suchen Sie nach Rule Key, Rule ID oder Dokument, und grenzen Sie die Liste nach Regeltyp, Ergebnis, ob die Regel ausgeführt wurde, und Datumsbereich ein. Filter, Spalten, Eintragsdetails und Hinweise zum Tabellenwachstum finden Sie unter [Rule Execution Logs](rule-execution-logs.md). Schalten Sie **Log execution** wieder aus, wenn Sie die Analyse der Regel abgeschlossen haben.

## Rezepte

Kopieren Sie diese Regeln als Ausgangspunkt. Feld- und Spaltenschlüssel entsprechen dem Standard-Dokumenttyp **Invoice**; passen Sie sie an Ihre Dokumenttypen an.

**1. Steuernummer des Lieferanten bei deutschen Rechnungen über 250 EUR** Header field · Error · an _Supplier Tax ID_ anhängen · Applies when **All**: _Document Origin_ ist _Deutsch_, _Total Amount_ größer als _250_ · Prüfung **Required** · Meldung „Die Steuernummer des Lieferanten fehlt. Deutsche Rechnungen über 250 EUR müssen sie zeigen.“ · Code `REQUIRED_CONDITIONAL`.

**2. Kopfsummen ergeben die Gesamtsumme** (eine strengere Variante der aktiven System-Standardregel `totals_sum_check_*`) Header field · Error · an _Total Amount_ anhängen · immer · **Formula** `header.total_amount == header.total_net_amount + header.total_tax_amount`, Toleranz `0.01` · Meldung „Die Summe {actual} entspricht nicht Netto plus Steuer ({expected}).“

**3. Zeilen ergeben den Nettobetrag** (ähnlich der inaktiven System-Standardregel `lines_sum_matches_net`) Whole table · Error · an _Total Net Amount_ anhängen · immer · **Formula** `sum(row.NET_AMOUNT) == header.total_net_amount`, Toleranz `0.05` · Meldung „Die Zeilennettobeträge ergeben {actual}, der Nettobetrag der Rechnung ist jedoch {expected}.“ · Code `LINES_HEADER_MISMATCH`.

**4. Menge muss in Artikelzeilen positiv sein** Table line · Error · Tabelle `INVOICE_TABLE`, Spalte `QUANTITY` · Applies when _row.ITEM\_NUMBER_ nicht leer ist · **Range** Minimum `0.01` · Code `OUT_OF_RANGE`.

**5. Zeilenbetrag = Menge × Stückpreis** Table line · Warning · Spalte `NET_AMOUNT` · immer · **Formula** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, Toleranz `0.01`.

**6. Rechnungsnummernformat eines Lieferanten** Header field · Error · _Invoice Number_ · Applies when _Supplier ID_ _20723_ ist · **Pattern** `^INV-\d{6}$`.

**7. Fälligkeitsdatum nicht vor dem Rechnungsdatum** Header field · Error · _Due Date_ · immer · **Compare fields** Due Date _on or after (≥)_ Invoice Date · Code `DATE_ORDER`.

**8. Keine Rechnungen mit Datum in der Zukunft** Header field · Error · _Invoice Date_ · immer · **Compare fields** Invoice Date _on or before (≤)_ heute.

**9. Nur genehmigte Währungen (bestätigen statt korrigieren)** Header field · **Warning** · _Currency_ · immer · **List of Values** _approved\_currencies_ · Code `VALUE_NOT_ALLOWED`. Der Benutzer muss die Warnung bestätigen, bevor das Dokument validiert werden kann.

**10. Bestellung erforderlich ab 5.000** Header field · Error · _Purchase Order_ · Applies when _Total Amount_ größer als _5000_ · **Required**.

## Bewährte Vorgehensweisen

* **Beginnen Sie mit einer Warnung.** Da das Speichern eine Regel sofort aktiviert, wählen Sie für eine neue Regel die Schwere **Warning**, beobachten Sie sie einige Tage (Test rule, Protokolle) und stellen Sie sie dann auf **Error** um. Benutzer werden nicht gezwungen, den Wert zu korrigieren, aber sie werden angehalten, bis sie jeden Treffer bestätigt haben.
* **Eine Regel, eine Meldung.** Mehrere kleine Regeln mit klaren Meldungen sind leichter zu verstehen als eine große Formel.
* **Verwenden Sie Applies when statt Kopien.** Eine Regel mit einer Bedingung ist besser als fünf Kopien für fünf Lieferanten.
* **Seien Sie bei Geldbeträgen tolerant.** Geben Sie Betragsformeln immer eine Toleranz.
* **Benennen Sie Regeln nach der Geschäftsregel**, nicht nach der Technik („Fälligkeitsdatum nicht vor Rechnungsdatum“, nicht „Vergleichsregel 3“).
* **Schalten Sie Log execution aus**, sobald eine Regel funktioniert; sie schreibt bei jedem Speichern einen Eintrag.

## Fehlerbehebung

| Symptom                                     | Was zu prüfen ist                                                                                                                                      |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| Die Regel löst nie einen Fehler aus              | Ist die Funktion für den Dokumenttyp aktiviert und die Regel **Active**? Führen Sie **Test rule** am Dokument aus: „skipped“ bedeutet, _Applies when_ war falsch. |
| Ein leeres Feld wird nicht gemeldet              | Nur **Required** meldet leere Werte. Fügen Sie eine Required-Regel hinzu.                                                                                       |
| Die Zeilenbetragsprüfungen laufen nicht      | Die System-Standardregeln `line_total_math*` sind standardmäßig inaktiv. Aktivieren Sie die passende oder legen Sie eine Formula-Regel an (Rezept 5). Die Summenprüfung ist eine aktive System-Standardregel.                                                              |
| Eine geänderte Regel hat keine Wirkung auf ein Dokument  | Dokumente werden beim nächsten Speichern erneut geprüft. Speichern oder verarbeiten Sie das Dokument erneut.                                                                       |
| Ein Pattern trifft auf Werte zu, die es nicht sollte      | Patterns durchsuchen den Wert. Verankern Sie sie mit `^` und `$`.                                                                                         |
| An einem Feld wird nur einer von zwei Fehlern angezeigt  | Ein Feld zeigt nur die erste fehlgeschlagene Regel (Fehler vor Warnungen). Hängen Sie eine der Regeln an ein anderes Feld an oder fassen Sie sie zu einer Regel zusammen.                                      |
| Tabellenspalten fehlen in _Applies when_ | Sie sind nur auf der Ebene **Table line** verfügbar.                                                                                               |
| Die System-Standardregel kann nicht geändert werden   | Klicken Sie auf **Customize**, um eine eigene Kopie zu erstellen.                                                                                                       |

## Verwandte Themen

* [Rule Conditions (Applies when)](rule-conditions-applies-when.md) — Bedingungen im Detail
* [Transformation Rules](transformation-rules) — Werte korrigieren, bevor sie validiert werden
* [Layout Selection Rules](layout-manager/layout-selection-rules.md) — das Layout wählen, das ein Dokument verwendet
* [Setting Validation and Match Score](fields/setting-validation-and-match-score.md) — Validierungseinstellungen pro Feld

**Wie mache ich die Rechnungsnummer zum Pflichtfeld?** · [Felder und Regeln](../../../../practice/50-cases.md#set-3)
