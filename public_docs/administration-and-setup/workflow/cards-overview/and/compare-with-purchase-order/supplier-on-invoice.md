# Lieferant auf Rechnung

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_compare_invoice_to_po_supplier_v2-de-de.png" alt="Lieferant auf Rechnung, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

## **Zweck:**

Diese Workflow-Karte ist darauf ausgelegt, die Lieferanteninformationen auf einer Rechnung mit den Lieferanteninformationen auf der zugehörigen Bestellung zu vergleichen. Die Karte stellt sicher, dass der Lieferant auf der Rechnung mit dem Lieferanten auf der Bestellung übereinstimmt. Dieser Vergleich hilft zu überprüfen, ob der richtige Lieferant für die Bestellung in Rechnung stellt, und kann auf Basis etwaiger Abweichungen Aktionen auslösen.

## **Bestandteile der Karte:**

1. **Operator:**
   * **Beschreibung**: Legt die Bedingung für den Vergleich des Lieferanten auf der Rechnung mit dem Lieferanten auf der Bestellung fest.
   * **Optionen**:
     * **Is**: Prüft, ob der Lieferant auf der Rechnung mit dem Lieferanten auf der Bestellung übereinstimmt.
     * **Ist nicht**: Stellt sicher, dass der Lieferant auf der Rechnung nicht mit dem Lieferanten auf der Bestellung übereinstimmt.

## **Funktionalität:**

* **Bedingungsauswertung:** Das System vergleicht den Lieferanten auf der Rechnung mit dem Lieferanten auf der Bestellung auf Basis des ausgewählten Operators. Ist die Vergleichsbedingung erfüllt (z. B. ist der Lieferant wie erforderlich gleich oder unterschiedlich), wird der Workflow entsprechend fortgesetzt.
* **Ausführung der Aktion:**
  * **Bedingung erfüllt (True)**: Ergibt die Bedingung „wahr“ (z. B. stimmt der Lieferant auf der Rechnung mit dem Lieferanten auf der Bestellung überein), wird der Workflow fortgesetzt, ohne Fehler auszulösen.
  * **Bedingung nicht erfüllt (False)**: Ergibt die Bedingung „falsch“ (z. B. stimmt der Lieferant auf der Rechnung nicht mit dem Lieferanten auf der Bestellung überein), wird der Workflow nicht fortgesetzt.

## **Einrichtung und Konfiguration:**

* Benutzer wählen den passenden Operator ("Is" oder "Is Not"), um festzulegen, wie die Lieferanten verglichen werden.

## **Beispiel-Szenario:**

* Eine Rechnung führt einen Lieferanten mit der ID "SUP123" auf, und die zugehörige Bestellung führt ebenfalls "SUP123" als Lieferanten auf. Mit dem Operator "Is" vergleicht die Karte die Lieferanten und stellt fest, dass sie identisch sind, sodass der Workflow ohne Probleme fortgesetzt wird.

## **Fazit:**

Die Workflow-Karte **Supplier on Invoice** stellt sicher, dass der richtige Lieferant für die Bestellung in Rechnung stellt, und hilft so, Abweichungen und Fehler im Beschaffungsprozess zu vermeiden. Durch die automatische Überprüfung der Lieferanteninformationen können Organisationen ihren Rechnungsfreigabeprozess optimieren und das Risiko von Betrug oder Fehlern bei der Lieferantenabrechnung reduzieren.

**Passende Anleitungen** · [Toleranzen und PO-Vergleich mit eindeutiger Referenz](../../../workflow-learning-path/tolerances-and-po.md) · [PO-Matching-Karten – Vollständiger Leitfaden](../../po-matching-complete-guide.md)
