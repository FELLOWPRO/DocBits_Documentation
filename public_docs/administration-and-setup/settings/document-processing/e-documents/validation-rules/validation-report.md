# Prüfbericht

Wenn DocBits eine E-Rechnung ablehnt, können Sie genau nachlesen, warum. Der **Prüfbericht** listet jeden Befund in verständlicher Sprache auf, sagt Ihnen, was zu korrigieren ist, und zeigt den nächsten Schritt. Sie öffnen ihn am Dokument, nicht in den Einstellungen. Die Ansicht, in der Sie ihn finden, ist beschrieben unter [Die Fehleransicht einer abgelehnten E-Rechnung](validation-error-screen.md).

Diese Seite richtet sich an Personen, die Rechnungen bearbeiten. Administratoren legen die Regeln auf der Seite [E-Rechnungs-Prüfung](./) fest und wählen je Dokumenttyp, ob eine fehlgeschlagene Prüfung die Rechnung blockiert, siehe [Prüfung je Dokumenttyp](validation-per-document-type.md).

## Wann ein Dokument einen Fehler erhält

Ist die Prüfung für den Dokumenttyp **eingeschaltet** und **blockierend**, erhält eine Rechnung mit einem blockierenden Befund den Status **Fehler**. Eine Rechnung, die der Validator selbst zurückgewiesen hat, trägt stattdessen den eigenen E-Rechnungs-Validierungsstatus, siehe [Die Fehleransicht einer abgelehnten E-Rechnung](validation-error-screen.md). Öffnen Sie das Dokument über das Dashboard. Die Fehleransicht zeigt links das XML und rechts den Grund.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-view-de.png" alt="Die Fehleransicht: das XML der Rechnung und der erste blockierende Befund mit einem nächsten Schritt. Beispielrechnung mit fiktiven Namen."><figcaption><p>Die Fehleransicht: das XML der Rechnung und der erste blockierende Befund mit einem nächsten Schritt. Beispielrechnung mit fiktiven Namen.</p></figcaption></figure>

Die Karte rechts nennt die Ebene, die die Rechnung abgelehnt hat (zum Beispiel **L3 · Geschäftsregeln**), den Regelcode (zum Beispiel `BR-CO-26`), eine kurze Erklärung und einen **Nächster Schritt**. Wählen Sie **Validierungs-Details anzeigen**, um den vollständigen Bericht zu öffnen.

## Den Bericht lesen

<figure><img src="../../../../../.gitbook/assets/einvoice-report-top-de.png" alt="Der Anfang des Berichts: Dateiangaben, das Urteil und das Ergebnis je Ebene"><figcaption><p>Der Anfang des Berichts: Dateiangaben, das Urteil und das Ergebnis je Ebene</p></figcaption></figure>

Der Bericht beginnt mit den Fakten zur Datei:

| Feld | Was es zeigt |
| --- | --- |
| **Referenz** | Der Dateiname der Rechnung. |
| **Prüfzeitpunkt** | Wann DocBits die Prüfung ausgeführt hat. Ein gespeicherter Bericht ändert sich später nicht. |
| **Dokumenttyp / Profil** | Das Format der Rechnung, zum Beispiel CII und EN 16931. |
| **Regelwerke** | Die Version der Regelwerke, die DocBits verwendet hat. |
| **Verkäufer** | Der Verkäufer, aus dem XML gelesen. |
| **Nummer / Datum** | Die Rechnungsnummer und das Rechnungsdatum, aus dem XML gelesen. |

Unter den Dateiangaben sehen Sie das **Urteil**, zum Beispiel **Nicht konform**, mit der Anzahl der Fehler, Warnungen und Informationen. Hat Ihre Organisation den Schweregrad einer Regel geändert, zeigt eine zweite Zeile **Schweregrade Ihrer Organisation** die Anzahlen nach den Einstellungen Ihrer Organisation.

> Das Urteil lautet **Abgelehnt** anstelle eines Konformitätsworts, wenn das Dokument in der E-Rechnungs-Validierung zurückgewiesen wurde; das Urteil trägt dann ein Abbruch-Symbol. Der nächste Schritt verweist auf die Fehlerliste. Ein Bericht, dessen Ergebnis nicht lesbar ist, zeigt die Rechnung nie als konform.

### Ergebnis je Ebene

Die Tabelle **Ergebnis je Ebene** zeigt, wie viele Fehler, Warnungen und Hinweise jede Prüfung gefunden hat. Die Prüfungen bauen aufeinander auf:

| Ebene | Was geprüft wird |
| --- | --- |
| **1 Syntax** | Das XML ist wohlgeformt. |
| **2 Schema** | Die Struktur entspricht dem offiziellen XML-Schema. |
| **3 Geschäftsregeln** | Pflichtfelder sind vorhanden und korrekt (Regeln `BR-…`). |
| **4 Übergreifende Prüfregeln** | Felder stimmen miteinander überein, zum Beispiel Summen. |
| **5 CIUS-Regeln (XRechnung)** | Die zusätzlichen deutschen XRechnung-Regeln. |
| **Sonstige Regeln** | Weitere Regeln, zum Beispiel die PEPPOL-Regeln. |
| **Werteprüfungen von DocBits** | Prüfungen, die DocBits ergänzt, zum Beispiel IBAN und USt-IdNr. |

> Bei Rechnungen im Profil EN 16931 oder EXTENDED werden die XRechnung-spezifischen Regeln als **Warnungen** angezeigt, nicht als Fehler.

## Die Befunde

<figure><img src="../../../../../.gitbook/assets/einvoice-report-findings-de.png" alt="Jeder Befund hat einen Code, eine Ebene, einen lesbaren Text und einen Hinweis zur Behebung"><figcaption><p>Jeder Befund hat einen Code, eine Ebene, einen lesbaren Text und einen Hinweis zur Behebung</p></figcaption></figure>

Jeder Befund ist eine Zeile:

* **Pos.** und **Code**: die Position im Bericht und der Regelcode, zum Beispiel `BR-CO-26`.
* **Schweregrad**: **Fehler**, **Warnung** oder **Hinweis**.
* **Ihre Organisation**: der Schweregrad nach den Einstellungen Ihrer Organisation. Ein Strich bedeutet, dass Ihre Organisation den Schweregrad nicht geändert hat.
* **Feld und Text**: das Problem in verständlicher Sprache, das betroffene Feld (zum Beispiel _BT-29 Seller identifier_), die technische Meldung des Validators und **So beheben Sie den Fehler**.
* **Zeile** und **Im XML anzeigen**: Wählen Sie **Im XML anzeigen**, um den Bericht zu schließen und zur Zeile im XML-Viewer zu springen.

DocBits hat verständliche Texte für die häufigsten Regeln. Für eine Regel ohne einen solchen Text zeigt der Bericht die technische Meldung des Validators.

## Mit einem langen Bericht arbeiten

Eine Rechnung kann gegen viele Regeln gleichzeitig verstoßen. Der Bericht hält das Urteil und die Zählwerte in einem festen Kopf fest, während die Befunde scrollen; so sehen Sie immer, was die ganze Rechnung wert ist.

* **Nach Stufe filtern.** Die Filterschaltflächen über den Befunden grenzen die Liste auf Fehler, Warnungen oder Hinweise ein. Auch die Zeilen **Ergebnis je Ebene** wirken als Filter: Wählen Sie eine Stufe, um nur deren Befunde zu sehen.
* **Suchen.** Ein Suchfeld filtert die offene Liste nach Text, zum Beispiel nach einem Regelcode, einem Feldnamen oder einem Wort aus der Meldung.
* **Aufklappen und zuklappen.** Befunde öffnen sich von selbst, wenn sie Fehler sind oder wenn der Bericht höchstens drei Zeilen hat. Für die ganze Liste stehen die Aktionen zum Auf- und Zuklappen bereit; jede Zeile lässt sich zusätzlich einzeln öffnen.
* **Einen Code oder einen XPath kopieren.** Befunde bieten eine Kopieraktion für den Regelcode und für den XPath des fehlerhaften Elements, zum Beispiel für eine Nachricht an Ihren Administrator.
* **Details öffnen, wenn Sie sie brauchen.** Die Dokumentdetails starten zugeklappt. Technische Details wie die Prüfnummer und der XPath bleiben im Befund, während die Zeile selbst den verständlichen Prüfnamen und den Regelcode als Referenz zeigt.
* **An Ihre Stelle zurückkehren.** Wenn Sie **Im XML anzeigen** wählen und den Bericht erneut öffnen, bleiben die offenen Zeilen, der Filter und die Scrollposition so, wie Sie sie verlassen haben.
* **Herunterladen oder drucken.** Die Aktion zum Herunterladen in der Fußzeile des Berichts bietet Drucken und ein PDF sowie die HTML- und XML-Dateien des Berichts. Dateiname, Exportdatum und Seitenzahl erscheinen auf dem PDF.
* **Aus dem Bericht ablehnen.** Die Aktion zum Ablehnen sitzt links in der Fußzeile, getrennt von der Download-Aktion, damit Sie eine Rechnung nicht ablehnen, während Sie das PDF suchen.

Auf einem schmalen Bildschirm, zum Beispiel auf einem Telefon, wird aus jedem Befund eine Karte statt einer Zeile.

## Weiter

* [Nächster Schritt und Dokument ablehnen](validation-next-step-and-reject.md): was Sie nach dem Lesen des Berichts tun.

## Verwandte Seiten

* [E-Rechnungs-Prüfung](./): akzeptierte Versionen, Profile und der Schweregrad jeder Regel.
* [Prüfung je Dokumenttyp](validation-per-document-type.md): Prüfung aktivieren und Blockieren festlegen.
* [Benachrichtigungsrouting](../notification-routing.md): wer welchen Befund bearbeitet.
