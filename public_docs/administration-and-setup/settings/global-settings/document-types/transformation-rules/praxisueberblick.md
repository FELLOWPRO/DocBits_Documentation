# Transformationsregeln: Praxisbeispiele

Diese Seite ergänzt [Transformationsregeln](README.md). Die Übersicht erklärt, was Regeln sind, wie Sie sie erstellen und wann sie laufen. Hier finden Sie Schritt für Schritt, was jede Transformation mit einem konkreten Wert macht, welche Gegenbeispiele Sie testen sollten und wo ein Ergebnis überraschen kann. Neun kurze Videos zeigen dieselben Themen im Editor.

**Eine Vorschau ist nur eine erste Prüfung.** Sie beweist nicht, dass ein Dokument korrekt gespeichert wurde, dass eine Bestellung zugeordnet wurde oder dass ein ERP einen Export erhalten hat. Testen Sie immer auch das gespeicherte Ergebnis, mit einem passenden Wert, einem nicht passenden Wert, einem leeren Wert und einem bereits verarbeiteten Wert.

## Eine Regel sicher testen

1. Legen Sie das gewünschte Ergebnis, das Zielfeld und das Format fest, das Ihr Zielsystem erwartet.
2. Bauen Sie die Regel in der Live-Vorschau und prüfen Sie jeden Zwischenwert.
3. Speichern Sie die Regel, öffnen Sie sie erneut und prüfen Sie Quelle, Ziel, Bedingungen und Schritte.
4. Testen Sie an der Kopie eines Dokuments oder an einem Dokumenttyp, der nicht produktiv genutzt wird. Speichern Sie das Dokument, laden Sie es neu und vergleichen Sie den gespeicherten Wert mit dem Anzeigewert. Bei Tabellen prüfen Sie auch die Zeilenzahl und die Spalten.
5. Speichern Sie erneut. Werte dürfen sich nicht weiter ändern und Zeilen dürfen sich nicht vermehren.
6. Hängt der Prozess davon ab, prüfen Sie PO-Zuordnung und ERP-Eingang getrennt. Ein Transformationsprotokoll beweist keines von beiden.

**Run only once per document** zählt eine Regel erst als angewendet, wenn sie tatsächlich ausgeführt wurde; ein Durchlauf, in dem die Bedingung nicht passt, verbraucht sie nicht. Testen Sie sowohl die Quelle als auch die Pipeline, denn Run once schützt nicht vor einer falschen Quelle oder einem falschen Schritt.

<figure><img src="../../../../../.gitbook/assets/transformation-document-persisted-de-20261028.png" alt="Ein Dokument nach dem Speichern: Der ursprüngliche Wert bleibt im Quellfeld, der transformierte Wert INV-4711 steht im Ausgabefeld"><figcaption><p>Nach dem Speichern und Neuladen behält das Quellfeld den ursprünglichen Wert, und das Ausgabefeld enthält den transformierten Wert.</p></figcaption></figure>

## Beispiele und Gegenbeispiele je Schritt

Eingaben und Ergebnisse unten wurden mit dem serverseitigen Test des Regeleditors geprüft. Ein solcher Test ändert keine gespeicherten Dokumente.

### Change case, Trim und Sanitise

| Schritt | Eingabe | Ergebnis | Achtung |
| --- | --- | --- | --- |
| Change case: UPPERCASE | `inv-4711` | `INV-4711` | Eine Eingabe, die bereits in Großbuchstaben steht, bleibt unverändert. |
| Change case: lowercase | `INFO@BEISPIEL.DE` | `info@beispiel.de` | |
| Change case: Title Case | `acme gmbh` | `Acme Gmbh` | Abkürzungen und Eigennamen ändern sich stärker als erwartet. |
| Change case: Capitalise first | `aCME GMBH` | `Acme gmbh` | Die übrigen Buchstaben werden kleingeschrieben. |
| Trim, beide Seiten | `··4711··` | `4711` | Leerzeichen innerhalb eines Werts bleiben: `47 11` bleibt `47 11`. |
| Trim, links, Zeichen `0` | `004711` | `4711` | Die Zeichen bilden eine Menge, kein Präfix: `000` wird leer. |
| Sanitise: nur Buchstaben und Ziffern behalten | `DE 123.456.789` | `DE123456789` | Satzzeichen können Bedeutung tragen; entfernen Sie sie nur, wenn das Zielsystem es erwartet. |
| Sanitise: nur Buchstaben behalten | `DE-123` | `DE` | |
| Sanitise: nur Ziffern behalten | `DE-123` | `123` | |
| Sanitise: Buchstaben, Ziffern und Leerzeichen behalten | `ACME GmbH!` | `ACME GmbH` | |
| Sanitise: angegebene Zeichen entfernen | `ab-12/3.` | `ab123` | Die Eingabe ist eine Zeichenklasse; setzen Sie einen Bindestrich ans Ende der Klasse, damit er wörtlich bleibt, zum Beispiel `.-`. |

`·` markiert ein Leerzeichen. Geben Sie in DocBits echte Leerzeichen ein.

Video: Text bereinigen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-02-text-cleaning-preview-admin/v1/de.mp4" %}
Change case, Trim und Sanitise mit Beispielen und Gegenbeispielen.
{% endembed %}

### Pad, Truncate, Präfix und Suffix

| Schritt | Eingabe | Ergebnis | Achtung |
| --- | --- | --- | --- |
| Pad: Länge 10, `0`, links | `4711` | `0000004711` | |
| Pad: Länge 10, `0`, links | `12345678901` | `12345678901` | Auffüllen kürzt nie einen Wert. |
| Pad: Länge 6, `_`, rechts | `ABC` | `ABC___` | |
| Truncate: 10 | `ABCDEFGHIJKL` | `ABCDEFGHIJ` | Der entfernte Teil geht verloren; verschiedene Referenzen können identisch werden. |
| Affix: add prefix `INV-` | `4711` | `INV-4711` | |
| Affix: add prefix `INV-` | `INV-4711` | `INV-4711` | Ein bereits vorhandenes exaktes Präfix wird nicht doppelt hinzugefügt. |
| Affix: add suffix `-DE` | `4711` | `4711-DE` | |
| Affix: strip prefix `Art.-Nr. ` | `Art.-Nr. 4711` | `4711` | Die Prüfung unterscheidet Groß- und Kleinschreibung: `ART.-NR. 4711` bleibt unverändert. |
| Affix: strip prefix `Art.-Nr. ` | `Art.-Nr. Art.-Nr. 4711` | `Art.-Nr. 4711` | Pro Durchlauf wird ein Vorkommen entfernt, wiederholtes Speichern kann einen Wert also immer weiter kürzen. Testen Sie einen zweiten Durchlauf. |
| Affix: strip suffix ` EUR` | `123 EUR` | `123` | Wirkt nur am passenden Ende: `123 EUR netto` bleibt unverändert. |

Video: Pad, Truncate, Präfix und Suffix

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-03-numbers-and-affixes-preview-admin/v2/de.mp4" %}
Pad, Truncate, Präfix und Suffix mit Beispielen und Gegenbeispielen.
{% endembed %}

### Take a slice, Extract und Find & replace

Diese drei Schritte müssen aus **einem anderen Feld** lesen als dem, in das sie schreiben. Der Editor verlangt eine separate Quelle, und **Run only once per document** hebt diese Anforderung nicht auf.

| Schritt | Eingabe | Ergebnis | Achtung |
| --- | --- | --- | --- |
| Take a slice: Start 0, Länge 4 | `2026-10-28` | `2026` | Die Zählung beginnt bei 0; ein Wert, der kürzer als der Ausschnitt ist, bleibt unverändert. |
| Take a slice: Start 3, Ende 7 | `DE-4711-X` | `4711` | Die Endposition ist ausgeschlossen. |
| Take a slice: Start -4 | `INV-4711` | `4711` | Negative Positionen zählen vom Ende. |
| Extract: Muster `PO[- ]?(\d+)`, Gruppe 1 | `Order PO-45001234` | `45001234` | Gruppe 0 liefert den gesamten Treffer. |
| Extract: dasselbe Muster | `Invoice 4711` | leer | Ohne Treffer entsteht ein leerer Wert; nur der erste Treffer wird verwendet. |
| Find & replace: `\s+` durch ein Leerzeichen | `ACME····GmbH` | `ACME·GmbH` | Ohne Treffer bleibt die Eingabe unverändert. |
| Find & replace: `-` durch `/`, Anzahl 1 | `AB-CD-EF` | `AB/CD-EF` | Anzahl 0 ersetzt jeden Treffer. |

Video: Teilstrings und Muster

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-04-substrings-and-patterns-preview-admin/v1/de.mp4" %}
Ausschneiden, Extrahieren und Ersetzen mit Beispielen und Gegenbeispielen.
{% endembed %}

### Map values (je Tabellenzeile)

| Fall | Eingabe | Ergebnis | Achtung |
| --- | --- | --- | --- |
| `STK → PCE`, Groß-/Kleinschreibung ignorieren | `stk` | `PCE` | |
| `STK → PCE` | `PCE` | `PCE` | Ein bereits normalisierter Wert bleibt unverändert. |
| `STK → PCE`, ohne Fallback | `BOX` | `BOX` | Bei leerem Wert für „kein Treffer“ bleibt die Eingabe erhalten. |
| `STK → PCE`, Fallback `C62` | `BOX` | `C62` | Ein Fallback überschreibt jeden Wert ohne Zuordnung. |
| Strip prefix, nur alphanumerische Zeichen behalten, UPPERCASE | `Art.-Nr. ab-12/3` | `AB123` | Verwenden Sie das nur, wenn Ihre Bestellungen genau diese Form haben. |

Leerzeichen werden nicht automatisch entfernt; fügen Sie bei Bedarf zuerst **Trim** hinzu. Paare wie `A → B` und `B → C` können `A` über zwei Durchläufe in `C` verwandeln. Testen Sie jeden Ausgabecode erneut als Eingabe.

Video: Wertzuordnungen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-05-value-mapping-preview-admin/v1/de.mp4" %}
Wertzuordnungen und Regeln je Tabellenzeile.
{% endembed %}

### Reformat date und Format number

| Schritt | Eingabe | Ergebnis | Achtung |
| --- | --- | --- | --- |
| Reformat date: `%d.%m.%Y` | `2026-10-28` | `28.10.2026` | Die Eingabe muss in der gespeicherten Form `YYYY-MM-DD` vorliegen. |
| Reformat date: `%d.%m.%Y` | Text ohne Datum | unverändert | Nicht lesbarer Text bleibt unverändert. |
| Format number: `de_DE`, 2 Dezimalstellen | `1234.5` | `1234,50` | Kein Tausendertrennzeichen; das ist Formatierung, keine Umrechnung. |
| Format number: `en_US`, 2 Dezimalstellen | `1234.5` | `1234.50` | |

Bei einem Datumsfeld kann der gespeicherte Wert im ISO-Format bleiben, während sich das Anzeigeformat ändert. Prüfen Sie gespeicherten Wert und Anzeigewert getrennt.

Video: Datum und Zahlen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-06-dates-and-numbers-preview-admin/v1/de.mp4" %}
Datums- und Zahlenwerte korrekt formatieren.
{% endembed %}

### Aus einem anderen Feld kopieren, Fix value und Clear

| Schritt | Eingabe | Ergebnis | Achtung |
| --- | --- | --- | --- |
| Read from another field, Trim, UPPERCASE | `··po-4711··` | `PO-4711` | Die Quelle bleibt unverändert: Es ist ein Kopieren mit Verarbeitung, kein Verschieben. |
| Fix value `EUR` | `USD` | `EUR` | Überschreibt den vorhandenen Wert und ist keine Währungsumrechnung. Begrenzen Sie es mit einer Bedingung. |
| Fix value `EUR` | leer | `EUR` | |
| Clear | `Altwert` | leer | Leert den Wert; Feld und Dokument bleiben bestehen. |

Um nur leere Ziele zu füllen, fügen Sie die Bedingung **target is empty** hinzu und verwenden **Fix value**. Einen eigenen Schritt „default“ gibt es im Schrittmenü des Editors nicht.

Video: Felder kopieren, feste Werte, Clear

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-07-field-copy-and-defaults-preview-admin/v1/de.mp4" %}
Felder übernehmen, feste Werte, Clear und Standardwerte.
{% endembed %}

### Tabellenzeilen neu aufbauen

**Clear all rows** löscht die Zeilen der gewählten Tabelle; **Add a row** fügt eine Zeile vor der ersten oder nach der letzten Zeile hinzu, mit einem festen Wert oder einem Header-Feld je Spalte. Das ist keine automatische Summierung vorhandener Positionen.

* Die Reihenfolge zählt. **Clear all rows**, dann **Add a row** ergibt die neue Zeile. Die umgekehrte Reihenfolge entfernt die gerade hinzugefügte Zeile.
* Ohne vorangehendes **Clear all rows** hängt jedes Speichern eine weitere Zeile an.
* Das Neuaufbauen von Positionen kann Zeilenidentitäten ändern und eine vorhandene Bestellzuordnung entfernen. Für eine Rechnung, die bewusst über die Summe zugeordnet wird, brauchen Sie zusätzlich eine passende [Regel für den Bestellabgleich](../more-settings/purchase-order/purchase-order-matching-rules.md).
* Eine Spaltenregel läuft nach den Tabellenregeln und bereinigt daher auch neu hinzugefügte Zeilen.
* Prüfen Sie Zeilenzahl, Spaltenwerte und Zuordnungsstatus nach einem zweiten Speichern erneut.

Video: Tabellenzeilen neu aufbauen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-08-table-rows-preview-admin/v1/de.mp4" %}
Tabellenzeilen mit Clear all rows und Add a row neu aufbauen.
{% endembed %}

### Routing, Reihenfolge, Stammdaten und Wiederholungen

**Routing** schreibt die Unterorganisation des Dokuments, entweder als feste Auswahl oder aus einem Quellwert abgeleitet. Es vergibt keine Benutzerberechtigungen und trifft keine Freigabeentscheidungen. Verwenden Sie nur vorhandene Unterorganisationen und testen Sie auch den Gegenfall.

Die Geltungsbereiche laufen in der Reihenfolge Header field, Routing, Table rows, Table column. Ein bereinigter Header-Wert kann daher bereits von einer Routing-Regel gelesen werden. **Also run after master data lookup** fügt einen Durchlauf vor dem PO-Matching hinzu, damit eine Regel Werte verwenden kann, die aus den Stammdaten gefüllt wurden; die übrigen Durchläufe verschiebt es nicht dorthin. Zusammen mit **Run only once per document** wartet die Regel bei der ersten Extraktion auf diesen Durchlauf. Prüfen Sie im Ausführungsprotokoll Bedingung, Ergebnis und Phase und laden Sie das Dokument neu, um die gespeicherte Wirkung zu bestätigen.

<figure><img src="../../../../../.gitbook/assets/transformation-routing-phases-de-20261028.png" alt="Die Regeloptionen Run only once per document und Also run after master data lookup im Editor für Transformationsregeln"><figcaption><p>Die Optionen für einmalige Ausführung und den zusätzlichen Durchlauf nach dem Stammdaten-Lookup (ungespeicherte Vorschau).</p></figcaption></figure>

Video: Routing und Ausführung

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-09-routing-and-execution-preview-admin/v1/de.mp4" %}
Routing, Reihenfolge, Stammdaten und Wiederholungen.
{% endembed %}

### Grundlagen und Geltungsbereiche

Video: Grundlagen, Geltungsbereiche und sichere Tests

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-01-foundations-preview-admin/v1/de.mp4" %}
Geltungsbereich wählen, Quelle und Ziel konfigurieren und das Ergebnis prüfen.
{% endembed %}

## Grenzen

Transformationsregeln führen keine OCR erneut aus, rechnen Einheiten oder Währungen nicht mathematisch um, aggregieren keine beliebigen Tabellenzeilen und schließen keine ERP-Buchung ab. Das Routing ist auf die Unterorganisation begrenzt. Eine Vorschau, ein gespeicherter Wert, eine PO-Zuordnung und ein ERP-Eingang sind getrennte Prüfungen.

## Schulungsdokument

{% file src="../../../../../.gitbook/assets/transformation-schulungsrechnung-20261028.pdf" %}
Schulungsrechnung herunterladen
{% endfile %}

Die fiktive Rechnung enthält zwei Positionen, unterschiedliche Darstellungen von Einheiten und einen Bestellbezug im Freitext. Verwenden Sie sie, um die obigen Beispiele auszuprobieren.
