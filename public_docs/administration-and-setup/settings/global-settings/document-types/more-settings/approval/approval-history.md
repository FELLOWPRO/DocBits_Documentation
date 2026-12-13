# Genehmigungsverlauf

Der Genehmigungsverlauf zeigt, wie ein Dokument den [Genehmigungsworkflow](README.md) durchlaufen hat: wer es wann und mit welcher Notiz genehmigt oder abgelehnt hat. Er beantwortet die Audit-Frage „Wer hat dieses Dokument freigegeben?“ direkt im Dokument, ohne in Protokollen zu suchen.

## Was Benutzer sehen

Bei eingeschalteter Option bieten der Genehmigungsbildschirm und die Feldvalidierung den Genehmigungsverlauf des Dokuments an. Er ist eine Zeitleiste mit einem Eintrag je Entscheidung:

* der Name des Prüfers, mit der Gruppe, der das Dokument zugewiesen war,
* Datum und Uhrzeit der Entscheidung,
* eine Kennzeichnung **Approved** oder **Rejected** (Ablehnungen werden rot dargestellt),
* die Notiz, die der Prüfer eingegeben hat, falls vorhanden.

Bei einem Workflow mit mehr als einem Genehmiger zeigen die Einträge die Abfolge der Entscheidungen. Ein Dokument ohne Entscheidung zeigt **No approval history available**.

## Den Verlauf einschalten

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Wählen Sie auf der Karte des Dokumenttyps, zum Beispiel **Rechnung**, das **Zahnrad-Symbol**, um **Weitere Einstellungen** zu öffnen.

   <figure><img src="../../../../../../.gitbook/assets/dbdc567-invoice-card-native-de-20261103.png" alt="Seite Dokumenttypen mit einer Karte Rechnung und dem Zahnrad-Symbol für Weitere Einstellungen"><figcaption><p>Öffnen Sie Weitere Einstellungen bei dem Dokumenttyp, dessen Genehmigungsworkflow Sie prüfen möchten.</p></figcaption></figure>

3. Klappen Sie **Genehmigung & Ablehnung** auf und schalten Sie **Genehmigungsverlauf** ein. Der Schalter ist getrennt von **Erste Genehmigung**, **Zweite Genehmigung** und **Genehmigungsstempel**, sodass Sie den Verlauf ohne Stempel anzeigen können und umgekehrt.

   <figure><img src="../../../../../../.gitbook/assets/dbdc560-567-approval-panel-native-de-20261103.png" alt="Karte Genehmigung und Ablehnung mit dem Schalter Genehmigungsverlauf neben den übrigen Genehmigungsoptionen"><figcaption><p>Der Schalter Genehmigungsverlauf in der Karte Genehmigung &#x26; Ablehnung.</p></figcaption></figure>

Die Einstellung gilt für einen Dokumenttyp. Klären Sie, wer die Entscheidungen sehen darf, bevor Sie sie einschalten, denn der Verlauf ist für Benutzer sichtbar, die die Genehmigungsansicht des Dokuments öffnen können.

## Das Ergebnis prüfen

Genehmigen oder lehnen Sie ein Testdokument dieses Typs ab, öffnen Sie seine Genehmigungsansicht und vergleichen Sie den Verlauf mit Ihrem Vorgehen: Prüfer, Zeit und Notiz. Ist kein Verlauf sichtbar, prüfen Sie den Dokumenttyp, den Stand des Workflows, den Schalter und die Anzeigeberechtigungen.

**Wer hat bereits entschieden?** · [Freigabe und Workflow](../../../../../../practice/50-cases.md#set-5)
