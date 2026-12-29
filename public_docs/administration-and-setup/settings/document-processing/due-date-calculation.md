# Fälligkeitsberechnung

<figure><img src="../../../.gitbook/assets/due-date-calculation-overview-20261207-de.png" alt="Seite Fälligkeitsberechnung mit der Karte Rechnungsfälligkeitsdatum-Berechnung, der Wochenend-Konvention, dem AP-Zuweisungscode-Feld und den beiden Überschreibungskarten"><figcaption><p>Die Einstellungsseite Fälligkeitsberechnung</p></figcaption></figure>

Die Seite **Fälligkeitsberechnung** (**Einstellungen → Dokumentenverarbeitung → Fälligkeitsberechnung**) steuert, wie DocBits das Fälligkeitsdatum einer Rechnung, das Fälligkeitsdatum ihres Skontos (ein Preisnachlass bei früher Zahlung) und den AP-Zuweisungscode ermittelt.

**So funktioniert die Berechnung**

* DocBits berechnet das **Rechnungsfälligkeitsdatum** aus dem Rechnungsdatum und der Zahlungsbedingung, die in Ihren Lieferantenstammdaten für den zugeordneten Lieferanten hinterlegt ist. Die Zahlungsbedingung wird nicht aus der Rechnung selbst gelesen. Hat der Lieferant zum Beispiel die Bedingung `N30` (netto 30 Tage), liegt das Fälligkeitsdatum 30 Tage nach dem Rechnungsdatum.
* Das **Skonto-Fälligkeitsdatum** wird aus dem Rechnungsdatum und der auf der Rechnung gefundenen Skontobedingung berechnet. Zeigt die Rechnung keine, greift DocBits auf die Bedingung des Lieferanten zurück.
* Der **AP-Zuweisungscode** wird aus einem benutzerdefinierten Feld des Lieferantenstammsatzes übernommen (siehe unten).
* Die Berechnung läuft erst, nachdem DocBits einen Lieferanten zugeordnet hat und wenn die Rechnung ein Rechnungsdatum hat. Ohne Lieferantenzuordnung oder Rechnungsdatum wird nichts berechnet.
* Enthält eines dieser Felder bereits einen Wert, überschreibt eine (Neu-)Berechnung ihn.
* Die Wochenend-Einstellung unten wird zuletzt angewendet, und zwar auf das Rechnungsfälligkeitsdatum und das Skonto-Fälligkeitsdatum gleichermaßen.

Die Seite besteht aus der Karte **Rechnungsfälligkeitsdatum-Berechnung**, den beiden Zuordnungskarten **Skonto-Überschreibungen** und **Zahlungsbedingung-Überschreibungen** sowie einer Übersicht der unterstützten Formate. Klicken Sie in einer Tabelle auf eine Spaltenüberschrift, um sie zu sortieren. Jede Karte lässt sich mit ihrem Pfeil einklappen.

{% hint style="info" %}
Nicht alles auf dieser Seite wird mit der Schaltfläche **Speichern** gespeichert. **Speichern** übernimmt die Wochenend-Konvention und das Feld für den AP-Zuweisungscode. **Berechnete Felder anzeigen** und die Zuordnungstabellen werden sofort gespeichert, sobald Sie sie verwenden.
{% endhint %}

## Rechnungsfälligkeitsdatum-Berechnung

### Berechnete Felder anzeigen

Aktivieren Sie **Berechnete Felder anzeigen**, damit die berechneten Rechnungsfelder (Fälligkeitsdatum, Skonto-Fälligkeitsdatum, Zahlungsbedingungen und AP-Zuweisungscode) in den Feldeinstellungen sowie als Variablen in der Schnellsuche und in E-Mail-Vorlagen erscheinen. Benutzerdefinierte Dokumenttypen sind nie betroffen.

* **Standard:** aus.
* **Wirkung:** Der Schalter wird sofort gespeichert, ohne **Speichern**. Er steuert nur die Sichtbarkeit. DocBits berechnet die Felder in jedem Fall; das Ausschalten stoppt die Berechnung also nicht.
* **Wann Sie ihn einschalten:** wenn Sie diese Felder am Dokument anzeigen, danach suchen oder in E-Mail-Vorlagen verwenden möchten.

### Wochenend-Behandlung

Wählen Sie die **Wochenend-Konvention** (Bereich **Wochenend-Behandlung**), um festzulegen, wie ein Fälligkeitsdatum angepasst wird, das auf einen Samstag oder Sonntag fällt. Dies gilt **sowohl** für das Rechnungsfälligkeitsdatum als auch für das Skonto-Fälligkeitsdatum. Standard ist **Keine**. Mit **Speichern** übernehmen Sie die Auswahl.

| Konvention | Wirkung |
|------------|---------|
| **Keine** (Standard) | Kalenderdatum beibehalten (keine Anpassung). |
| **Folgend** | Sa/So auf den nächsten Montag verschieben. |
| **Vorangehend** | Sa/So auf den vorherigen Freitag verschieben. |
| **Nächster** | Samstag → Freitag, Sonntag → Montag. |
| **Modifiziert folgend** | Nächster Montag, außer er fällt in den nächsten Monat – dann vorheriger Freitag. |

<figure><img src="../../../.gitbook/assets/due-date-weekend-convention-20261207-de.png" alt="Liste der Wochenend-Konvention mit den fünf Optionen Keine, Folgend, Vorangehend, Nächster und Modifiziert folgend"><figcaption><p>Die Optionen der Wochenend-Konvention</p></figcaption></figure>

Wählen Sie die Konvention, die zu Ihrem Zahllauf oder Ihren Verträgen passt. Ein früheres Datum (**Vorangehend**) bedeutet, vor dem vertraglichen Datum zu zahlen; ein späteres Datum (**Folgend**) kann bedeuten, nach dem Datum zu zahlen und eine Skontofrist zu verpassen.

### AP-Zuweisungscode

Wählen Sie das **AP-Zuweisungscode-Feld** (Custom Field 1 bis 10, Standard **Custom Field 2**). DocBits kopiert den Wert dieses benutzerdefinierten Feldes unverändert aus dem Stammsatz des zugeordneten Lieferanten in den AP-Zuweisungscode der Rechnung. Mit dem Code lassen sich Rechnungen anschließend automatisch weiterleiten, zum Beispiel an unterschiedliche Genehmiger oder Kreditorengruppen. Mit **Speichern** übernehmen Sie die Auswahl.

Wenn Sie das Feld ändern, stellen Sie sicher, dass die Lieferantenstammdaten den Weiterleitungswert in diesem Feld enthalten; andernfalls bleibt der Code leer oder übernimmt einen falschen Wert.

## Skonto-Überschreibungen

Verwenden Sie **Skonto-Überschreibungen**, um einem Skonto-Code eine eigene Bedeutung zu geben. Tragen Sie den Skonto-Code so ein, wie er auf der Rechnung steht, oder ein Präfix davon (zum Beispiel `143`). Die Zuordnung legt den Prozentsatz und die Anzahl der Tage für den längsten passenden Eintrag fest, sodass ein Eintrag für den vollständigen Code Vorrang vor einem Eintrag für ein kürzeres Präfix hat. Lassen Sie **Prozentsatz** oder **TAGE** leer, um für diesen Teil die Standardauslegung beizubehalten (siehe Unterstützte Formate).

<figure><img src="../../../.gitbook/assets/due-date-discount-overwrites-20261207-de.png" alt="Karte Skonto-Überschreibungen mit einer Tabelle aus Präfix, Prozentsatz und Tagen"><figcaption><p>Die Karte Skonto-Überschreibungen</p></figcaption></figure>

Klicken Sie auf **Mapping hinzufügen**, um eine Zeile mit diesen Feldern hinzuzufügen:

| Feld | Regel |
|------|-------|
| **Präfix** | Erforderlich, bis zu 10 Zeichen. |
| **Prozentsatz** | 0 bis 100. |
| **TAGE** | 0 bis 365. |

<figure><img src="../../../.gitbook/assets/due-date-add-discount-dialog-20261207-de.png" alt="Dialog Skonto-Überschreibung hinzufügen mit den Feldern Präfix, Prozentsatz und TAGE"><figcaption><p>Der Dialog Skonto-Überschreibung hinzufügen</p></figcaption></figure>

Die Tabelle zeigt die Spalten **Präfix**, **Prozentsatz**, **TAGE** und **Aktionen**. Ein Prozentsatz oder eine Anzahl von Tagen von 0 oder weniger bedeutet kein Skonto.

* **Hinzufügen:** Eine neue Zuordnung wirkt sofort.
* **Ändern:** Es gibt keine Bearbeiten-Aktion. Klicken Sie auf **Mapping hinzufügen** und geben Sie dasselbe Präfix erneut ein: Die vorhandene Zeile wird überschrieben.
* **Entfernen:** Öffnen Sie das Zeilenmenü (⋮), wählen Sie **Löschen** und bestätigen Sie.

<figure><img src="../../../.gitbook/assets/due-date-row-menu-delete-20261207-de.png" alt="Zeilenmenü einer Skonto-Zuordnung, das nur den Eintrag Löschen enthält"><figcaption><p>Das Zeilenmenü enthält nur Löschen</p></figcaption></figure>

Zuordnungen gelten nur für Ihre Organisation.

## Zahlungsbedingung-Überschreibungen

<figure><img src="../../../.gitbook/assets/due-date-payment-overwrites-20261207-de.png" alt="Karte Zahlungsbedingung-Überschreibungen mit einer Tabelle aus Code, Fristtyp, Tagen und Beschreibung"><figcaption><p>Die Karte Zahlungsbedingung-Überschreibungen</p></figcaption></figure>

Verwenden Sie **Zahlungsbedingung-Überschreibungen**, um einem Zahlungsbedingungs-Code eine eigene Bedeutung zu geben, zum Beispiel einem Code, der für einen Lieferanten oder Ihr ERP spezifisch ist. DocBits prüft diese Zuordnungen zuerst, vor der Standardauslegung eines Codes. Klicken Sie auf **Mapping hinzufügen**, um eine Zeile mit diesen Feldern hinzuzufügen:

| Feld | Regel |
|------|-------|
| **ERP Code** (Spalte **Code**) | Erforderlich, bis zu 20 Zeichen, wird in Großbuchstaben gespeichert. |
| **Fristtyp** | Siehe Tabelle unten. Standard: Net (Standard). |
| **TAGE** | 0 bis 365 (bei Day of Month: 1 bis 31). |
| **Beschreibung** | Bis zu 100 Zeichen. |

<figure><img src="../../../.gitbook/assets/due-date-add-payment-dialog-20261207-de.png" alt="Dialog Zahlungsbedingung-Mapping hinzufügen mit geöffneter Liste Fristtyp"><figcaption><p>Der Dialog Zahlungsbedingung-Mapping hinzufügen mit der Liste Fristtyp</p></figcaption></figure>

| Fristtyp | Bedeutung |
|---------------|-----------|
| **Net (Standard)** | Fällig nach der angegebenen Anzahl Tage ab dem Rechnungsdatum. |
| **Receipt (Immediate)** | Fällig am Rechnungsdatum. |
| **DOM (Day of Month)** | Fällig an einem festen Tag des Monats (1 bis 31). |
| **EOM (End of Month)** | Fällig am Monatsende plus die angegebenen Tage. |

* **Hinzufügen:** Eine neue Zuordnung wirkt sofort.
* **Ändern:** Es gibt keine Bearbeiten-Aktion. Klicken Sie auf **Mapping hinzufügen** und geben Sie denselben Code erneut ein: Die vorhandene Zeile wird überschrieben.
* **Entfernen:** Öffnen Sie das Zeilenmenü (⋮), wählen Sie **Löschen** und bestätigen Sie.

## Unterstützte Formate

DocBits erkennt die folgenden Zahlungsbedingungs- und Skonto-Codes.

**Unterstützte Zahlungsbedingungs-Formate**

| Format | Beispiel | Bedeutung |
|--------|----------|-----------|
| Infor M3 | `N90`, `N30`, `B28` | Netto 90 / 30 / 28 Tage |
| Infor M3 | `NET` | Zahlbar bei Erhalt |
| Infor M3 | `M20` | 20. des Monats (dieser Monat, wenn das Rechnungsdatum vor dem 20. liegt, sonst der nächste Monat) |
| Infor M3 | `E15`, `EOM` | Monatsende + 15 Tage; Monatsende |
| Infor ERP / SAP | `030`, `30` | Netto 30 Tage |
| Reversed | `14N`, `30N`, `15E` | Netto 14 / 30 Tage; Monatsende + 15 Tage |
| Text-Codes | `REC`, `DUE`, `COD`, `CIA`, `ZRO`, `PRO`, `CIP`, `IC1`, `IRC` | Zahlbar bei Erhalt |

Platzhalterwerte wie `-`, `XXX`, `ZZZ`, `TBD` und `PND` werden ignoriert.

**Skonto-Format**

Die Ziffern vor den letzten beiden sind der Skonto-Prozentsatz, die letzten beiden Ziffern sind die Tage, innerhalb derer gezahlt werden muss. Die eingebauten Sonderpräfixe sind `5` = 0,5 %, `8` = 10 % und `9` = kein Skonto.

| Code | Bedeutung |
|------|-----------|
| `210` | 2 % Skonto bei Zahlung innerhalb von 10 Tagen |
| `314` | 3 % Skonto bei Zahlung innerhalb von 14 Tagen |
| `510` | 0,5 % Skonto bei Zahlung innerhalb von 10 Tagen |
| `545` | 0,5 % Skonto bei Zahlung innerhalb von 45 Tagen |
| `0` | Kein Skonto |

**Passende Anleitungen** · [Dokumentenverarbeitung](README.md)
