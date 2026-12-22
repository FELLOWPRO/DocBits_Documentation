# Statusbedingung für ein einzelnes Dokument

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_v2-de-de.png" alt="Statusbedingung für ein einzelnes Dokument, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

**Zweck**

Diese Workflow-Karte ist darauf zugeschnitten, Operationen an Dokumenten auf Basis eines einzelnen, angegebenen Dokumentstatus zu steuern. Indem die Bedingung auf einen Status vereinfacht wird, konzentriert sich die Karte auf sehr spezifische Workflow-Auslöser und eignet sich damit ideal für gezielte Dokumentverarbeitungsaktivitäten innerhalb eines ERP-Systems.

**Bestandteile der Karte**

1. **Operator**
   * **Beschreibung**: Gibt die Methode zur Auswertung des Dokumentstatus anhand der ausgewählten Bedingung an.
   * **Optionen**:
     * **Ist**: Löst die Operation aus, wenn der aktuelle Status des Dokuments mit dem ausgewählten Status übereinstimmt.
     * **Ist nicht**: Löst die Operation aus, wenn der aktuelle Status des Dokuments nicht mit dem ausgewählten Status übereinstimmt.
2. **Status**
   * **Beschreibung**: Ermöglicht die Auswahl eines einzelnen Dokumentstatus zur Festlegung der Bedingung.
   * **Auswählbare Status**: Fehler, Exportfehler, Abgeschlossen, Abgelehnt, Bereit zur Überprüfung, Bereit zur Validierung, Genehmigung ausstehend, Zweite Genehmigung ausstehend, Exportiert und VERTEX-STEUER ABGELEHNT.
   * **Detailliert**: Benutzer wählen einen Status aus einem Dropdown oder einer Reihe von Optionsfeldern. Dieser Status dient dann als Kriterium für die Operation der Karte.

**Funktionalität**

* **Erkennung des Dokumentstatus**: Identifiziert den aktuellen Status eines Dokuments, während es durch das ERP-System verarbeitet wird.
* **Bedingungsauswertung**:
  * Basierend auf dem ausgewählten Operator (**Ist** oder **Ist nicht**) prüft die Karte, ob der aktuelle Status des Dokuments mit dem gewählten Statuskriterium übereinstimmt.
* **Ausführung der Aktion**:
  * **Bedingung erfüllt (True)**: Stimmt der Status überein (oder nicht überein, je nach Operator), wird die entsprechende Aktion eingeleitet. Dies kann das Weiterleiten zur weiteren Verarbeitung, das Erzeugen von Benachrichtigungen oder andere vordefinierte Workflows sein.
  * **Bedingung nicht erfüllt (False)**: Ist die Bedingung nicht erfüllt, wird keine Aktion ausgeführt oder ein alternativer Pfad ausgelöst.
* **Integration mit anderen Workflows**: Obwohl sie für die Auswertung eines einzelnen Status ausgelegt ist, kann diese Karte effektiv in umfassendere Workflow-Sequenzen integriert werden, um eine präzise Dokumentbearbeitung sicherzustellen.

**Benutzerinteraktionen**

* **Einrichtung und Konfiguration**: Benutzer richten die Karte ein, indem sie einen Operator auswählen und dann einen Status aus den verfügbaren Optionen wählen. Dieser Auswahlprozess ist unkompliziert und so gestaltet, dass Verwirrung vermieden wird.
* **Überwachung und Berichterstattung**: Ermöglicht die Überwachung über systemgenerierte Berichte oder Dashboards, die die Verarbeitung von Dokumenten auf Basis ihres Status verfolgen, und hilft so, die Wirksamkeit der implementierten Workflows zu überwachen.
* **Fehlerbehandlung und Benachrichtigungen**: Konfigurierbar, um Benutzer auf Verarbeitungsanomalien hinzuweisen oder Dokumente zu markieren, die die festgelegten Bedingungen nicht erfüllen, und so eine zeitnahe Aufmerksamkeit und Lösung sicherzustellen.

#### Fazit

Die Workflow-Karte "Single Document Status Condition" vereinfacht das Dokumentenmanagement, indem sie sich auf einzelne Statusbedingungen konzentriert. Diese Spezifikation hilft in Fällen, in denen eine präzise Kontrolle über Dokumentflüsse erforderlich ist, insbesondere in Umgebungen mit strengen Verarbeitungskriterien. Eine klare Dokumentation dieser Version der Karte stellt sicher, dass Benutzer ihre Anwendung vollständig verstehen und sie effektiv in ihre täglichen Abläufe integrieren können, und steigert so sowohl die Compliance als auch die Effizienz bei der Dokumentverarbeitung.

<!-- workflow-card-practical-example-20261021 -->

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/de.mp4" %}

**Video:** Karte: Dokumentstatus ist / ist nicht · 0:33 · [Untertitel (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/de.vtt)

<details>

<summary>Transkript</summary>

**Dokumentstatus ist / ist nicht** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/de.mp4#t=0.25)

Die Karte Dokumentstatus prüft den Status des Dokuments in dem Moment, in dem der Workflow läuft. Wählen Sie Ist oder Ist nicht und dann einen Status, zum Beispiel Bereit zur Validierung. Ist nicht trifft auf jeden anderen Status zu.

**Beispiel: nur zuweisen, wenn bereit zur Validierung** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status/v1/de.mp4#t=17.15)

Zum Beispiel werden Rechnungen nur zugewiesen, solange sie bereit zur Validierung sind: die Wenn-Karte für Rechnungen, dann Dokumentstatus ist Bereit zur Validierung, dann die Zuweisungskarte. In jedem anderen Status erreicht das Dokument die Zuweisung nicht.

</details>

## Praxisbeispiel

**Wann nutzen:** Eine Folgeregel auf Belege in der ersten Freigabestufe begrenzen.

**Wo:** Standard-Workflow-Designer → Und → Status.

**Konfiguration:** Wählen Sie in Version 2 den Operator **Ist** und den vorhandenen Status Genehmigung ausstehend (`validated_pending_approval`).

**Erwartetes Ergebnis und Gegenbeispiel:** Ein Beleg mit genau diesem Status erfüllt die Bedingung. Ein bereits exportierter Beleg erfüllt sie nicht. Die Karte prüft den Status und ändert ihn nicht. Für mehrere zulässige Status verwenden Sie die gesonderte Statuslisten-Karte.

Die Beispiele beschreiben erwartete Ergebnisse. Verwenden Sie die in Ihrer Organisation tatsächlich konfigurierten Felder und angebotenen Werte.

## Admin-Beispielvideo

Wann ich eine Bedingung auf einen bestimmten Belegstatus beschränke und wie ich den vorhandenen Status auswähle. Die Beispiele zeigen erwartete Ergebnisse.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-single-document-status-admin/v1/de.mp4" %}

[Video mit deutschen Untertiteln öffnen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-single-document-status-admin/v1/de-theme-v4.html)

[Transkript lesen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-card-single-document-status-admin/v1/de.txt)

**Passende Anleitungen** · [Status ändern, ohne den Workflow neu zu starten](../../../workflow-learning-path/status-and-reentry.md) · [Wann läuft mein Workflow?](../../../workflow-learning-path/workflow-execution-model.md)
