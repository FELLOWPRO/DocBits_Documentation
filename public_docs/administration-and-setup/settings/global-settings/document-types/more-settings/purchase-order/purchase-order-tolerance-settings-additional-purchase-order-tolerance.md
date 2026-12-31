# Einstellungen zur Toleranz von Bestellungen / Zusätzliche Toleranz für Bestellungen

Toleranzen legen fest, wie weit eine Rechnung von der Bestellung abweichen darf, bevor DocBits eine Abweichung meldet. Kleine Unterschiede, zum Beispiel eine Rundungsdifferenz beim Stückpreis oder eine etwas höhere Fracht, können so ohne manuelle Arbeit akzeptiert werden. Diese Seite behandelt die Toleranzen in den Dokumenttyp-Einstellungen: **PO Tolerance Setting** (Menge und Stückpreis) und **Additional PO Tolerance Setting** (Fracht, Gebühren und Steuer).

## Wann diese Toleranzen gelten

Diese Werte werden verwendet, wenn der Schalter **PO Tolerance Setting** eingeschaltet ist. In diesem Fall stammen die Toleranzen für Stückpreis und Menge aus den Dokumenttyp-Einstellungen auf dieser Seite und nicht aus dem Regelwerk. Andernfalls gilt die Toleranz der Abgleichsregeln. Siehe [Regeln für die Übereinstimmung von Bestellungen](purchase-order-matching-rules.md), die im Regeldiagramm auch einen Hinweis anzeigen, wenn die Dokumenttyp-Einstellungen verwendet werden.

## **Einstellung zum Konfigurieren der Toleranzen von Bestellungen**

Gehen Sie zu **Settings → Document Processing → Document Types**, wählen Sie auf der Karte des Dokumenttyps das Zahnradsymbol (**More Settings**), öffnen Sie den Abschnitt **Purchase Order** und suchen Sie **PO Tolerance Setting**.

### **So funktioniert es**

Wenn aktiviert, können Sie mit dieser Einstellung Toleranzen für **Quantity** und/oder **Unit Price** festlegen. Diese Toleranzen können entweder als Prozentsatz oder als fester Wert festgelegt werden. Das bedeutet, dass eine Rechnung innerhalb des angegebenen Toleranzbereichs von der Bestellung (PO) abweichen darf, ohne als Abweichung markiert zu werden; das schafft Flexibilität und sorgt für eine reibungslose Verarbeitung.

{% hint style="info" %}
Toleranzen gelten in beide Richtungen: Der Rechnungswert darf im erlaubten Bereich höher oder niedriger als der Bestellwert sein.
{% endhint %}

### **Einrichtung**

1. **Einstellung aktivieren:**
   * Schalten Sie PO Tolerance Setting über den Umschalter ein.
2. **Toleranzen konfigurieren:**
   * Es erscheinen zwei Felder:
     * ein Feld für die **Quantity Tolerance Amount**.
     * ein Feld für die **Unit Price Tolerance Amount**.
   * Hinter jedem Feld befindet sich ein Auswahlmenü, in dem Sie den Toleranztyp auswählen können:
     * **Percent:** ein Prozentsatz des Bestellwerts. Die Seite akzeptiert einen Prozentsatz von 1 bis 100 und zeigt außerhalb dieses Bereichs einen Fehler an.
     * **Value:** ein fester Betrag, um den der Wert abweichen darf. Bei der Menge ist das eine Anzahl von Einheiten, beim Stückpreis ein Betrag in der Währung der Bestellung.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-de.png" alt="PO-Toleranzeinstellung mit 0,5 als Mengenwert und einem Prozent für den Einzelpreis"><figcaption><p>Im Beispiel gilt für die Menge eine absolute Toleranz von 0,5 und für den Einzelpreis eine relative Toleranz von einem Prozent.</p></figcaption></figure>

### **Beispielszenario:**

* Angenommen, die **Stückpreistoleranz** ist auf **5%** eingestellt.
* Die Bestellung enthält zwei Zeilen:
  * **Line 1:** Unit Price = **5.00**
  * **Line 2:** Unit Price = **2.00**
* Auf der Rechnung:
  * **Line 1:** Der Stückpreis wird auf **4.80** angepasst (**innerhalb** der Toleranz von 5 %).
  * **Line 2:** Der Stückpreis wird auf **2.20** angepasst (**außerhalb** der Toleranz von 5 %).
* **Outcome:**
  * Line 1 wird **nicht als Abweichung markiert**, weil 4.80 innerhalb von 5 % von 5.00 liegt.
  * Line 2 **wird als Abweichung markiert**, weil 2.20 die erlaubte Abweichung von 5 % gegenüber 2.00 überschreitet. Der Benutzer muss nun handeln, um die Abweichung zu klären, bevor die Rechnung weiterverarbeitet werden kann.

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Line items table comparing PO and invoice quantities and unit prices with the second line (2.00 vs 2.20) highlighted"><figcaption><p>Die zweite Zeile ist hervorgehoben, weil 2.20 die Toleranz überschreitet.</p></figcaption></figure>

## Einstellung zum Konfigurieren zusätzlicher Toleranzen von Bestellungen

Gehen Sie zu **Settings → Document Processing → Document Types**, wählen Sie auf der Karte des Dokumenttyps das Zahnradsymbol (**More Settings**), öffnen Sie den Abschnitt **Purchase Order** und suchen Sie **Additional PO Tolerance Setting**.

### **So funktioniert es**

Wenn aktiviert, können Sie mit dieser Einstellung Toleranzen für **Freight**, **Charges** und/oder **Tax** festlegen. Diese Toleranzen können entweder als Prozentsatz oder als fester Wert festgelegt werden, sodass Rechnungen leicht von den PO-Werten abweichen dürfen, ohne als Abweichung markiert zu werden. Bei einer Frachttoleranz von 5 % beispielsweise wird eine Fracht von 10.40 auf der Rechnung gegenüber 10.00 in der Bestellung akzeptiert, während 10.60 markiert wird.

{% hint style="info" %}
Wie bei den Standard-Toleranzeinstellungen gelten diese Toleranzen in beide Richtungen.
{% endhint %}

### **Einrichtung**

1. **Einstellung aktivieren:**
   * Schalten Sie Additional PO Tolerance Setting über den Umschalter ein.
2. **Toleranzen konfigurieren:**
   * Es werden drei Felder sichtbar:
     * je ein Feld für die Toleranzbeträge für **Freight**, **Charges** und **Tax**.
   * Jedes Feld hat ein zugehöriges Auswahlmenü, in dem Sie den Toleranztyp wählen können:
     * **Percent:** Die Toleranz wird als Prozentsatz festgelegt.
     * **Value:** Die Toleranz wird als fester Betrag festgelegt.

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Additional PO Tolerance Setting enabled with Freight, Charges and Tax Tolerance each set to 5 percent"><figcaption><p>Toleranz für Fracht, Gebühren und Steuer, jeweils auf 5 Prozent eingestellt.</p></figcaption></figure>
