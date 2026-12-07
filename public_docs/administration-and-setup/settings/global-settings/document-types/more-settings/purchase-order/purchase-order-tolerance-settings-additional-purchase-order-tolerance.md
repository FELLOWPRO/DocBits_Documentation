# Einstellungen zur Toleranz von Bestellungen / Zusätzliche Toleranz für Bestellungen

Toleranzen legen fest, wie weit eine Rechnung von der Bestellung abweichen darf, bevor DocBits eine Abweichung meldet. Kleine Unterschiede, zum Beispiel eine Rundungsdifferenz beim Stückpreis oder eine etwas höhere Fracht, können so ohne manuelle Arbeit akzeptiert werden. Diese Seite behandelt die Toleranzen in den Dokumenttyp-Einstellungen: **PO-Toleranzeinstellung** (Menge und Einzelpreis) und **Zusätzliche PO-Toleranzeinstellung** (Fracht, Gebühren und Steuer).

## Wann diese Toleranzen gelten

Diese Werte werden verwendet, wenn der Schalter **PO-Toleranzeinstellung** eingeschaltet ist. Dann stammen die Toleranzen für Stückpreis und Menge aus den Dokumenttyp-Einstellungen dieser Seite und nicht aus dem Regelwerk. Andernfalls gilt die Toleranz der Abgleichsregeln. Siehe [Regeln für die Übereinstimmung von Bestellungen](purchase-order-matching-rules.md); dort erscheint im Regeldiagramm auch ein Hinweis, wenn die Dokumenttyp-Einstellungen verwendet werden.

## **Einstellung für Toleranzen von Bestellungen**

Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie auf der Karte des Dokumenttyps das Zahnradsymbol (**Weitere Einstellungen**), öffnen Sie den Abschnitt **Bestellung** und suchen Sie **PO-Toleranzeinstellung**.

### **So funktioniert es**

Ist die Einstellung aktiviert, können Sie Toleranzen für **Menge** und/oder **Einzelpreis** festlegen. Die Toleranzen können als Prozentsatz oder als fester Wert angegeben werden. Eine Rechnung darf dann innerhalb des festgelegten Toleranzbereichs von der Bestellung (PO) abweichen, ohne als Abweichung markiert zu werden. So bleibt die Verarbeitung flexibel und reibungslos.

{% hint style="info" %}
Toleranzen gelten in beide Richtungen: Der Rechnungswert darf im erlaubten Bereich höher oder niedriger als der Bestellwert sein.
{% endhint %}

### **Einrichtung**

1. **Einstellung aktivieren:**
   * Schalten Sie die PO-Toleranzeinstellung mit dem Umschalter ein.
2. **Toleranzen konfigurieren:**
   * Es erscheinen zwei Felder:
     * ein Feld für den **Toleranzbetrag der Menge**,
     * ein Feld für den **Toleranzbetrag des Einzelpreises**.
   * Hinter jedem Feld befindet sich ein Auswahlmenü für den Toleranztyp:
     * **%:** ein Prozentsatz des Bestellwerts. Die Seite akzeptiert einen Prozentsatz von 1 bis 100 und zeigt außerhalb dieses Bereichs einen Fehler an.
     * **Wert:** ein fester Betrag, um den der Wert abweichen darf. Bei der Menge ist das eine Anzahl von Einheiten, beim Einzelpreis ein Betrag in der Währung der Bestellung.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-de.png" alt="Der Block PO-Toleranzeinstellung mit Toleranz für Menge und Einzelpreis"><figcaption><p>Toleranz für Menge und Einzelpreis, jeweils mit einem Betrag und einem Typ (% oder Wert).</p></figcaption></figure>

### **Beispielszenario**

* Angenommen, die **Einzelpreistoleranz** ist auf **5 %** eingestellt.
* Die Bestellung enthält zwei Zeilen:
  * **Zeile 1:** Einzelpreis = **5,00**
  * **Zeile 2:** Einzelpreis = **2,00**
* Auf der Rechnung:
  * **Zeile 1:** Der Einzelpreis beträgt **4,80** (**innerhalb** der 5-%-Toleranz).
  * **Zeile 2:** Der Einzelpreis beträgt **2,20** (**außerhalb** der 5-%-Toleranz).
* **Ergebnis:**
  * Zeile 1 wird **nicht als Abweichung markiert**, weil 4,80 innerhalb von 5 % von 5,00 liegt.
  * Zeile 2 **wird als Abweichung markiert**, weil 2,20 die erlaubte Abweichung von 5 % gegenüber 2,00 überschreitet. Der Benutzer muss nun die Abweichung klären, bevor die Rechnung weiterverarbeitet werden kann.

<figure><img src="../../../../../../.gitbook/assets/po-tolerances-five-percent-de.png" alt="Deutsche Dokumenttyp-Einstellungen: PO-Toleranzeinstellung aktiv, getrennte Werte für Menge und Einzelpreis, Einzelpreis auf fünf Prozent"><figcaption><p>Im Beispiel ist die Einzelpreistoleranz auf fünf Prozent eingestellt. Menge und Einzelpreis haben jeweils eine eigene Einheit.</p></figcaption></figure>

## Einstellung für zusätzliche Toleranzen von Bestellungen

Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, wählen Sie auf der Karte des Dokumenttyps das Zahnradsymbol (**Weitere Einstellungen**), öffnen Sie den Abschnitt **Bestellung** und suchen Sie **Zusätzliche PO-Toleranzeinstellung**.

### **So funktioniert es**

Ist die Einstellung aktiviert, können Sie Toleranzen für **Fracht**, **Gebühren** und/oder **Steuer** festlegen. Die Toleranzen können als Prozentsatz oder als fester Wert angegeben werden, sodass Rechnungen leicht von den Bestellwerten abweichen dürfen, ohne als Abweichung markiert zu werden. Bei einer Frachttoleranz von 5 % wird zum Beispiel eine Fracht von 10,40 auf der Rechnung gegenüber 10,00 in der Bestellung akzeptiert, während 10,60 markiert wird.

{% hint style="info" %}
Wie die Standardtoleranzen gelten auch diese Toleranzen in beide Richtungen.
{% endhint %}

### **Einrichtung**

1. **Einstellung aktivieren:**
   * Schalten Sie die Zusätzliche PO-Toleranzeinstellung mit dem Umschalter ein.
2. **Toleranzen konfigurieren:**
   * Es werden drei Felder sichtbar:
     * je ein Feld für die Toleranzbeträge für **Fracht**, **Gebühren** und **Steuer**.
   * Jedes Feld hat ein Auswahlmenü, in dem Sie den Toleranztyp wählen:
     * **%:** Die Toleranz wird als Prozentsatz festgelegt.
     * **Wert:** Die Toleranz wird als fester Betrag festgelegt.

<figure><img src="../../../../../../.gitbook/assets/po-tolerances-additional-de.png" alt="Zusätzliche PO-Toleranzeinstellung mit Feldern und Einheiten für Fracht, Gebühren und Steuer"><figcaption><p>Toleranz für Fracht, Gebühren und Steuer mit jeweils eigenem Feld und eigener Einheit.</p></figcaption></figure>
