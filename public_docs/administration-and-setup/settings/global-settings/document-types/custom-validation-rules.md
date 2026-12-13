# Benutzerdefinierte Validierungsregeln

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/custom-validation-rules/v1/de.mp4" %}

## Überblick

Mit benutzerdefinierten Validierungsregeln können Administratoren **eigene Prüfungen** für die Daten definieren, die DocBits aus einem Dokument extrahiert, ohne ein Skript zu schreiben und ohne auf eine Produktänderung zu warten.

Eine Regel beantwortet drei Fragen:

1. **Wo** wird das Problem angezeigt? An einem Kopffeld oder an einer Zelle einer Tabellenzeile.
2. **Wann** gilt die Regel? Immer oder nur für Dokumente (oder Zeilen), die eine Bedingung erfüllen, siehe [Rule Conditions (Applies when)](rule-conditions-applies-when.md).
3. **Was** muss zutreffen? Ein Feld muss gefüllt sein, einem Format entsprechen, in einem Bereich liegen, in einer Liste vorkommen, sich korrekt mit einem anderen Feld vergleichen lassen oder sich aufsummieren.

Schlägt die Prüfung fehl, markiert DocBits das Feld oder die Zelle auf dem **Validierungsbildschirm** und zeigt Ihre Meldung an, genau wie bei einer integrierten Prüfung. Bei der Schwere **FEHLER** kann das Dokument erst validiert werden, wenn das Problem behoben ist. Bei **Warnung** wird das Dokument ebenfalls angehalten, der Benutzer kann die Warnung jedoch aufheben, indem er die Meldung am Feld bestätigt, ohne den Wert zu ändern — siehe [Eine Warnung auf dem Validierungsbildschirm bestätigen](#acknowledge).

Regeln werden pro **Document Type** definiert und laufen für jedes Dokument dieses Typs: bei der Verarbeitung und bei jedem Speichern des Dokuments.

Jeder, der die Einstellungen öffnen kann, kann die Regeln lesen und testen. Zum Erstellen, Bearbeiten, Aktivieren, Importieren und Löschen von Regeln ist ein **Organisationsadministrator** erforderlich; andere Benutzer erhalten die Fehlermeldung „Organisationsadministrator erforderlich“.

### Probleme, die sie lösen

| Geschäftliche Anforderung | Ohne benutzerdefinierte Regeln | Mit einer benutzerdefinierten Regel |
| --- | --- | --- |
| Deutsche Rechnungen über 250 EUR müssen die Steuernummer des Lieferanten enthalten | ein Skript, oder Benutzer müssen daran denken | **Required** für Supplier Tax ID, *applies when* Herkunft ist DE und Gesamtbetrag ist größer als 250 |
| Die Rechnungsnummern eines Lieferanten sehen immer aus wie `INV-123456` | Tippfehler gelangen ins ERP | **Muster** `^INV-\d{6}$` für Invoice Number bei diesem Lieferanten |
| Jede Artikelzeile braucht eine Menge größer als null | Zeilen mit Menge 0 werden exportiert | **Reichweite** (Minimum 0.01) für die Spalte Quantity |
| Das Fälligkeitsdatum darf nicht vor dem Rechnungsdatum liegen | falsche Zahlläufe | **Vergleichsfelder**: Due Date am oder nach Invoice Date |
| Die Zeilen müssen sich zum Nettobetrag aufsummieren | nur die feste integrierte Prüfung | **Formel** `sum(row.NET_AMOUNT) == header.total_net_amount` mit eigener Toleranz |
| Nur Währungen, die Ihr ERP kennt, sind erlaubt | Exportfehler im ERP | **Wertelisten** für Currency |
| Benutzer auf ungewöhnliche Werte hinweisen, ohne sie zu blockieren | ein Skript, oder Benutzer müssen daran denken | jede Regel mit der Schwere **Warnung** — der Benutzer bestätigt den Wert mit **Zur Kenntnis genommen** |

## Benutzerdefinierte Validierungsregeln aktivieren

Benutzerdefinierte Validierungsregeln werden **pro Dokumenttyp** eingeschaltet. Es gibt keinen organisationsweiten Schalter.

1. Gehen Sie zu **Settings → Document Processing → Document Types**.
2. Klicken Sie auf der Karte des Dokumenttyps auf das **Settings**-Symbol (Zahnrad).
3. Öffnen Sie den Abschnitt **Benutzerdefinierte Validierungsregeln** und schalten Sie den Schalter ein.
4. Klicken Sie auf **Validierungsregeln verwalten**, um die Regelliste zu öffnen.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207-de.png" alt="Die Regelschalter in den weiteren Einstellungen eines Dokumenttyps: Layouts verwalten, Benutzerdefinierte Validierungsregeln und Transformationsregeln"><figcaption><p>Die Schalter für Layouts verwalten, Benutzerdefinierte Validierungsregeln und Transformationsregeln</p></figcaption></figure>

Ab sofort zeigt die Karte des Dokumenttyps zusätzlich einen Link **Validation Rules**.

<figure><img src="../../../../.gitbook/assets/doc-types-rules-links.png" alt="Die Dokumenttyp-Karte mit dem Link Validation Rules"><figcaption><p>Die Links auf der Dokumenttyp-Karte</p></figcaption></figure>

{% hint style="warning" %}
**Der Schalter ändert, wie die Betragsprüfungen laufen.** Solange benutzerdefinierte Validierungsregeln für einen Dokumenttyp aktiviert sind, werden die Betragsprüfungen von Regeln übernommen: Die Summenprüfung („Gesamtbetrag = Nettobetrag + Steuerbetrag“) kehrt als **aktive System-Standardregel** (`totals_sum_check_us` / `totals_sum_check_eu`) zurück, Sie müssen sie also nicht nachbilden. Die Prüfungen von Zeilenbetrag und Rabatt (`line_total_math*`) sind System-Standardregeln, die standardmäßig **inaktiv** sind; aktivieren Sie die passende, wenn Sie sich auf sie verlassen. Siehe [Katalog der System-Standardregeln](#katalog-der-system-standardregeln). Alle übrigen Feldvalidierungen (Pflichtfelder, Formate, Stammdaten) laufen weiterhin.
{% endhint %}

## Die Regelliste

**Document Types → (Dokumenttyp) → Validation Rules** listet jede Regel des Dokumenttyps auf.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207-de.png" alt="Die Liste der benutzerdefinierten Validierungsregeln mit dem Filter Feldgruppe, den Schaltflächen Exportieren und Importieren und dem geöffneten Zeilenmenü einer Regel"><figcaption><p>Die Regelliste: Filter nach Ebene und Status, Exportieren und Importieren in der Werkzeugleiste und das Zeilenmenü einer Regel</p></figcaption></figure>

Jede Karte zeigt Namen und Beschreibung der Regel sowie die Badges für ihre **Ebene** (Header / Line / Table / Field group), **Schwere** (Error / Warning), das **Feld**, an dem der Fehler angezeigt wird, und ihre **Quelle**. Mit dem Schalter rechts aktivieren oder deaktivieren Sie eine Regel, über das Menü **⋮** bearbeiten, duplizieren, exportieren oder löschen Sie sie. Filtern Sie die Liste nach Ebene (**All / Header / Line / Table / Field group**) und Status (**All / Active / Inactive**) oder durchsuchen Sie sie. Jede Karte zeigt außerdem, wer die Regel zuletzt und wann geändert hat. Der Schalter wird sofort gespeichert.

Die Werkzeugleiste hat die Schaltflächen **Importieren** und **Exportieren**. Export schreibt die Regeln des Dokumenttyps in eine Datei; Import liest eine solche Datei in denselben oder einen anderen Dokumenttyp bzw. eine andere Organisation ein. Das Menü **⋮** einer Regel bietet zudem **Exportieren** für diese einzelne Regel. Prüfen Sie importierte Regeln mit **Testregel**, bevor Sie sich auf sie verlassen.

### System-Standardregeln, angepasste und benutzerdefinierte Regeln

| Quelle | Was es ist | Was Sie tun können |
| --- | --- | --- |
| **System default** | Eine Regel, die mit DocBits für alle Organisationen ausgeliefert wird. | Sie kann nicht direkt bearbeitet werden, der Builder zeigt „This is a system default rule and cannot be edited.“ Klicken Sie auf **Customize**, um eine eigene bearbeitbare Kopie zu erstellen, oder schalten Sie sie aus, um sie für Ihre Organisation zu deaktivieren. |
| **Maßgeschneidert** | Eine System-Standardregel, die Ihre Organisation geändert oder ausgeschaltet hat. | Bearbeiten Sie sie wie Ihre eigene Regel. **Auf Standard zurücksetzen** löscht Ihre Kopie und stellt das Original wieder her. |
| **BENUTZERDEFINIERT** | Eine Regel, die Ihre Organisation erstellt hat. | Bearbeiten, **Duplicate**, **Delete**. |

Änderungen an System-Standardregeln wirken sich nie auf andere Organisationen aus.

### Katalog der System-Standardregeln

DocBits liefert diese System-Standardregeln für den Dokumenttyp Rechnung mit (mehrere gibt es auch für andere Dokumenttypen wie Gutschriften). Schalten Sie die ein, die Sie brauchen; Aktiv bedeutet, dass die Regel ohne Ihr Zutun läuft.

| Regelschlüssel | Prüft | Standardzustand |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Gesamtbetrag = Nettobetrag + Steuerbetrag (Toleranz 0,05 / 0,10; bei elektronischen Dokumenten übersprungen) | **Aktiv** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Zeilensumme = Menge × Stückpreis, mit den Rabattvarianten | Inaktiv |
| `lines_sum_matches_net` | Die Zeilen ergeben zusammen den Nettobetrag (Warnung) | Inaktiv |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | Format der deutschen USt-IdNr., SEPA-IBAN-Format, zulässige deutsche Steuersätze | Inaktiv |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Plausibilität von Datumsangaben | Inaktiv |
| `line_quantity_positive` | Menge in Zeilen größer als null | Inaktiv |

## Eine Regel erstellen

Klicken Sie auf **Neue Regel**. Der Builder besteht aus drei Schritten. **Testregel** und **Speichern** befinden sich oben rechts. **Speichern** speichert die Regel und aktiviert sie sofort; schalten Sie sie in der Liste aus, wenn sie noch nicht laufen soll.

### Schritt 1: Name & Geltungsbereich

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207-de.png" alt="Schritt 1 des Validierungsregel-Builders mit den vier Regelebenen Kopffeld, Tabellenzeile, Gesamte Tabelle und Feldgruppe"><figcaption><p>Schritt 1 für eine Kopffeld-Regel. Die vier Schaltflächen der Regelebene bestimmen, was die Regel sehen kann und wo der Fehler angezeigt wird.</p></figcaption></figure>

| Einstellung | Was sie bewirkt |
| --- | --- |
| **Regelebene** | Worauf die Regel schaut und wo der Fehler angezeigt wird, siehe [Regelebenen](#regelebenen). |
| **Schwere** | **FEHLER** markiert das Feld als ungültig und blockiert die Validierung, bis der Wert korrigiert ist. **Warnung** hält das Dokument ebenfalls an, der Benutzer kann die Warnung jedoch mit **Zur Kenntnis genommen** auf dem Validierungsbildschirm aufheben, ohne den Wert zu ändern. |
| **Regelname** | Wird in der Liste und für Administratoren angezeigt. Beschreiben Sie darin die Regel („Steuernummer des Lieferanten für deutsche Rechnungen erforderlich“). |
| **Regelschlüssel** | Ein technischer Schlüssel, der aus dem Namen erzeugt wird. Er bleibt gleich, wenn Sie die Regel später umbenennen. Klicken Sie auf den Stift, um vor dem ersten Speichern einen eigenen Schlüssel zu wählen; danach ist er fest. |
| **Beschreibung** | Optionale Erläuterung für andere Administratoren. |
| **Name der Tabelle** | *Nur Tabellenzeile.* Die Tabelle, deren Zeilen geprüft werden, zum Beispiel `INVOICE_TABLE`. |
| **Attach error to field / column** | Das Feld (bei Tabellenzeilen die Spalte), das den Fehler auf dem Validierungsbildschirm anzeigt. |
| **Ausführung protokollieren** | Schreibt pro Auswertung einen Protokolleintrag, einschließlich der Begründung, warum die Regel galt oder nicht. Siehe [Regelausführungsprotokolle](rule-execution-logs.md). |

#### Regelebenen

| Ebene | Läuft | Fehler wird angezeigt an | Kann lesen | Typische Regel |
| --- | --- | --- | --- | --- |
| **Kopffeld** | einmal pro Dokument | einem Kopffeld | `header.*`, `doc.*` | „Die Steuernummer des Lieferanten ist für deutsche Rechnungen erforderlich“ |
| **Tabellenzeile** | einmal für jede Zeile der gewählten Tabelle | der Zelle der fehlerhaften Zeile | `row.*` (die aktuelle Zeile), `header.*`, `doc.*` | „Die Menge muss größer als null sein“ |
| **Gesamte Tabelle** | einmal pro Dokument, über alle Zeilen zusammen | einem Kopffeld | Summen über die Zeilen (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | „Die Zeilennettobeträge müssen sich zum Nettobetrag aufsummieren“ |
| **Feldgruppe** | einmal für jede Instanz einer Feldgruppe | die Feldgruppen-Instanz | die Felder der Gruppe (`group.*`), `header.*`, `doc.*` | eine Prüfung, die für jede Instanz einer wiederholten Feldgruppe gilt |

**Gesamte Tabelle**-Regeln bieten nur die Prüfung **Formula**; die anderen Prüfungen sind auf dieser Ebene nicht verfügbar. Bei einer **Feldgruppen**-Regel zeigt Schritt 1 eine Auswahl **Field group** (die Regel wird mit dem Badge *Field group · Name* aufgelistet).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207-de.png" alt="Schritt 1 einer Feldgruppen-Regel mit der Auswahl Feldgruppe neben Regelname und Regelschlüssel"><figcaption><p>Schritt 1 einer Feldgruppen-Regel: Die Auswahl Feldgruppe ersetzt das Zielfeld. Sie ist leer, solange kein Layout des Dokumenttyps eine wiederholbare Feldgruppe hat.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207-de.png" alt="Schritt 1 für eine Tabellenzeilen-Regel mit Tabellenname und der Spalte, die den Fehler anzeigt"><figcaption><p>Eine Tabellenzeilen-Regel: die Tabelle und die Spalte, die den Fehler anzeigt</p></figcaption></figure>

### Schritt 2: Applies when

Legen Sie fest, ob die Regel für jedes Dokument oder nur für einige gilt. Lassen Sie das Feld leer, um jedes Dokument zu prüfen. Andernfalls fügen Sie Bedingungszeilen hinzu, zum Beispiel „Document Origin is Deutsch“ und „Total Amount greater than 250“, und kombinieren Sie diese mit **Alle** / **ANY** und verschachtelten Gruppen.

<figure><img src="../../../../.gitbook/assets/validation-cvr-applies-when.png" alt="Eine Applies-when-Bedingung"><figcaption><p>Die Prüfung läuft nur für deutsche Dokumente über 250 mit EUR oder ohne Währung</p></figcaption></figure>

Bei Tabellenzeilen-Regeln kann die Bedingung auch die Spalten der aktuellen Zeile verwenden und wird **Zeile für Zeile** ausgewertet: Zeilen, die nicht zutreffen, werden einfach nicht geprüft.

<figure><img src="../../../../.gitbook/assets/validation-cvr-row-condition.png" alt="Eine Zeilenbedingung"><figcaption><p>Es werden nur Artikelzeilen (Zeilen mit einer Artikelnummer) geprüft</p></figcaption></figure>

Bedingungen werden ausführlich, mit jedem Feld, jedem Operator und jeder Vergleichsregel sowie vielen Beispielen, auf der Seite [Rule Conditions (Applies when)](rule-conditions-applies-when.md) erklärt.

### Schritt 3: Prüfung, was zutreffen muss

Wählen Sie eine Prüfung. Die Einstellungen unterhalb der Karten ändern sich je nach gewählter Prüfung.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207-de.png" alt="Schritt 3 des Regel-Builders mit den sieben Prüfungen Erforderlich, Formel, Muster, Reichweite, Vergleichsfelder, Zulässige Werte und Werteliste"><figcaption><p>Die sieben Prüfungen. Required (Erforderlich) benötigt keine weiteren Einstellungen</p></figcaption></figure>

#### Required: Feld muss einen Wert haben

Schlägt fehl, wenn das Feld leer ist (fehlt oder nur Leerzeichen enthält). Keine weiteren Einstellungen.

Verwenden Sie die Prüfung zusammen mit **Gilt, wenn**, um ein Feld **bedingt** zum Pflichtfeld zu machen. Ein Feld, das immer gefüllt sein muss, konfigurieren Sie besser als Pflichtfeld in den Feldeinstellungen.

<figure><img src="../../../../.gitbook/assets/validation-cvr-check-required.png" alt="Die Prüfung Required"><figcaption><p>Eine Required-Prüfung: keine weiteren Einstellungen</p></figcaption></figure>

> *Supplier Tax ID ist erforderlich*, Applies when *Document Origin is Deutsch* und *Total Amount greater than 250*.

#### Formula: Beträge müssen sich aufsummieren

Ein arithmetischer Vergleich. Der Ausdruck enthält genau **einen** Vergleich (`==`, `!=`, `>`, `>=`, `<`, `<=`); beide Seiten können `+ - * /`, Zahlen, Klammern und Feldverweise verwenden.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207-de.png" alt="Eine Regel der Ebene Gesamte Tabelle mit der Prüfung Formel, einer Toleranz und Platzhaltern in der Fehlermeldung"><figcaption><p>Eine Formel über die ganze Tabelle mit Toleranz und Platzhaltern in der Meldung. Regeln der Ebene Gesamte Tabelle bieten nur die Prüfung Formula.</p></figcaption></figure>

* Klicken Sie auf die Chips unter dem Ausdruck, um Funktionen und Feldpräfixe einzufügen: `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. Während Sie einen Feldnamen eingeben, öffnet sich eine Liste passender Felder.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` arbeiten über alle Zeilen und stehen nur auf der Ebene **Gesamte Tabelle** zur Verfügung. `count()` zählt die Zeilen, in denen die Spalte gefüllt ist.
* `default(header.discount, 0)` verwendet `0`, wenn das Feld leer ist; `coalesce(header.a, header.b, 0)` verwendet den ersten gefüllten Wert.
* **Toleranz**: Bei `==` und `!=` gelten Abweichungen bis zu diesem Betrag als gleich. Verwenden Sie `0.01` oder `0.05`, um Rundungsdifferenzen aufzufangen. Bei `<`, `>`, `<=` und `>=` hat sie keine Wirkung.
* Leere oder nicht lesbare Beträge zählen als `0`. Eine Division durch null überspringt die Regel, anstatt einen Fehler auszulösen.
* In der Fehlermeldung wird `{actual}` durch das Ergebnis der linken Seite und `{expected}` durch das Ergebnis der rechten Seite ersetzt.

Beispiele:

| Zweck | Ebene | Ausdruck | Toleranz |
| --- | --- | --- | --- |
| Kopfsummen sind konsistent | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01 |
| Zeilen ergeben den Nettobetrag | Whole table | `sum(row.NET_AMOUNT) == header.total_net_amount` | 0.05 |
| Zeilenbetrag = Menge × Einzelpreis | Table line | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE` | 0.01 |
| Steuer nicht höher als 19 % des Nettobetrags | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19` | – |
| Mindestens eine Zeile | Whole table | `count(row.ITEM_NUMBER) >= 1` | 0 |

#### Pattern: einem Format / regulären Ausdruck entsprechen

Der Wert muss einem **regulären Ausdruck** entsprechen. Der Ausdruck durchsucht den Wert; verankern Sie ihn daher mit `^` (Anfang) und `$` (Ende), wenn der gesamte Wert passen muss. Aktivieren Sie **Groß-/Kleinschreibung ignorierende Übereinstimmung**, wenn die Groß- und Kleinschreibung keine Rolle spielt.

| Format | Regulärer Ausdruck |
| --- | --- |
| `INV-` gefolgt von sechs Ziffern | `^INV-\d{6}$` |
| Deutsche USt-IdNr. | `^DE\d{9}$` |
| Bestellung, die mit 45 beginnt und 10 Ziffern lang ist | `^45\d{8}$` |
| Nur Ziffern | `^\d+$` |
| IBAN (grobe Prüfung) | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

<figure><img src="../../../../.gitbook/assets/validation-cvr-check-pattern.png" alt="Die Prüfung Pattern"><figcaption><p>Eine Pattern-Prüfung mit einem regulären Ausdruck</p></figcaption></figure>

#### Range: zwischen Minimum und Maximum

Der Wert muss eine Zahl zwischen **Minimum** und **Maximum** sein (beide eingeschlossen). Füllen Sie eines oder beide aus. Ein Wert, der keine Zahl ist, schlägt fehl. Formatierte Beträge wie `1.234,56` werden verstanden.

Die Grenzen selbst werden als einfache Zahlen eingegeben: ein optionales Vorzeichen und Ziffern, wobei ein Komma als Dezimaltrennzeichen akzeptiert wird (`0,5`). Tausendertrennzeichen, Exponenten und Wörter werden beim Speichern abgelehnt, mit dem Hinweis, dass die Grenze keine Zahl ist. Tragen Sie mindestens eine Grenze ein, denn ein Bereich ohne Minimum und Maximum wird nicht gespeichert, und halten Sie das Minimum gleich oder kleiner als das Maximum.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207-de.png" alt="Eine Tabellenzeilen-Regel mit der Prüfung Reichweite und einem Minimum von 0,01"><figcaption><p>Reichweite nur mit Minimum: Mengen müssen mindestens 0,01 betragen</p></figcaption></figure>

#### Compare fields: z. B. Fälligkeitsdatum ≥ Rechnungsdatum

Vergleicht den Wert eines Feldes mit einem anderen Feld, mit **heute** oder mit einem festen Wert, mithilfe von *equal to*, *not equal to*, *greater than*, *less than*, *on or after (≥)* oder *on or before (≤)*. Zahlen werden als Zahlen und Datumswerte als Datumswerte verglichen.

* Due Date **on or after (≥)** Invoice Date
* Invoice Date **on or before (≤)** heute: keine Rechnungen mit Datum in der Zukunft
* Discount **weniger als** 100

<figure><img src="../../../../.gitbook/assets/validation-cvr-check-compare.png" alt="Die Prüfung Compare fields"><figcaption><p>Compare fields: ein Feld mit einem anderen Feld, mit heute oder einem festen Wert vergleichen</p></figcaption></figure>

#### Allowed values: aus einer festen Liste

Der Wert muss einer der Werte sein, die Sie eingeben, **ein Wert pro Zeile**. Optional ohne Beachtung der Groß- und Kleinschreibung. Geeignet für kurze, stabile Listen (`EUR`, `CHF`, `USD`).

<figure><img src="../../../../.gitbook/assets/validation-cvr-check-allowed.png" alt="Die Prüfung Allowed values"><figcaption><p>Allowed values: ein Wert pro Zeile, optional ohne Beachtung der Groß- und Kleinschreibung</p></figcaption></figure>

#### List of Values: aus einer benannten LOV

Wie *Allowed values*, aber die Werte stammen aus einer gemeinsamen **Wertelisten**, die unter **Settings › List of Values** verwaltet wird. Wählen Sie die Liste aus, anstatt sie erneut einzutippen; ändert sich die Liste, verwendet die Regel die neuen Werte (nach einer kurzen Verzögerung durch das Caching). Es zählen nur die Werte der Listeneinträge, nicht ihre Bezeichnungen.

<figure><img src="../../../../.gitbook/assets/validation-cvr-check-lov.png" alt="Die Prüfung List of Values"><figcaption><p>List of Values: die Werte kommen aus einer benannten Liste aus den Einstellungen</p></figcaption></figure>

{% hint style="info" %}
Mit Ausnahme von **Required** **bestehen** alle Prüfungen, **wenn der Wert leer ist**. Eine Pattern-Regel für die Bestellung beanstandet keine Rechnungen ohne Bestellung. Wenn auch ein leerer Wert ein Problem darstellt, fügen Sie eine Required-Regel hinzu oder beschränken Sie die Regel mit *Applies when … is not empty*.
{% endhint %}

#### Fehlermeldung und Fehlercode

* **Dem verarbeitenden Benutzer wird eine Fehlermeldung angezeigt.**: der Text auf dem Validierungsbildschirm. Sagen Sie, was falsch ist **und** was zu tun ist: „Die Steuernummer des Lieferanten fehlt. Deutsche Rechnungen über 250 EUR müssen sie enthalten.“
* **Fehlercode**: ein kurzer technischer Code, zum Beispiel `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. Er erscheint in Exporten und ermöglicht es, Fehler zu gruppieren.

## Regel testen

Klicken Sie auf **Testregel**, um die aktuelle Version der Regel, ob gespeichert oder nicht, an einem Dokument auszuführen. Geben Sie eine **Dokument-ID** ein oder wechseln Sie zu **Nach Dokument-JSON** und fügen Sie extrahierte Daten ein. **Es wird nichts gespeichert**, und das Dokument wird nicht verändert.

<figure><img src="../../../../.gitbook/assets/validation-cvr-test-dialog.png" alt="Der Test-rule-Dialog"><figcaption><p>Test rule: die Regel an einem echten Dokument oder an eingefügten JSON-Daten prüfen</p></figcaption></figure>

Das Ergebnis ist eines von drei Resultaten:

| Ergebnis | Bedeutung |
| --- | --- |
| **Regel fehlgeschlagen – Fehler aufgetreten** | Die Bedingung traf zu und die Prüfung schlug fehl. Die Meldung wird genau so angezeigt, wie der Benutzer sie sehen würde. |
| **Regelung verabschiedet** | Die Bedingung traf zu und die Prüfung wurde bestanden. Tabellenzeilen-Regeln zeigen das Ergebnis pro Zeile („4 of 4 checked rows passed“). |
| **Regel übersprungen – Geltungsbereich nicht erfüllt** | Die Bedingung *Applies when* war für dieses Dokument falsch, daher wurde nichts geprüft und kein Fehler ausgelöst. |

<figure><img src="../../../../.gitbook/assets/validation-rule-test-failed-20261207-de.png" alt="Der Dialog Testregel mit dem Ergebnis Regel fehlgeschlagen und der konfigurierten Fehlermeldung"><figcaption><p>Das Testdokument hat keine Bestellnummer: Die Regel schlägt fehl und zeigt die konfigurierte Meldung.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped-20261207-de.png" alt="Der Dialog Testregel mit dem Ergebnis Regel übersprungen, Geltungsbereich nicht erfüllt"><figcaption><p>Die Bedingung Gilt, wenn trifft auf das Testdokument nicht zu: Die Regel wird übersprungen und es wird kein Fehler ausgelöst.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test rule: Ergebnisse pro Zeile"><figcaption><p>Eine Tabellenzeilen-Regel meldet jede geprüfte Zeile</p></figcaption></figure>

Testen Sie jede neue Regel an mindestens einem Dokument, das fehlschlagen soll, einem, das bestehen soll, und einem, das übersprungen werden soll.

## Wann Regeln laufen

* **Bei der Verarbeitung**, zusammen mit den anderen Validierungen, nach der Extraktion und den Transformationsregeln.
* **Bei jedem Speichern** des Dokuments auf dem Validierungsbildschirm.
* **Nach einer Regeländerung** werden bestehende Dokumente **nicht** alle auf einmal erneut geprüft. Jedes Dokument wird beim nächsten Speichern oder bei der nächsten erneuten Verarbeitung mit den neuen Regeln geprüft. Bereits exportierte Dokumente sind nicht betroffen.
* Regeln mit der Schwere Fehler laufen vor Regeln mit der Schwere Warnung; innerhalb jeder Gruppe legt der Regelschlüssel die Reihenfolge fest. Es gibt keine Prioritätseinstellung. Ein Feld zeigt **einen** Fehler: Schlagen zwei Regeln für dasselbe Feld fehl, gewinnt die erste; spätere Regeln überschreiben sie nicht.
* Warnungen werden separat gesammelt und verdecken nie einen Fehler: Ein Feld, das auch eine harte Regel verletzt, zeigt nur den Fehler, und dort gibt es nichts zu bestätigen.
* Kann eine Regel nicht ausgewertet werden, zum Beispiel wegen einer Division durch null in einer Formel, wird sie übersprungen. Eine defekte Regel markiert ein Dokument nie fälschlicherweise als ungültig.

## Eine Warnung auf dem Validierungsbildschirm bestätigen <a id="acknowledge"></a>

Eine fehlgeschlagene Regel mit der Schwere **Warnung** hält das Dokument genauso an wie ein Fehler: Solange das Feld nicht bestätigt ist, kann das Dokument nicht validiert werden. Der Unterschied liegt darin, was der Benutzer tun muss.

Auf dem Validierungsbildschirm erscheint die Meldung der Regel unter dem Feld, zusammen mit der Schaltfläche **Zur Kenntnis genommen**. Ein Klick bestätigt alle Warnungen an diesem Feld, ohne seinen Wert zu ändern. Die Meldung wird anschließend durch den Hinweis **Zur Kenntnis genommen. Die Änderung des Wertes erfordert eine erneute Anfrage.** ersetzt.

Die Bestätigung gehört zu dem Wert, für den sie gegeben wurde. Ändert der Benutzer den Wert, wird er neu extrahiert oder wird das Feld mit einem anderen Ergebnis erneut geprüft, kommt die Warnung zurück und muss erneut bestätigt werden. Ein Feld, das stattdessen einen harten Fehler zeigt, lässt sich nicht bestätigen — dort muss der Wert korrigiert werden.

Bei einem schreibgeschützten Dokument wird die Schaltfläche nicht angezeigt; eine Warnung dort muss daher von jemandem aufgelöst werden, der das Feld bearbeiten kann.

Die Schaltfläche **Zur Kenntnis genommen** steht für Kopffelder zur Verfügung.

## Protokolle <a id="logs"></a>

Schalten Sie **Ausführung protokollieren** in einer Regel ein, um ihre Auswertungen aufzuzeichnen. Die Option ist standardmäßig aus. Jede Auswertung erscheint dann unter **Document Types → (Dokumenttyp) → Logs**, mit dem Ergebnis (**passed**, **failed** oder **skipped**), dem Dokument und der Bedingungsverfolgung, die erklärt, warum. Dieselbe Seite zeigt auch die Protokolle der Transformations- und Layout-Auswahlregeln.

Suchen Sie nach Regelschlüssel, Regel-ID oder Dokument und grenzen Sie die Liste nach Regeltyp, Ergebnis, Ausführung und Datumsbereich ein. Die Filter, die Spalten, die Eintragsdetails und die Hinweise zum Tabellenwachstum finden Sie unter [Regelausführungsprotokolle](rule-execution-logs.md). Schalten Sie **Ausführung protokollieren** wieder aus, wenn Sie die Analyse der Regel abgeschlossen haben.

## Rezepte

Kopieren Sie diese Regeln als Ausgangspunkt. Feld- und Spaltenschlüssel stammen vom Standard-Dokumenttyp **Invoice**; passen Sie sie an Ihre Dokumenttypen an.

**1. Steuernummer des Lieferanten bei deutschen Rechnungen über 250 EUR**
Header field · Error · an *Supplier Tax ID* anhängen · Applies when **Alle**: *Document Origin* ist *Deutsch*, *Total Amount* greater than *250* · Prüfung **Required** · Meldung „Die Steuernummer des Lieferanten fehlt. Deutsche Rechnungen über 250 EUR müssen sie enthalten.“ · Code `REQUIRED_CONDITIONAL`.

**2. Kopfsummen ergeben die Gesamtsumme** (eine strengere Variante der aktiven System-Standardregel `totals_sum_check_*`)
Header field · Error · an *Total Amount* anhängen · immer · **Formel** `header.total_amount == header.total_net_amount + header.total_tax_amount`, Toleranz `0.01` · Meldung „Die Summe {actual} entspricht nicht Netto plus Steuer ({expected}).“

**3. Zeilen ergeben den Nettobetrag** (ähnlich der inaktiven System-Standardregel `lines_sum_matches_net`)
Whole table · Error · an *Total Net Amount* anhängen · immer · **Formel** `sum(row.NET_AMOUNT) == header.total_net_amount`, Toleranz `0.05` · Meldung „Die Zeilennettobeträge ergeben {actual}, der Nettobetrag der Rechnung beträgt jedoch {expected}.“ · Code `LINES_HEADER_MISMATCH`.

**4. Menge muss bei Artikelzeilen positiv sein**
Table line · Error · Tabelle `INVOICE_TABLE`, Spalte `QUANTITY` · Applies when *row.ITEM_NUMBER* is not empty · **Reichweite** Minimum `0.01` · Code `OUT_OF_RANGE`.

**5. Zeilenbetrag = Menge × Einzelpreis**
Table line · Warning · Spalte `NET_AMOUNT` · immer · **Formel** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, Toleranz `0.01`.

**6. Rechnungsnummernformat eines Lieferanten**
Header field · Error · *Invoice Number* · Applies when *Supplier ID* is *20723* · **Muster** `^INV-\d{6}$`.

**7. Fälligkeitsdatum nicht vor dem Rechnungsdatum**
Header field · Error · *Due Date* · immer · **Vergleichsfelder** Due Date *on or after (≥)* Invoice Date · Code `DATE_ORDER`.

**8. Keine Rechnungen mit Datum in der Zukunft**
Header field · Error · *Invoice Date* · immer · **Vergleichsfelder** Invoice Date *on or before (≤)* heute.

**9. Nur genehmigte Währungen (bestätigen statt korrigieren)**
Header field · **Warnung** · *Currency* · immer · **Wertelisten** *approved_currencies* · Code `VALUE_NOT_ALLOWED`. Der Benutzer muss die Warnung bestätigen, bevor das Dokument validiert werden kann.

**10. Bestellung erforderlich ab 5.000**
Header field · Error · *Purchase Order* · Applies when *Total Amount* greater than *5000* · **Required**.

## Bewährte Vorgehensweisen

* **Beginnen Sie mit einer Warnung.** Da das Speichern eine Regel sofort aktiviert, wählen Sie für eine neue Regel zunächst die Schwere **Warnung**, beobachten Sie sie einige Tage (Test rule) und stellen Sie sie dann auf **FEHLER** um. Benutzer müssen den Wert nicht korrigieren, werden aber angehalten, bis sie jeden Treffer bestätigt haben.
* **Eine Regel, eine Meldung.** Mehrere kleine Regeln mit klaren Meldungen sind leichter zu verstehen als eine große Formel.
* **Verwenden Sie Applies when statt Kopien.** Eine Regel mit einer Bedingung ist besser als fünf Kopien für fünf Lieferanten.
* **Seien Sie bei Geldbeträgen tolerant.** Geben Sie Betragsformeln immer eine Toleranz.
* **Benennen Sie Regeln nach der Geschäftsregel**, nicht nach der Technik („Fälligkeitsdatum nicht vor Rechnungsdatum“, nicht „Vergleichsregel 3“).

## Fehlerbehebung

| Symptom | Was zu prüfen ist |
| --- | --- |
| Die Regel löst nie einen Fehler aus | Ist die Funktion für den Dokumenttyp aktiviert und die Regel **aktiv**? Führen Sie **Testregel** am Dokument aus: „skipped“ bedeutet, dass *Applies when* falsch war. |
| Ein leeres Feld wird nicht gemeldet | Nur **Required** meldet leere Werte. Fügen Sie eine Required-Regel hinzu. |
| Die Zeilenbetragsprüfungen laufen nicht | Die System-Standardregeln `line_total_math*` sind standardmäßig inaktiv. Aktivieren Sie die passende oder legen Sie eine Formula-Regel an (Rezept 5). Die Summenprüfung ist eine aktive System-Standardregel. |
| Eine geänderte Regel hat keine Wirkung auf ein Dokument | Dokumente werden beim nächsten Speichern erneut geprüft. Speichern Sie das Dokument oder verarbeiten Sie es erneut. |
| Ein Pattern trifft auf Werte zu, auf die es nicht zutreffen sollte | Patterns durchsuchen den Wert. Verankern Sie sie mit `^` und `$`. |
| An einem Feld wird nur einer von zwei Fehlern angezeigt | Ein Feld zeigt nur die erste fehlgeschlagene Regel (Fehler vor Warnungen). Hängen Sie eine der Regeln an ein anderes Feld an oder fassen Sie sie zu einer Regel zusammen. |
| Tabellenspalten fehlen in *Applies when* | Sie stehen nur auf der Ebene **Tabellenzeile** zur Verfügung. |
| Die System-Standardregel kann nicht geändert werden | Klicken Sie auf **Customize**, um eine eigene Kopie zu erstellen. |

## Verwandte Themen

* [Rule Conditions (Applies when)](rule-conditions-applies-when.md): Bedingungen im Detail
* [Transformationsregeln](transformation-rules/): Werte korrigieren, bevor sie validiert werden
* [Layout Selection Rules](layout-manager/layout-selection-rules.md): das Layout wählen, das ein Dokument verwendet
* [Setting Validation and Match Score](fields/setting-validation-and-match-score.md): Validierungseinstellungen pro Feld

**Wie mache ich die Rechnungsnummer zum Pflichtfeld?** · [Felder und Regeln](../../../../practice/50-cases.md#set-3)
