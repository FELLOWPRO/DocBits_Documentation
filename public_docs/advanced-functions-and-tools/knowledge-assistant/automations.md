# Automatisierungen

[Eine wiederkehrende Aufgabe testen · Übung mit PDFs und Screenshots](knowledge-transfer.md)

Eine Automatisierung führt eine Aufgabe nach Zeitplan in Ihrem Namen aus. Sie beschreiben, was zu tun ist und wann, und der DocBits-Assistent führt es aus. Das Ergebnis und jede ausstehende Freigabe erreichen Sie als Benachrichtigung oben rechts.

Typische Einsätze: ein Wochenbericht über ablaufende Zertifikate, eine Montagsliste der Verträge, die in den nächsten 90 Tagen enden, eine Übersicht über neue Dokumente einer Wissensbasis.

## Die Liste der Automatisierungen

Öffnen Sie **Company Brain** → **Automatisierungen**. Jede Karte zeigt den Namen, den Zeitplan, zum Beispiel „Jeden Mo um 07:00“, und den Status:

| Status | Bedeutung |
| --- | --- |
| **Pausiert** | Die Automatisierung läuft nicht von selbst. |
| Nächster Lauf mit Uhrzeit | Der nächste geplante Lauf. |
| Beendet | Ein einmaliger Zeitplan, der gelaufen ist. Starten Sie ihn jetzt, oder ändern Sie die Laufzeit, bevor Sie ihn fortsetzen. |

<figure><img src="../../.gitbook/assets/cb-automations-de.png" alt="Reiter Automatisierungen mit Karten von Wochenplänen, jeweils Jeden Mo um 07:00 und als Pausiert gekennzeichnet, und einer Karte Neue Automatisierung"><figcaption><p>Die Liste der Automatisierungen. Die Wochenpläne der Branchenvorlagen beginnen als Pausiert.</p></figcaption></figure>

Jede Karte hat drei Symbole: **jetzt ausführen** (Play), **bearbeiten** (Stift) und **löschen** (Papierkorb). **Jetzt ausführen** fragt nach einer Bestätigung und startet einen zusätzlichen Lauf, ohne den Zeitplan zu ändern.

## Eine Automatisierung aus einem Satz erstellen

1. Wählen Sie **Neue Automatisierung**.
2. Schreiben Sie, was zu tun ist und wann, zum Beispiel: jeden Freitag um 17 Uhr die Aktualisierungen dieser Woche in der Produktwissensdatenbank zusammenfassen.
3. Wählen Sie **Mit Assistent fortfahren**. Der Assistent macht aus dem Text eine Automatisierung. Mit **Manuell konfigurieren** füllen Sie die Felder selbst aus.

<figure><img src="../../.gitbook/assets/cb-automation-describe-de.png" alt="Dialog Aufgabe mit dem Assistenten erstellen mit dem Feld Aufgabenbeschreibung und den Schaltflächen Manuell konfigurieren und Mit Assistent fortfahren"><figcaption><p>Der Dialog „Aufgabe mit dem Assistenten erstellen“.</p></figcaption></figure>

## Die Felder einer Automatisierung

| Feld | Was es tut |
| --- | --- |
| Name | Erscheint in der Liste und in Benachrichtigungen. |
| Aufgabe | Sagen Sie, was zu tun ist, welche Quellen zu nutzen sind und wie das Ergebnis aussehen soll. Nennen Sie die Agenten, die Teile übernehmen sollen, und ihre Teilaufträge. Niemand schaut einem Lauf zu, daher kann der Assistent keine Rückfragen stellen. |
| Zeitplan | Stündlich, täglich, werktags, wöchentlich, monatlich, einmalig oder ein eigener Cron-Ausdruck mit fünf Feldern. Läufe liegen mindestens 5 Minuten auseinander. Die nächsten Läufe werden vorab angezeigt. |
| Zeitzone | Der Zeitplan folgt der Uhr dieser Zeitzone, auch bei Sommerzeit. |
| Zugriff | Nur lesen, Zuerst fragen oder Automatisch. Siehe [Freigaben und Zugriffsstufen](approvals.md). |
| Konversation | Jeder Lauf beginnt ein neues Gespräch, oder alle Läufe teilen ein Gespräch, sodass der Assistent frühere Läufe sieht. |
| Letztes erfolgreiches Ergebnis einbeziehen | Beginnt jedes neue Gespräch mit dem letzten Ergebnis, für schrittweise Zusammenfassungen. |
| Wenn der letzte Lauf noch läuft | Was geschieht, wenn der nächste Lauf fällig ist, der vorige aber noch nicht fertig. |
| Verpasste Läufe | Was mit Läufen geschieht, die ausfielen, während der Dienst stand. |
| Wartezeit auf Freigabe | Ein Lauf, der länger auf eine Freigabe wartet, schlägt fehl. |
| Maximale Laufzeit | Ein Lauf, der länger dauert, wird gestoppt. |
| Aktiviert | Schaltet den Zeitplan ein oder aus. |
| Bei Erfolg benachrichtigen | Benachrichtigt auch, wenn ein Lauf gelingt. Fehler, ausstehende Freigaben und automatische Pausen melden sich immer. |
| Laufmodell | Der integrierte DocBits-Assistent führt jede Automatisierung aus. Sie können ein anderes Chat-Modell wählen oder die Voreinstellung behalten. |

## Automatisierungen der Branchenvorlagen

Jede Branchenvorlage bringt eine Wochenautomatisierung mit, zum Beispiel einen Fristenbericht, mit dem Zeitplan „Jeden Mo um 07:00“. Sie beginnt als **Pausiert**. Sie schalten sie im Editor mit dem Feld „Aktiviert“ ein. Das Ergebnis erscheint im Verlauf des Assistenten. Es gibt keinen E-Mail-Versand.

## Eine Automatisierung löschen

Der Papierkorb stoppt einen laufenden Lauf und löscht die Läufe, die Gespräche und die dauerhaften Freigaben der Automatisierung. Das lässt sich nicht rückgängig machen.

## Grenzen

* Eine Automatisierung stellt während des Laufs niemandem Fragen. Änderungen, die eine Freigabe brauchen, halten sie an und benachrichtigen Sie.
* Die Wochenberichte der Vorlagen sind eine automatische Vorauswahl, keine vollständige Fristenliste. Prüfen Sie die Quellen.
* In unseren Tests lief die Wochenübersicht bei manuellem Start in acht der neun Branchenvorlagen erfolgreich. Wir haben das Ergebnis auf Erfolg und Form geprüft, nicht jede Zeile auf Richtigkeit.
