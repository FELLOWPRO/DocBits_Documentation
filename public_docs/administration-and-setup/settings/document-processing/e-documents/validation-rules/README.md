# E-Rechnungs-Prüfung

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/einvoice-validation/v1/de.mp4" %}

Ihre Rechnung läuft weiter, obwohl der [Prüfbericht](validation-report.md) einen Fehler zeigt? Sehen Sie zuerst unter [Prüfung je Dokumenttyp](validation-per-document-type.md) nach. Ist **Blockierend** ausgeschaltet, speichert DocBits den Befund und verarbeitet die Rechnung weiter.

## Was prüft DocBits mit den KoSIT-Regeln?

Bei einer XRechnung liest DocBits die XML-Datei. Bei ZUGFeRD und Factur-X steckt das XML meist in einer PDF-Datei. In diesem Fall prüft DocBits auch das PDF-Format und die Einbettung des Anhangs. Ein gewöhnlicher PDF-Scan ohne Rechnungs-XML durchläuft diese E-Rechnungsprüfung nicht.

DocBits verwendet XML-Schemata und Geschäftsregeln aus der [KoSIT-Konfiguration für XRechnung](https://github.com/itplr-kosit/validator-configuration-xrechnung). Welche Regeln zur Rechnung passen, hängt vom Format und vom angegebenen Profil ab.

| Was liegt vor? | Worauf Sie im Bericht achten sollten |
| --- | --- |
| XRechnung als UBL oder CII | UBL und CII sind zwei XML-Formate. Neben den europäischen Regeln der EN 16931 gelten für XRechnung deutsche Vorgaben, etwa `BR-DE-15` zur Käuferreferenz. |
| ZUGFeRD oder Factur-X | Prüfen Sie das Profil im XML. Eine zusätzliche XRechnung-Regel kann bei **EN 16931** oder **EXTENDED** als Warnung erscheinen, obwohl sie eine XRechnung stoppen würde. |
| Eigene Vorgaben Ihrer Organisation | DocBits prüft zum Beispiel die IBAN und berücksichtigt Ihre Rundungstoleranz. Die Spalte **Ihre Organisation** zeigt, wo Sie einen Schweregrad geändert haben. |

Unter **Regelwerke** sehen Sie, welche Fassung DocBits für dieses Dokument verwendet hat. Wenn eine Prüfung ausfiel, lesen Sie den [Hinweis zum Fehlercode](validation-findings.md), bevor Sie die Rechnung freigeben. Für eine zugelassene Version kann das passende Regelwerk fehlen.

## So richten Sie die Prüfung ein

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → E-Dokumente → E-Rechnungs-Prüfung**. Nur Organisationsadministratoren können die Einstellungen ändern.

1. Aktivieren Sie die Prüfung für den gewünschten Dokumenttyp. Lassen Sie **Blockierend** für einen ersten Test ausgeschaltet.
2. Wählen Sie im [Validierungs-Setup](validation-setup.md) ein Profil oder beantworten Sie die [zwölf Detailfragen](validation-questions.md). Prüfen Sie vor dem Speichern noch einmal, ob das Profil die Blockierung oder die Lieferantenbenachrichtigung einschaltet.
3. Testen Sie mit einer bekannten Rechnung und einer fehlerhaften Kopie in einer Testumgebung. Schalten Sie dabei die [Lieferantenbenachrichtigung](../notification-routing.md) aus. Vergleichen Sie beide Berichte, bevor Sie die Blockierung einschalten.

## Beispiel aus der Rechnungsprüfung

Der Bericht zeigt `BR-CO-26`. Öffnen Sie den Befund und wählen Sie **Im XML anzeigen**. Suchen Sie nach der Verkäuferkennung, der Registrierungsnummer oder der Umsatzsteuer-ID des Verkäufers. Fehlen alle drei, bitten Sie den Lieferanten, eine davon in der XML-Datei zu ergänzen und die Rechnung erneut zu senden. Ein Eintrag im sichtbaren PDF allein reicht dafür nicht.

Wenn Sie die Lieferantenrechnung manuell [ablehnen](validation-next-step-and-reject.md), speichert DocBits die Begründung am Dokument. Ob DocBits den Lieferanten schon bei der automatischen Prüfung benachrichtigt, legen Sie separat fest.

## Einstellungen und Prüfbericht



<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-de.png" alt="Seite E-Rechnungs-Prüfung, Tab Regeln und Richtlinie, mit der Tabelle Prüfung je Dokumenttyp und den Schaltern Aktiviert und Blockierend"><figcaption><p>Prüfung und Blockierung je Dokumenttyp.</p></figcaption></figure>

Auf dem Tab **Regeln und Richtlinie** ändern Sie die Prüfung. Öffnen Sie **Änderungsprotokoll**, um eine frühere Änderung nachzuvollziehen. Für bereits extrahierte Dokumentfelder gibt es eigene **Data Validation Rules**.

| Thema | Was es bewirkt | Für wen |
| --- | --- | --- |
| [Validierungs-Setup und akzeptierte Versionen](validation-setup.md) | Der Einrichtungsassistent, die akzeptierten XRechnung-Versionen, die akzeptierten Profile und was die einzelnen Schweregrade bedeuten. | Organisationsadministratoren |
| [Regel-Schweregrade](validation-rule-severities.md) | Die Regeltabelle: den Schweregrad jeder Regel für Ihre Organisation ändern. | Organisationsadministratoren |
| [Prüfung je Dokumenttyp](validation-per-document-type.md) | Prüfung einschalten (**Aktiviert**) und entscheiden, ob eine fehlgeschlagene Prüfung das Dokument stoppt (**Blockierend**). Jede Änderung braucht eine Bestätigung. | Organisationsadministratoren |
| [Änderungsprotokoll](validation-change-log.md) | Jede Änderung der Einstellungen: wann, wer, welche Regel, von → nach. | Organisationsadministratoren |
| [Die Fehleransicht einer abgelehnten E-Rechnung](validation-error-screen.md) | Was Sie sehen, wenn Sie ein fehlerhaftes XML hochladen: die Erklärung, die fehlerhafte Zeile und der nächste Schritt. | Alle, die Rechnungen bearbeiten |
| [Prüfbericht](validation-report.md) | Was ein Benutzer sieht, wenn eine Rechnung fehlschlägt: die Befunde in verständlicher Sprache. Er öffnet sich aus dem Dokument, nicht von dieser Seite aus. | Alle, die Rechnungen bearbeiten |
| [Nächster Schritt und Dokument ablehnen](validation-next-step-and-reject.md) | Was nach dem Lesen des Berichts zu tun ist, Downloads des Berichts und **Dokument ablehnen**. | Alle, die Rechnungen bearbeiten |
