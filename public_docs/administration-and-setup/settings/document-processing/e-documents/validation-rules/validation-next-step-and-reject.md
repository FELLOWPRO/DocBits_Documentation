# Nächster Schritt und Dokument ablehnen

Mit **Dokument ablehnen** setzen Sie den Status des Dokuments und speichern Ihre Begründung. Diese Aktion sendet keine E-Mail. Prüfen Sie vor einer separaten Nachricht, ob bereits die automatische [Lieferantenbenachrichtigung](../notification-routing.md) ausgelöst wurde.

## Was als Nächstes zu tun ist

<figure><img src="../../../../../.gitbook/assets/einvoice-report-next-step-de.png" alt="Gesamtbewertung, nächster Schritt und Schaltflächen am Ende des Prüfberichts"><figcaption><p>Gesamtbewertung, nächster Schritt und Schaltflächen am Ende des Prüfberichts</p></figcaption></figure>

Die **Gesamtbewertung** sagt in einem Satz, ob die Rechnung konform ist. Der Block **Nächster Schritt** sagt Ihnen, was zu tun ist:

| Ergebnis | Nächster Schritt |
| --- | --- |
| Fachlicher Fehler | Bitten Sie den Absender um eine korrigierte Rechnung. Verarbeiten Sie diese als neues Dokument. |
| Prüfung unvollständig | Prüfen Sie den [Fehlercode](validation-findings.md), bevor Sie den Lieferanten um eine Korrektur bitten. |
| Nur Warnungen | Die Rechnung kann weiterlaufen. Klären Sie Hinweise auf ausgelassene Prüfungen vor der Freigabe. |

Die Schaltflächen am Ende des Berichts:

* **Dokument ablehnen**: öffnet den Dialog zum Ablehnen (siehe unten).
* **Bericht (HTML)** und **Bericht (XML)**: laden den Bericht herunter, zum Beispiel um ihn an den Lieferanten zu senden.
* **Schließen** (oder **Zurück zum Dokument**): zurück zum Dokument.

## Ein Dokument ablehnen

<figure><img src="../../../../../.gitbook/assets/einvoice-reject-dialog-de.png" alt="Der Dialog zum Ablehnen: Die Begründung wird aus den Fehlern im Bericht übernommen und kann bearbeitet werden."><figcaption><p>Die Begründung wird aus den Fehlern im Bericht übernommen. Sie können sie bearbeiten.</p></figcaption></figure>

1. Wählen Sie im Bericht **Dokument ablehnen**.
2. Prüfen Sie die **Begründung**. DocBits übernimmt sie aus den Fehlern im Bericht. Sie können den Text bearbeiten.
3. Wählen Sie **Dokument ablehnen**, um zu bestätigen. Der Status wechselt zu **Abgelehnt**. Die Begründung wird als Notiz gespeichert, und der Prüfbericht bleibt beim Dokument.

Wählen Sie **Abbrechen**, um das Dokument unverändert zu lassen.

> **Dokument ablehnen** sehen nur Benutzer, die Dokumente bearbeiten dürfen. Die Schaltfläche ist ausgeblendet, wenn das Dokument bereits abgelehnt oder abgeschlossen ist.

## Aus der Fehleransicht ablehnen

Die [Fehleransicht](validation-error-screen.md) bietet dieselbe Aktion als **Ablehnen** im Block **Nächster Schritt** an. Der Dialog nennt die Datei, den Verkäufer und die Rechnungsnummer und teilt mit, dass das Dokument den Status **Abgelehnt** mit einer Notiz in seinem Verlauf erhält und dass der Lieferant nicht informiert wird. Er fragt nach einer Begründung und wird mit **Reject now** bestätigt. Schlägt etwas fehl, erscheint die Meldung im Dialog und Sie können es erneut versuchen. Der Block bietet außerdem **Download invoice XML** (die Datei so, wie sie empfangen wurde, zum Beispiel um sie an den Lieferanten zurückzusenden) und **Print report**.
