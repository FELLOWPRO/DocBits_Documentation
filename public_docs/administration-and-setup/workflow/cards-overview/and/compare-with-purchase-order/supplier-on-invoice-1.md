---
hidden: true
---

# Lieferant auf Rechnung

<figure><img src="../../../../../.gitbook/assets/workflow-card-qa-20261021-card-f5b5666e94fe-de.png" alt="Kartenfelder in der angezeigten Version. Die Platzhalter sind noch nicht ausgefüllt." width="563"><figcaption><p>Kartenfelder in der angezeigten Version. Die Platzhalter sind noch nicht ausgefüllt.</p></figcaption></figure>

## **Zweck**

Diese DocBits-Karte ermöglicht einen detaillierten Vergleich, indem sie den Lieferanten der Rechnung mit dem der Auftragsbestätigung vergleicht. Es soll sichergestellt werden, dass der Lieferant, der die Rechnung ausgestellt hat, derselbe ist wie der in der Auftragsbestätigung.

## **Funktionalität:**

* **Lieferant auf Rechnung Lieferant auf Bestellung:** Diese Karte prüft, ob der Lieferant in der Rechnung derselbe ist wie in der Auftragsbestätigung oder nicht.
* **Operatorwert:** Benutzer können bestimmte Bedingungen festlegen, etwa: Ist der Lieferant, der die Rechnung ausgestellt hat, derselbe wie in der Bestellung oder nicht. Verfügbare Operatoren sind:
  * **Is (=):** Prüft, ob der Lieferant in der Rechnung mit dem Lieferanten in der Auftragsbestätigung übereinstimmt.
  * **Ist nicht (≠):** Stellt sicher, dass der Lieferant, der die Rechnung ausgestellt hat, derselbe ist wie in der Auftragsbestätigung.

## **Verwendung:**

Diese Karte ist hilfreich, um sicherzustellen, dass der gesamte Prozess mit demselben Lieferanten abgewickelt wird und alles zusammenpasst. Dadurch wird sichergestellt, dass bei Abweichungen die Aufmerksamkeit auf die Prüfung dieser Abweichungen gelenkt wird und die Rechnung nicht an einen falschen Lieferanten gezahlt wird, der nichts mit der Bestellung und der Auftragsbestätigung zu tun hat.

## **Beispiel-Szenario:**

* Eine Bestellung wird aufgegeben, dann kommt die Auftragsbestätigung und anschließend wird die Rechnung ausgestellt. Der gesamte Bestellprozess wird mit einem Lieferanten durchgeführt. Ist dies nicht der Fall, kann die Karte sofort feststellen, dass es Abweichungen zwischen den Lieferanten gibt, und stellt so sicher, dass keine fehlerhaften Zahlungen erfolgen und die Rechnung nur mit dem Lieferanten abgewickelt wird, der auch am gesamten Prozess beteiligt war.

Durch die Verwendung der Karte „Supplier on Invoice … Supplier on Purchase Order“ können Unternehmen die Überprüfung der Lieferanten, die Rechnungen ausstellen, und der zugehörigen Auftragsbestätigungen automatisieren.

**Passende Anleitungen** · [Toleranzen und PO-Vergleich mit eindeutiger Referenz](../../../workflow-learning-path/tolerances-and-po.md) · [PO-Matching-Karten – Vollständiger Leitfaden](../../po-matching-complete-guide.md)
