# Dokumentenablauf

Der **Dokumentenablauf (Documents Expiry)** steuert, wie lange DocBits Ihre Dokumente aufbewahrt. Nach dem von Ihnen gewählten Zeitraum löscht DocBits die Dokumente automatisch. Die Einstellungen gelten für die gesamte Organisation und nur Administratoren können sie ändern. Nutzen Sie sie, um Ihre eigenen Aufbewahrungsregeln und Datenschutzanforderungen einzuhalten und die Menge der gespeicherten Daten im Griff zu behalten.

{% hint style="warning" %}
Das Löschen erfolgt automatisch und betrifft jedes Dokument, das älter als der gewählte Zeitraum ist. Es gilt außerdem **rückwirkend**: Wenn Sie einen Zeitraum speichern, werden Dokumente, die bereits älter als dieser Zeitraum sind, beim nächsten Lauf der Bereinigung gelöscht; dieser folgt innerhalb weniger Minuten und warnt nicht vorher. Bei **Dokument löschen nach** gehören dazu auch Dokumente, die sich noch in Bearbeitung befinden, zum Beispiel in Prüfung, in Freigabe oder wartend auf den Export.

Die gelöschten Dokumente werden als gelöscht markiert (Soft Delete). Die Anwendung bietet keine Möglichkeit, sie wiederherzustellen. Stimmen Sie die Zeiträume mit den Fachabteilungen ab, die die Dokumente benötigen, und stellen Sie sicher, dass die exportierte Kopie in Ihrem ERP oder Archiv vollständig ist, bevor Dokumente ablaufen.
{% endhint %}

## Wo Sie die Einstellung finden

**Einstellungen → Dokumentenverarbeitung → Ablauf von Dokumenten**. Die Seite heißt **Allgemeine Dokumenteinstellungen** und enthält eine einklappbare Karte **Ablauf von Dokumenten**, die standardmäßig geöffnet ist. Sie steht nur Administratoren zur Verfügung.

Es gibt keinen Button **Speichern**. Wenn Sie ein Dropdown ändern, wird der Wert sofort gespeichert und die Meldung *Saved Successfully!* erscheint.

<figure><img src="../../../.gitbook/assets/documents-expiry-full-20261207-de.png" alt="Die Seite Allgemeine Dokumenteinstellungen mit der Karte Ablauf von Dokumenten und ihren zwei Einstellungen, Dokument löschen nach (48 Stunden) und Fertiges Dokument löschen nach (4 Wochen)"><figcaption><p>Die beiden Aufbewahrungseinstellungen des Dokumentenablaufs.</p></figcaption></figure>

## Die beiden Einstellungen

| Einstellung | Gilt für |
| --- | --- |
| **Dokument löschen nach** | Dokumente allgemein, in jedem Status. |
| **Fertiges Dokument löschen nach** | Dokumente, die abgeschlossen sind: solche mit dem Status classified, error, export error, e-invoice validation failed oder finished. Dokumente mit dem Status **exported** werden von dieser Einstellung **nicht** erfasst. |

Beide Zeiträume zählen ab dem **Upload** des Dokuments, nicht ab der letzten Änderung oder dem Abschluss. Die beiden Einstellungen sind voneinander unabhängig: Sind beide gesetzt, wird ein abgeschlossenes Dokument gelöscht, sobald es älter ist als der kürzere der beiden Zeiträume.

Nutzen Sie die zweite Einstellung, wenn abgeschlossene Dokumente früher entfernt werden sollen als Dokumente, die sich noch in Bearbeitung befinden. Wählen Sie für jede Einstellung einen Zeitraum im Dropdown:

<figure><img src="../../../.gitbook/assets/documents-expiry-dropdown-20261207-de.png" alt="Das geöffnete Dropdown von Fertiges Dokument löschen nach mit den Einträgen (leer), Standard, 48 Stunden, 1 Woche, 2 Wochen und 4 Wochen; 4 Wochen ist ausgewählt"><figcaption><p>Die verfügbaren Aufbewahrungszeiträume.</p></figcaption></figure>

| Option | Bedeutung |
| --- | --- |
| *(leer)* | Keine automatische Löschung durch diese Einstellung. |
| **Standard** | Keine automatische Löschung durch diese Einstellung. |
| **48 Stunden** | Dokumente werden nach 48 Stunden gelöscht. |
| **1 Woche** | Dokumente werden nach einer Woche gelöscht. |
| **2 Wochen** | Dokumente werden nach zwei Wochen gelöscht. |
| **4 Wochen** | Dokumente werden nach vier Wochen gelöscht. |

## Was Sie beachten sollten

* **Export ist keine Aufbewahrung.** Ein erfolgreicher Export bedeutet nicht, dass das Dokument in DocBits bereits gelöscht wurde. Das Löschen eines Dokuments in DocBits entfernt nicht die Kopie in Ihrem ERP oder Archiv.
* **Backups folgen einem eigenen Zeitplan.** Das Löschen eines Dokuments in DocBits entfernt Sicherungskopien nicht im selben Moment. Sie laufen ab, wenn die Aufbewahrungsfrist des jeweiligen Backups endet.
* **Andere Daten folgen anderen Regeln.** Temporäre OCR-Dateien, Protokolle und Backups werden von dieser Einstellung nicht gesteuert. Die Seite [Datenspeicherung, Aufbewahrung und Löschung](../../../security/data-storage-and-retention.md) erklärt die Unterschiede.
* **Der kürzeste Zeitraum beträgt 48 Stunden.** Das Dropdown bietet keinen kürzeren Zeitraum.
* **Prüfen Sie die wirksamen Werte.** **Standard** und die leere Option löschen von sich aus nichts. Wählen Sie einen der Zeiträume, wenn Dokumente gelöscht werden sollen.
* **Testen Sie zuerst.** Wählen Sie zunächst einen langen Zeitraum und verkürzen Sie ihn erst, wenn Sie sicher sind, dass niemand die Dokumente mehr braucht.
