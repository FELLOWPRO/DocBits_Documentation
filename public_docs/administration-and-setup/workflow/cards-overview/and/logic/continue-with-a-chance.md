# Mit einer Wahrscheinlichkeit fortfahren

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_continue_chance_v2-de-de.png" alt="Mit einer Wahrscheinlichkeit fortfahren, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

## **Zweck:**

Diese DocBits-Karte führt eine probabilistische Bedingung ein und ermöglicht es Workflows, mit einer festgelegten Wahrscheinlichkeit fortzufahren. Die Karte ist nützlich für Testszenarien, randomisierte Auswahlen oder kontrollierte Variabilität innerhalb von Prozessen.

## **Funktionalität:**

* **Bedingte Fortsetzung:** Diese Karte setzt den Workflow auf Basis einer angegebenen Wahrscheinlichkeit fort, die vom Benutzer als Prozentwert festgelegt wird. Die Karte erzeugt ein zufälliges Ergebnis und vergleicht es mit dem angegebenen Prozentsatz, wodurch eine kontrollierte Wahrscheinlichkeit für die Fortsetzung des Workflows entsteht.
* **Wahrscheinlichkeitsprozentsatz:** Benutzer geben einen Prozentwert (0–100 %) an, der die Wahrscheinlichkeit angibt, mit der der Workflow fortgesetzt wird. Zum Beispiel:
  * **0 %:** Der Workflow wird niemals fortgesetzt.
  * **50 %:** Der Workflow hat eine 50/50-Chance, fortgesetzt zu werden.
  * **100 %:** Der Workflow wird immer fortgesetzt.

## **Verwendung:**

Diese Karte ist nützlich in Szenarien, in denen randomisierte Workflow-Pfade benötigt werden, etwa A/B-Tests, kontrollierte Stichproben oder Prozesssimulationen. Sie kann auch eingesetzt werden, um Variabilität in automatisierte Workflows einzubringen.

## **Beispiel-Szenario:**

* Ein Benutzer konfiguriert die Karte mit einer **Wahrscheinlichkeit von 30 %**. Wenn der Workflow diese Karte erreicht, besteht eine Wahrscheinlichkeit von 30 %, dass der Workflow mit dem nächsten Schritt fortfährt. Diese Einrichtung eignet sich ideal für Szenarien, in denen Zufallsstichproben oder eine teilweise Verarbeitung gewünscht sind.

Durch die Verwendung der Karte "Conditional Continuation" können Organisationen kontrollierte Zufälligkeit in Workflows einbringen, Prozessexperimente ermöglichen und die Entscheidungsfindung mit probabilistischen Bedingungen verbessern.

**Passende Anleitungen** · [Wann läuft mein Workflow?](../../../workflow-learning-path/workflow-execution-model.md) · [Field is, Docfield is und zwei Felder vergleichen](../../../workflow-learning-path/field-conditions.md)
