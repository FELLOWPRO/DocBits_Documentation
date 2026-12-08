# Die Fehleransicht einer abgelehnten E-Rechnung

Diese Seite richtet sich an alle, die Rechnungen bearbeiten; Administratoren sehen hier, was ihre Benutzer sehen, wenn eine Prüfung fehlschlägt. Sie gehört hierher, weil ihr Inhalt von den Validierungseinstellungen des Dokumenttyps abhängt.

Wenn Sie eine fehlerhafte E-Rechnung hochladen, geht sie in DocBits nicht verloren. Das Dokument erhält den Status **Fehler**, und die Fehleransicht sagt Ihnen, was falsch ist, wo und was Sie als Nächstes tun können. Diese Seite zeigt zwei Beispiele: eine XML-Datei, die nicht wohlgeformt ist, und eine Rechnung, die gegen eine Geschäftsregel verstößt.

> Eine Rechnung erhält den Status **Fehler** nur, wenn die Prüfung für ihren Dokumenttyp **eingeschaltet** und **blockierend** ist. Siehe [Prüfung je Dokumenttyp](validation-per-document-type.md).

Eine E-Rechnung, die der Validator zurückgewiesen hat, trägt ihren eigenen E-Rechnungs-Validierungsstatus anstelle eines einfachen **Fehler**. Das Statusabzeichen im Dashboard ergänzt einen Tooltip, der den Grund für den Stopp des Dokuments nennt, sodass Sie eine zurückgewiesene Rechnung beim Filtern der Dokumentliste von anderen Fehlern unterscheiden können. Die Fehleransicht und der Bericht unten sind in beiden Fällen gleich.

## Beispiel 1: Die XML-Datei ist beschädigt

Ein Lieferant sendet eine XML-Datei, in der ein schließendes Tag nicht zum öffnenden Tag passt. Die Datei kann nicht gelesen werden, daher stoppt DocBits bei der ersten Prüfung, **L1 · XML-Wohlgeformtheit**.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-xml-malformed-de.png" alt="Die Fehleransicht für eine beschädigte XML-Datei. Die fehlerhafte Zeile ist im XML markiert."><figcaption><p>Die Fehleransicht für eine beschädigte XML-Datei. Die fehlerhafte Zeile ist im XML markiert.</p></figcaption></figure>

Die Ansicht hat zwei Seiten:

* **Links: die XML-Datei.** DocBits zeigt die Datei mit Zeilennummern. Die Zeile mit dem Problem ist rot markiert. Mit den Schaltflächen über der Datei kopieren Sie das XML oder öffnen es in einem neuen Tab.
* **Rechts: die Erklärung.** Die Karte **Abgelehnt durch** nennt die Prüfung, die die Datei gestoppt hat (hier **L1 · XML-Wohlgeformtheit**), und den Regelcode (hier `XML-PARSE`). Darunter sehen Sie einen Titel in verständlicher Sprache (_XML ist nicht wohlgeformt_), eine kurze Erklärung und den Block **Nächster Schritt**.

Wählen Sie **Validierungs-Details anzeigen**, um den vollständigen [Prüfbericht](validation-report.md) zu öffnen.

<figure><img src="../../../../../.gitbook/assets/einvoice-report-xml-malformed-de.png" alt="Der Bericht zur beschädigten Datei: ein Fehler auf Ebene 1 Syntax, mit der technischen Meldung und der Position"><figcaption><p>Der Bericht zur beschädigten Datei: ein Fehler auf Ebene 1 Syntax, mit der technischen Meldung und der Position</p></figcaption></figure>

Der Bericht nennt die genaue Position (hier Zeile 5, Spalte 4081) und gibt die technische Meldung des XML-Parsers wieder. Wählen Sie **Im XML anzeigen**, um zu dieser Zeile zu springen. Der Hinweis **So beheben Sie den Fehler** sagt Ihnen, dass Sie den Absender um eine korrigierte Datei bitten sollen.

## Beispiel 2: Die Rechnung verstößt gegen eine Geschäftsregel

Das XML ist in Ordnung, aber ein Pflichtfeld fehlt. Zum Beispiel kann der Verkäufer nicht identifiziert werden, weil die Rechnung weder eine Verkäufer-Kennung, noch eine Registrierungskennung, noch eine Umsatzsteuer-Kennung enthält (Regel `BR-CO-26`). Die Lösung: Bitten Sie den Lieferanten um eine Rechnung, die mindestens eine davon enthält.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-view-de.png" alt="Die Fehleransicht für einen Geschäftsregel-Fehler: die Ebene L3 · Business Rules, der Regelcode und ein nächster Schritt"><figcaption><p>Die Fehleransicht für einen Geschäftsregel-Fehler: die Ebene L3 · Business Rules, der Regelcode und ein nächster Schritt</p></figcaption></figure>

Hier nennt die Karte die Ebene **L3 · Geschäftsregeln** und den Code `BR-CO-26`. Der Bericht listet alle Befunde der Rechnung auf, siehe [Prüfbericht](validation-report.md).

## Wenn DocBits das Dokument nicht prüfen konnte

Nicht jeder Fehler ist eine Zurückweisung. Kann der Validator die Datei überhaupt nicht lesen, beginnt die Meldung mit _could not check this document_ (die Meldung erscheint in der Oberfläche auf Englisch) und nennt die Prüfung, an der sie gestoppt ist, zum Beispiel `XML-PARSE` bei einer beschädigten XML-Datei oder `PDF-UNREADABLE` bei einem PDF, das sich nicht öffnen lässt. DocBits zeigt dieselbe Erklärungskarte wie bei einer zurückgewiesenen Rechnung, mit dem Namen der Prüfung, dem Code und der technischen Meldung.

Das ist ein technischer Fehlschlag, kein Urteil über die Rechnung:

* DocBits markiert das Dokument nicht als zurückgewiesen.
* Ein Neustart kann gelingen, weil die Ursache im Lesen der Datei liegen kann. Wählen Sie **Verarbeitung neu starten**, bevor Sie den Absender um eine neue Rechnung bitten.
* Erscheint nach einem Neustart derselbe Code erneut, senden Sie die Datei und den Code an Ihren Administrator.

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

* **Fehler:** Bitten Sie den Absender um eine korrigierte Rechnung oder [lehnen Sie das Dokument ab](validation-next-step-and-reject.md). Eine korrigierte Rechnung ist ein neues Dokument.
* **Nur Warnungen:** Das Dokument ist nicht blockiert. Sie können fortfahren.

## Verwandte Seiten

* [Prüfbericht](validation-report.md): alle Befunde, Ebene für Ebene.
* [Nächster Schritt und Dokument ablehnen](validation-next-step-and-reject.md)
* [Prüfung je Dokumenttyp](validation-per-document-type.md): Prüfung einschalten und Blockierung festlegen.
