# Bestätigter Liefertermin

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v2.png" alt="Workflow card Compare with Purchase Order: Confirmed delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v3.png" alt="Workflow card Compare with Purchase Order: Delivery Date Type delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 3" width="634"><figcaption><p>Version 3</p></figcaption></figure>

## **Zweck**

Diese Karte vergleicht bestätigte Liefertermine auf Rechnungen oder Versanddokumenten mit den akzeptierten Lieferterminen in einer Stammdaten-Lookup-Tabelle.

## **Bestandteile der Karte**

1. **Operator**
   * **Description:** Definiert die Bedingung für den Vergleich des bestätigten Liefertermins mit dem akzeptierten Liefertermin.
   * **Options:**
     * **Is:** Bestätigt, dass der Liefertermin mit dem akzeptierten Liefertermin in den Stammdaten übereinstimmt.
     * **Is Not:** Stellt sicher, dass der Liefertermin nicht mit dem akzeptierten Liefertermin in den Stammdaten übereinstimmt.
2. **Master Data Table Lookup**
   * **Description:** Gibt die Referenztabelle an, die die akzeptierten Liefertermine für den Vergleich enthält.
   * **Detail:** Die Tabelle wird durch den Parameter **Master Data Table** definiert und kann zusätzliche Metadaten wie Bestellnummern oder Lieferregionen enthalten.

## **Funktionalität**

* **Date Comparison:** Das System vergleicht den bestätigten Liefertermin aus der Rechnung oder dem Versanddokument mit dem akzeptierten Liefertermin in der angegebenen Stammdaten-Lookup-Tabelle.
* **Action Execution:** Basierend auf dem Vergleichsergebnis kann die Karte Folgeaktionen wie Benachrichtigungen auslösen.

## **Einrichtung und Konfiguration**

* Um diese Karte zu konfigurieren, wählen Benutzer das Feld aus, das den bestätigten Liefertermin im Dokument darstellt, und geben die Stammdaten-Lookup-Tabelle an, die die akzeptierten Liefertermine enthält. Anschließend wird ein Operator gewählt, der festlegt, wie die beiden Termine verglichen werden sollen (z. B. **Is** oder **Is Not**).

## **Beispielszenario**

* Eine Rechnung nennt einen bestätigten Liefertermin am 10. Juni, während die Stammdaten-Lookup-Tabelle einen akzeptierten Liefertermin am 15. Juni angibt. Mit dem Operator **Is Not** kennzeichnet die Karte die Abweichung zur Prüfung, sodass das Logistikteam die Ursache untersuchen und die Zeitpläne entsprechend anpassen kann.

**Passende Anleitungen** · [Toleranzen und PO-Vergleich mit eindeutiger Referenz](../../../workflow-learning-path/tolerances-and-po.md) · [PO-Matching-Karten – Vollständiger Leitfaden](../../po-matching-complete-guide.md)
