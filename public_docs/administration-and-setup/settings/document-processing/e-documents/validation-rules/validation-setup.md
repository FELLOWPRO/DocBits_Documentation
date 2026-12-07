# Validierungs-Setup und akzeptierte Versionen

Diese Seite erklärt den Setup-Assistenten, die akzeptierten XRechnung-Versionen und die akzeptierten Profile der Seite [E-Rechnungs-Prüfung](./). Nur Organisationsadministratoren können diese Einstellungen ändern.

## Validierungs-Setup

<figure><img src="../../../../../.gitbook/assets/einvoice-setup-versions-de-20261104.png" alt="Akzeptierte XRechnung-Versionen"><figcaption><p>Akzeptierte XRechnung-Versionen.</p></figcaption></figure>

Die Karte **Validation Setup** zeigt Ihr aktuelles Validierungsprofil: das Ergebnis des Setup-Assistenten, zum Beispiel *B2G – Public Sector Receiver* (Rechnungen von Lieferanten an Behörden). Klicken Sie auf **Edit answers**, um den Assistenten erneut auszuführen. Der Assistent fragt nach Ihrer Situation, zum Beispiel ob Sie Rechnungen als öffentlicher Auftraggeber oder als Geschäftskunde erhalten, und legt aus den Antworten den Standard fest, gegen den Ihre Rechnungen validiert werden.

## Akzeptierte XRechnung-Versionen

Die Liste **Accepted XRechnung versions** zeigt jede XRechnung-Version. Markieren Sie die Versionen, die Sie akzeptieren. Eine Rechnung, deren Version nicht markiert ist, wird vor jeder weiteren Prüfung mit dem Finding-Code `VAL-VERSION-NOT-ALLOWED` abgelehnt. Wenn keine Version markiert ist, ist der Filter ausgeschaltet und jede Version wird akzeptiert. Jede Version ist mit **current**, **deprecated** oder **EOL** sowie ihrem Veröffentlichungsdatum gekennzeichnet.

## Akzeptierte Profile

<figure><img src="../../../../../.gitbook/assets/einvoice-profiles-severity-de-20261104.png" alt="Akzeptierte ZUGFeRD- und Factur-X-Profile"><figcaption><p>Akzeptierte ZUGFeRD- und Factur-X-Profile.</p></figcaption></figure>

Wählen Sie über **Accept all** / **Clear** und anschließend **Save**, welche **Profile** Sie akzeptieren (BASIC WL, BASIC, EN 16931 / COMFORT, EXTENDED, XRECHNUNG (CIUS)).

Profile beschreiben, wie viele Daten eine E-Rechnung enthält, von minimal (BASIC WL) bis erweitert (EXTENDED). Akzeptieren Sie die Profile, die Ihre Lieferanten tatsächlich senden und die Ihr Prozess verarbeiten kann, und lassen Sie die anderen abgewählt.

## Schweregrade

Jede Validierungsregel hat einen **Schweregrad (Severity)**, der bestimmt, was beim Auslösen geschieht:

| Schweregrad | Auswirkung |
|-------------|------------|
| **FATAL** | Der Fehler ist so schwerwiegend, dass weitere Prüfungen nicht möglich sind; DocBits beendet daher die aktuelle Prüfstufe. Ob die Prüfung die Dokumentverarbeitung blockiert, hängt zusätzlich von der Einstellung **Blocking** des Dokumenttyps ab. |
| **ERROR** | Ein Validierungsfehler. Bei eingeschaltetem **Blocking** erhält das Dokument den Status **Error**. Das ist getrennt von der manuellen Aktion **Reject document**. |
| **WARNING** | Erscheint im Prüfbericht, das Dokument durchläuft die Pipeline jedoch normal. |
| **INFO** | Ein Hinweis im Prüfbericht. Er blockiert das Dokument nicht. |

### Was der Assistent ändert

Die Karte **Validation Setup** öffnet mit **Edit answers** denselben Assistenten. Der Assistent **ersetzt den gesamten Satz an Schweregrad-Änderungen** Ihrer Organisation, einschließlich jeder Überschreibung, die Sie in der [Regeltabelle](validation-rule-severities.md) vorgenommen haben. DocBits warnt Sie vor dem Speichern. Prüfen Sie den Schritt **Review and apply** sorgfältig und notieren Sie sich vorher Ihre Überschreibungen, wenn Sie sie wiederherstellen möchten.

Weiter: [Regel-Schweregrade](validation-rule-severities.md) und [Prüfung je Dokumenttyp](validation-per-document-type.md).
