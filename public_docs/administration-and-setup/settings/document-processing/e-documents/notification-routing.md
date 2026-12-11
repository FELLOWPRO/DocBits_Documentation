# Benachrichtigungsrouting

<figure><img src="../../../../.gitbook/assets/edoc-notification-routing-20261207-de.png" alt="Seite Benachrichtigungs-Routing mit den fünf Routing-Regeln, dem eingeklappten Bereich Erweitert und den Karten der verfügbaren Agenten"><figcaption><p>Benachrichtigungs-Routing: Routen, der Bereich Erweitert und die verfügbaren Agenten.</p></figcaption></figure>

Wenn der Prüfbericht mehrere Fehler enthält, hängt die Zahl der Benachrichtigungen davon ab, welche Agenten die Fehler bearbeiten.

Öffnen Sie die Seite unter **Einstellungen** → **Dokumentenverarbeitung** → **E-Dokumente** → **Aktionen** (der Seitentitel lautet **Benachrichtigungs-Routing**). Sie wirkt nur, wenn **Eingehende E-Rechnungen validieren** und **Lieferant bei Ablehnung benachrichtigen** in den [E-Dokumente-Einstellungen](README.md) eingeschaltet sind.

DocBits sucht für jeden Fehler oder kritischen Fehler das längste passende Code-Präfix. Eine Regel für `BR-DE-15` hat Vorrang vor `BR-DE-`. Ohne Treffer übernimmt der Standard-Agent.

Pro Prüflauf erhält jeder ausgewählte Agent höchstens einen Auftrag. Drei IBAN-Fehler, die alle beim Banking Bot landen, ergeben einen Auftrag. Kommt ein Steuerfehler für den Tax Bot hinzu, erhält dieser einen eigenen Auftrag.

Prüfen Sie die Benachrichtigung auch dann, wenn **Blockierend** aus ist. Im Modus **Nur protokollieren** entfällt die Nachricht. Die [manuelle Ablehnung](validation-rules/validation-next-step-and-reject.md) versendet selbst keine E-Mail.

## Benachrichtigungs-Routen

Legen Sie fest, wer welche Art von Rechnungsproblem bearbeitet. Alles, was nicht aufgeführt ist, geht an den Standard-Agenten:

| Route | Code-Präfix | Abgedeckte Befunde |
| --- | --- | --- |
| **Geschäftsregeln der EN 16931** | `BR-CO-` | Beispielsweise verlangt [BR-CO-26](https://docs.peppol.eu/poacc/billing/3.0/rules/ubl-tc434/BR-CO-26/) eine Kennung des Verkäufers. |
| **Deutsche Geschäftsregeln** | `BR-DE-` | Befunde zu den deutschen XRechnung-Geschäftsregeln. |
| **IBAN-/Bankverbindungs-Prüfungen** | `VAL-IBAN-` | Befunde zu Zahlungsdaten (IBAN-Prüfsumme, Länge, Land). |
| **Umsatzsteuer** | `VAL-VAT-` | Befunde zu Steuerangaben, etwa einer ausgeschlossenen Reverse-Charge-Rechnung. |
| **Alles andere** | `*` | Der Standard-Rückfall für alles, was oben nicht zutrifft. |

Wählen Sie für jede Route den bearbeitenden Agenten aus dem Dropdown.

* **Zweck:** Das Dropdown bestimmt, welche Nachricht der Lieferant für diese Art von Problem erhält.
* **Wann ändern:** wenn eine Befundfamilie eine spezifischere Nachricht braucht als die allgemeine, zum Beispiel die Bitte um ein korrigiertes Bankkonto bei IBAN-Befunden.
* **Speichern:** Eine Änderung wird sofort gespeichert, sobald Sie einen Agenten auswählen, und eine Bestätigungsmeldung erscheint. Es gibt keine separate Schaltfläche zum Speichern.
* **Standard:** Jede Route verwendet die Standard-Lieferantenbenachrichtigung. Wählen Sie **Standard (Default-Agent)**, wird die Route entfernt, und die Befunde fallen auf den Standard-Agenten zurück.
* **Risiko:** Verweist eine Route auf den falschen Agenten, erhalten Lieferanten eine Nachricht, die nicht zum Problem passt.

## Erweitert (eigene Code-Regeln)

Der Abschnitt **Erweitert (eigene Code-Regeln)** ist standardmäßig eingeklappt. Nutzen Sie ihn, wenn die obigen Routen zu grob sind, zum Beispiel um eine einzelne Regel an einen bestimmten Agenten zu leiten.

1. Klappen Sie **Erweitert (eigene Code-Regeln)** auf.
2. Klicken Sie auf **Eigene Route hinzufügen**.
3. Wählen Sie unter **Wofür gilt diese Route?** eine Regelfamilie oder eine einzelne Regel. Nur wenn Sie ein Code-Präfix brauchen, das nicht in der Liste steht, schalten Sie **Eigenen Präfix eingeben (Experten)** ein und geben das Präfix ein.
4. Wählen Sie den **Agent**.
5. Lassen Sie **Aktiv** eingeschaltet, damit die Route wirkt. Schalten Sie es aus, um die Route zu behalten, ohne sie zu verwenden.
6. Klicken Sie auf **Speichern**.

<figure><img src="../../../../.gitbook/assets/edoc-notification-add-route-20261207-de.png" alt="Der Dialog Route hinzufügen mit Wofür gilt diese Route, dem Schalter für den eigenen Präfix, Agent und Aktiv"><figcaption><p>Der Dialog „Route hinzufügen“, geöffnet über „Eigene Route hinzufügen“ im Bereich „Erweitert (eigene Code-Regeln)“.</p></figcaption></figure>

Eine eigene Route gilt für jeden Befund, dessen Code mit dem gewählten Wert beginnt. Passen mehrere Routen, gewinnt das längste Präfix; eine Route für eine einzelne Regel hat also Vorrang vor einer Familienroute. Ein angehängtes `*` wird ignoriert, und das Präfix `*` allein passt auf jeden Befund. Ohne eigene Routen zeigt der Abschnitt „No custom routes.“. Eigene Routen lassen sich aus der Liste wieder löschen.

{% hint style="warning" %}
Prüfen Sie die Zuordnung, bevor Sie sie ändern: Verweist eine Route auf den falschen Agenten, erhalten Lieferanten eine Nachricht, die nicht zum Problem passt.
{% endhint %}

## Verfügbare Agenten

<figure><img src="../../../../.gitbook/assets/einvoice-notification-agents-de.png" alt="Registry der verfügbaren Agenten"><figcaption><p>Schreibgeschützte Registry der KI-Workforce-Agenten</p></figcaption></figure>

Der Abschnitt **Verfügbare Agenten** ist eine schreibgeschützte Registry der mit Ihrer Installation ausgelieferten KI-Workforce-Agenten. Jede Karte zeigt die Beschreibung des Agenten, den technischen Aufgabennamen und die Befund-Code-Präfixe, die der Agent standardmäßig bearbeitet:

| Agent | Zweck | Standard-Präfixe |
| --- | --- | --- |
| **Standard-Lieferantenbenachrichtigung** | Allgemeine Lieferanten-E-Mail mit Regelcode, Feldname und kurzer Begründung; der Auffang-Agent. | `*` |
| **Banking Bot — IBAN/BIC-Korrekturen** | Vorlage für Zahlungsdaten-Befunde; bittet den Lieferanten um ein korrigiertes Bankkonto, bevor die Rechnung bezahlt werden kann. | `VAL-IBAN-` |
| **Tax Bot — USt-ID-Korrekturen** | Erklärt das länderspezifische Format der USt-IdNr. und bittet den Lieferanten um eine Korrektur. | `VAL-VAT-` |
| **Compliance Bot — KoSIT / B2G** | Compliance-orientierte E-Mail bei Zurückweisungen nach KoSIT XRechnung und EN-16931-Schematron; verweist auf die konkrete Regel. | `BR-DE-`, `BR-CO-` |
