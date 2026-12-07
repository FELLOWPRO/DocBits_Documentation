# Nächster Schritt und Dokument ablehnen

> Einzelne Produkttexte können in dieser Version noch Englisch oder sprachlich fehlerhaft sein. Die Anleitung erklärt die Bedeutung; die Screenshots zeigen die unveränderte Oberfläche.

Nachdem Sie den [Prüfbericht](validation-report.md) gelesen haben, sagt Ihnen der Bericht, was zu tun ist. Sie können das Dokument auch ablehnen.

## Was als Nächstes zu tun ist

<figure><img src="../../../../../.gitbook/assets/einvoice-report-next-step-de.png" alt="Gesamtbewertung, nächster Schritt und Aktionen im Prüfbericht."><figcaption><p>Gesamtbewertung, nächster Schritt und Aktionen im Prüfbericht.</p></figcaption></figure>

Die **Assessment** sagt in einem Satz, ob die Rechnung konform ist. Der Block **Next step** sagt Ihnen, was zu tun ist:

| Ergebnis | Nächster Schritt |
| --- | --- |
| Mindestens ein **Error** | Bitten Sie den Absender um eine korrigierte Rechnung oder lehnen Sie das Dokument ab. Eine korrigierte Rechnung ist ein neues Dokument. |
| Nur **Warnungen** | Sie können mit dem Dokument fortfahren. |

Die Schaltflächen am Ende des Berichts:

* **Reject document**: öffnet den Dialog zum Ablehnen (siehe unten).
* **Report (HTML)** und **Report (XML)**: laden den Bericht herunter, zum Beispiel um ihn an den Lieferanten zu senden.
* **Close** (oder **Back to document**): zurück zum Dokument.

## Ein Dokument ablehnen

<figure><img src="../../../../../.gitbook/assets/einvoice-reject-dialog-de.png" alt="Dialog zum Ablehnen der synthetischen Beispielrechnung. Die Ablehnung wurde abgebrochen."><figcaption><p>Dialog zum Ablehnen der synthetischen Beispielrechnung. Die Ablehnung wurde abgebrochen.</p></figcaption></figure>

1. Wählen Sie im Bericht **Reject document**.
2. Prüfen Sie die **Reason**. DocBits übernimmt sie aus den Fehlern im Bericht. Sie können den Text bearbeiten.
3. Wählen Sie **Reject document**, um zu bestätigen. Der Status wechselt zu **Rejected**. Die Begründung wird als Notiz gespeichert, und der Prüfbericht bleibt beim Dokument.

Wählen Sie **Cancel**, um das Dokument unverändert zu lassen.

## Aus der Fehleransicht ablehnen

Die [Fehleransicht](validation-error-screen.md) bietet dieselbe Aktion als **Reject** im Block **Next step** an. Der Dialog nennt die Datei, den Verkäufer und die Rechnungsnummer und teilt mit, dass das Dokument den Status **Rejected** mit einer Notiz in seinem Verlauf erhält und dass der Lieferant nicht informiert wird. Er fragt nach einer Begründung und wird mit **Reject now** bestätigt. Schlägt etwas fehl, erscheint die Meldung im Dialog und Sie können es erneut versuchen. Der Block bietet außerdem **Download invoice XML** (die Datei so, wie sie empfangen wurde, zum Beispiel um sie an den Lieferanten zurückzusenden) und **Print report**.

> **Reject document** sehen nur Benutzer, die Dokumente bearbeiten dürfen. Die Schaltfläche ist ausgeblendet, wenn das Dokument bereits abgelehnt oder abgeschlossen ist.
