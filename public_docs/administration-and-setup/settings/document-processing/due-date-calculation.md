# Fälligkeitsberechnung

<figure><img src="../../../.gitbook/assets/core6846-due-date-calculation-de.png" alt="Einstellungen der Fälligkeitsberechnung"><figcaption><p>Einstellungen der Fälligkeitsberechnung</p></figcaption></figure>

Die Seite **Fälligkeitsberechnung** (**Settings → Document Processing → Due Date Calculation**) steuert, wie DocBits Fälligkeitsdaten von Rechnungen, Skonto-Fälligkeitsdaten und Zahlungsbedingungen aus den auf Rechnungen gefundenen Zahlungsbedingungs-Codes berechnet. Der Code `N30` bedeutet zum Beispiel netto 30 Tage; die Wochenend-Einstellung unten entscheidet dann, was passiert, wenn das errechnete Datum auf einen Samstag oder Sonntag fällt. Das Skonto-Fälligkeitsdatum folgt derselben Logik aus den Skontobedingungen (ein Skonto ist ein Preisnachlass bei früher Zahlung).

Die Karte **Invoice Due Date Calculation** enthält die allgemeinen Einstellungen. Speichern Sie Änderungen an diesen Einstellungen über **Speichern** in ihrer Kopfzeile. Darunter finden Sie die Tabellen für Skonto- und Zahlungsbedingungs-Überschreibungen sowie eine Übersicht der unterstützten Formate.

## Berechnete Felder anzeigen

Aktivieren Sie **Berechnete Felder anzeigen**, damit die automatisch berechneten Rechnungsfelder – Fälligkeitsdatum, Skonto-Fälligkeitsdatum, Zahlungsbedingungen und AP-Zuordnungscode – in den Feldeinstellungen sowie als Variablen in der Schnellsuche und in E-Mail-Vorlagen erscheinen. Benutzerdefinierte Dokumenttypen sind nie betroffen.

## Rechnungsfälligkeitsdatum-Berechnung

### Wochenend-Behandlung

Wählen Sie die **Wochenend-Behandlung**, um festzulegen, wie ein Fälligkeitsdatum angepasst wird, das auf einen Samstag oder Sonntag fällt. Dies gilt **sowohl** für das Rechnungsfälligkeitsdatum als auch für das Skonto-Fälligkeitsdatum.

| Konvention | Wirkung |
|------------|---------|
| **Keine** | Kalenderdatum beibehalten (keine Anpassung). |
| **Folgend** | Sa/So auf den nächsten Montag verschieben. |
| **Vorausgehend** | Sa/So auf den vorherigen Freitag verschieben. |
| **Nächste** | Samstag → Freitag, Sonntag → Montag. |
| **Modifiziert Folgend** | Nächster Montag, außer er fällt in den nächsten Monat – dann vorheriger Freitag. |

### AP-Zuordnungscode

Wählen Sie das **AP-Zuordnungscode-Feld**, um den AP-Zuordnungscode der Rechnung aus den Zahlungsbedingungen des Lieferanten zu füllen. Mit dem Code lassen sich Rechnungen anschließend automatisch weiterleiten, zum Beispiel je nach Zahlungsbedingungen an unterschiedliche Genehmiger oder Kreditorengruppen.

## Skonto-Überschreibungen

Verwenden Sie **Skonto-Überschreibungen**, um einem Skonto-Code eine eigene Bedeutung zu geben. Ein **Präfix** ist der Anfang des Codes, wie er auf der Rechnung steht. Die Zuordnung weist diesem Präfix einen Skonto-Prozentsatz und eine Anzahl von Tagen zu, statt der Standardauslegung des Codes (siehe Unterstützte Formate). Klicken Sie auf **Zuordnung hinzufügen**, um eine Zeile mit **Präfix**, **Prozentsatz** und **Tagen** hinzuzufügen. Um eine bestehende Zuordnung zu ändern oder zu entfernen, öffnen Sie das Menü (⋮) ihrer Zeile und wählen Sie **Bearbeiten** oder **Löschen**.

## Zahlungsbedingungs-Überschreibungen

<figure><img src="../../../.gitbook/assets/core6846-payment-term-overwrites-de.png" alt="Zahlungsbedingungs-Überschreibungen"><figcaption><p>Zahlungsbedingungs-Überschreibungen</p></figcaption></figure>

Verwenden Sie **Zahlungsbedingungs-Überschreibungen**, um einem Zahlungsbedingungs-Code eine eigene Bedeutung zu geben, zum Beispiel einem Code, der für einen Lieferanten spezifisch ist. Eine Zeile weist dem Code einen Bedingungstyp, eine Anzahl Tage und eine Beschreibung zu. Klicken Sie auf **Zuordnung hinzufügen**, um eine Zeile mit **Code**, **Bedingungstyp**, **Tagen** und **Beschreibung** hinzuzufügen, und verwenden Sie das Zeilenmenü (⋮), um eine Zuordnung zu **bearbeiten** oder zu **löschen**.

## Unterstützte Formate

<figure><img src="../../../.gitbook/assets/core6846-supported-formats-de.png" alt="Unterstützte Zahlungsbedingungs- und Skonto-Formate"><figcaption><p>Unterstützte Zahlungsbedingungs- und Skonto-Formate</p></figcaption></figure>

DocBits erkennt die folgenden Zahlungsbedingungs- und Skonto-Codes.

**Unterstützte Zahlungsbedingungs-Formate**

| Format | Beispiel | Bedeutung |
|--------|----------|-----------|
| Infor M3 | `N90`, `N30` | Netto 90 / 30 Tage |
| Infor M3 | `NET` | Zahlbar bei Erhalt |
| Infor M3 | `M20` | 20. des Folgemonats |
| Infor M3 | `E15` | Monatsende + 15 Tage |
| Infor ERP / SAP | `030`, `30` | Netto 30 Tage |
| Reversed | `14N`, `30N` | Netto 14 / 30 Tage |
| Text-Codes | `REC`, `DUE`, `COD` | Zahlbar bei Erhalt |

**Skonto-Format** – Skonto-Bedingungen kodieren Frühzahlerrabatte als 3-stellige Codes: die erste Ziffer ist der Skonto-Prozentsatz, die letzten beiden sind die Tage, innerhalb derer gezahlt werden muss.

| Code | Bedeutung |
|------|-----------|
| `210` | 2 % Skonto bei Zahlung innerhalb von 10 Tagen |
| `130` | 1 % Skonto bei Zahlung innerhalb von 30 Tagen |
| `545` | 5 % Skonto bei Zahlung innerhalb von 45 Tagen |
| `0` | Kein Skonto |
