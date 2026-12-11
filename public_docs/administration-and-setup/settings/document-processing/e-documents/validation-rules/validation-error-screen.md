# Die Fehleransicht einer abgelehnten E-Rechnung

Öffnen Sie die Rechnung im Dashboard und lesen Sie den Code auf der rechten Seite. Er hilft Ihnen zu entscheiden, ob der Lieferant die Rechnung ändern muss oder ob DocBits die Prüfung nicht abschließen konnte.


Eine fachlich zurückgewiesene Rechnung hat einen eigenen E-Rechnungsstatus. Im Dashboard sehen Sie den Grund, wenn Sie den Mauszeiger über das Statussymbol bewegen. Ob die Prüfung die Verarbeitung anhält, hängt von den [Einstellungen des Dokumenttyps](validation-per-document-type.md) ab.

## Beispiel 1: Die XML-Datei ist beschädigt

Ein Lieferant sendet eine XML-Datei, in der ein schließendes Tag nicht zum öffnenden Tag passt. Die Datei kann nicht gelesen werden, daher stoppt DocBits bei der ersten Prüfung, **L1 · XML-Wohlgeformtheit**.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-xml-malformed-de.png" alt="Die Fehleransicht für eine beschädigte XML-Datei. Die fehlerhafte Zeile ist im XML markiert."><figcaption><p>Die Fehleransicht für eine beschädigte XML-Datei. Die fehlerhafte Zeile ist im XML markiert.</p></figcaption></figure>

Die Ansicht hat zwei Seiten:

* **Links: die XML-Datei.** DocBits zeigt die Datei mit Zeilennummern. Die Zeile mit dem Problem ist rot markiert. Mit den Schaltflächen über der Datei kopieren Sie das XML oder öffnen es in einem neuen Tab.
* **Rechts** sehen Sie `XML-PARSE` und die betroffene Prüfung. Das XML ließ sich nicht lesen. Die Geschäftsregeln konnten daher nicht laufen.

Wählen Sie **Validierungs-Details anzeigen**, um den vollständigen [Prüfbericht](validation-report.md) zu öffnen.

<figure><img src="../../../../../.gitbook/assets/einvoice-report-xml-malformed-de.png" alt="Der Bericht zur beschädigten Datei: ein Fehler auf Ebene 1 Syntax, mit der technischen Meldung und der Position"><figcaption><p>Der Bericht zur beschädigten Datei: ein Fehler auf Ebene 1 Syntax, mit der technischen Meldung und der Position</p></figcaption></figure>

Der Bericht nennt die genaue Position (hier Zeile 5, Spalte 4081) und gibt die technische Meldung des XML-Parsers wieder. Wählen Sie **Im XML anzeigen**, um zu dieser Zeile zu springen. Der Hinweis **So beheben Sie den Fehler** sagt Ihnen, dass Sie den Absender um eine korrigierte Datei bitten sollen.

## Beispiel 2: Die Rechnung verstößt gegen eine Geschäftsregel

Das XML ist in Ordnung, aber ein Pflichtfeld fehlt. Zum Beispiel kann der Verkäufer nicht identifiziert werden, weil die Rechnung weder eine Verkäufer-Kennung, noch eine Registrierungskennung, noch eine Umsatzsteuer-Kennung enthält (Regel `BR-CO-26`). Die Lösung: Bitten Sie den Lieferanten um eine Rechnung, die mindestens eine davon enthält.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-view-de.png" alt="Die Fehleransicht für einen Geschäftsregel-Fehler: die Ebene L3 · Business Rules, der Regelcode und ein nächster Schritt"><figcaption><p>Die Fehleransicht für einen Geschäftsregel-Fehler: die Ebene L3 · Business Rules, der Regelcode und ein nächster Schritt</p></figcaption></figure>

Hier nennt die Karte die Ebene **L3 · Geschäftsregeln** und den Code `BR-CO-26`. Der Bericht listet alle Befunde der Rechnung auf, siehe [Prüfbericht](validation-report.md).

## Wenn DocBits das Dokument nicht prüfen konnte

Nicht jeder Fehler ist eine Zurückweisung. Kann der Validator die Datei überhaupt nicht lesen, beginnt die Meldung mit _could not check this document_ (die Meldung erscheint in der Oberfläche auf Englisch) und nennt die Prüfung, an der sie gestoppt ist, zum Beispiel `XML-PARSE` bei einer beschädigten XML-Datei oder `PDF-UNREADABLE` bei einem PDF, das sich nicht öffnen lässt. DocBits zeigt dieselbe Erklärungskarte wie bei einer zurückgewiesenen Rechnung, mit dem Namen der Prüfung, dem Code und der technischen Meldung.

Bei einem technischen Abbruch bleibt die fachliche Prüfung offen.

* Ist ein XML-Tag beschädigt, bitten Sie den Absender um eine korrigierte Datei. Ein Neustart kann den Inhalt nicht reparieren.
* Lässt sich die Datei öffnen und vermuten Sie eine vorübergehende Störung, wählen Sie **Verarbeitung neu starten**. Tritt der Fehler erneut auf, geben Sie Ihrer Administration den [Fehlercode](validation-findings.md) und den Prüfzeitpunkt.

## Die Next-step-Box und die Schaltflächen

Bei einer ungültigen E-Rechnung führt die Seite mit einer Box **Nächster Schritt** ein, die die Aktion enthält, die in diesem Fall hilft. **Ablehnen**, die Downloads und der Ausdruck sind unter [Nächster Schritt und Dokument ablehnen](validation-next-step-and-reject.md) beschrieben.

Unter der Box stehen diese Schaltflächen:

| Schaltfläche | Was sie bewirkt |
| --- | --- |
| **Verarbeitung neu starten** | Führt die Verarbeitung des Dokuments erneut aus, zum Beispiel nachdem Sie eine Einstellung geändert haben; die Prüfung verwendet die aktuellen Einstellungen. Ein Neustart einer unveränderten Datei scheitert auf dieselbe Weise. |
| **DocFlow anzeigen** | Zeigt den Workflow des Dokuments. |
| **Kopierdetails** | Kopiert die Fehlerdetails, zum Beispiel für eine Nachricht an Ihren Administrator. |
| **Ticket erstellen** | Öffnet ein Support-Ticket mit den Fehlerdetails. |

Wählen Sie **Technische Details anzeigen** auf der Karte, um die technischen Rohinformationen zu sehen.

## Was Sie als Nächstes tun

* Bei einem fachlichen Fehler bitten Sie um eine korrigierte Rechnung oder [lehnen das Dokument ab](validation-next-step-and-reject.md).
* Warnungen allein blockieren die Rechnung nicht. Prüfen Sie vor der Freigabe, ob eine Warnung auf ein fehlendes Regelwerk hinweist.

## Verwandte Seiten

* [Prüfbericht](validation-report.md): alle Befunde, Ebene für Ebene.
* [Nächster Schritt und Dokument ablehnen](validation-next-step-and-reject.md)
* [Prüfung je Dokumenttyp](validation-per-document-type.md): Prüfung einschalten und Blockierung festlegen.
