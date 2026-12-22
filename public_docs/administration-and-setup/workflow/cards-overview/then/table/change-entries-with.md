# Einträge ändern mit

<figure><img src="../../../../../.gitbook/assets/workflow_card_edit_column_v1-de-de.png" alt="Einträge ändern mit, Version 1" width="634"><figcaption><p>Version 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_edit_column_v2-de-de.png" alt="Einträge ändern mit, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

## **Zweck:**

Die Workflow-Karte **"Change Entries in Table"** wird verwendet, um Einträge in einer angegebenen Datenbanktabelle zu aktualisieren. Sie ermöglicht es Ihnen, eine **Tabelle** und eine **Spalte** auszuwählen und anschließend mathematische Operationen (Addition, Subtraktion, Multiplikation oder Division) mit den Werten in dieser Spalte unter Verwendung eines angegebenen Werts durchzuführen.

## **Bestandteile der Karte:**

1. **Tabellenname**
   * **Beschreibung:** Gibt die **Tabelle** an, in der Einträge aktualisiert werden.
   * **Detail:** Es wird eine Dropdown-Liste der verfügbaren **Tabellen** bereitgestellt, mit der Sie die Zieltabelle für die Aktualisierung der Einträge auswählen können.
2. **Spaltenname**
   * **Beschreibung:** Gibt die **Spalte** innerhalb der ausgewählten Tabelle an, die aktualisiert wird.
   * **Detail:** Zur Auswahl wird eine Liste aller verfügbaren **Spalten** bereitgestellt.
3. **Betrieb**
   * **Beschreibung:** Legt die mathematische Operation fest, die mit den **Spaltenwerten** durchgeführt wird.
   * **Optionen:**
     * **Addieren (+):** Addiert einen angegebenen **Wert** zum aktuellen Wert in der ausgewählten Spalte.
     * **Subtrahieren (-):** Subtrahiert einen angegebenen **Wert** vom aktuellen Wert in der ausgewählten Spalte.
     * **Multiplizieren (\*):** Multipliziert den aktuellen Wert in der ausgewählten Spalte mit einem angegebenen **Wert**.
     * **Dividieren (/):** Dividiert den aktuellen Wert in der ausgewählten Spalte durch einen angegebenen **Wert**.
4. **Wert**
   * **Beschreibung:** Gibt den **Wert** an, der in der ausgewählten Operation verwendet wird.
   * **Detail:** Dies ist die Zahl, die mit den Einträgen in der ausgewählten Spalte addiert, subtrahiert, multipliziert oder dividiert wird.

## **Funktionalität:**

* **Bedingungsauswertung:**\
  Die Karte führt ihre Aktion nur aus, wenn sowohl der **„Wenn“**- als auch der **„Und“**-Abschnitt als erfüllt ausgewertet werden.
* **Aktualisierung der Tabelleneinträge:**\
  Die Karte führt die ausgewählte Operation (**+**, **-**, **\*** oder **/**) mit den Werten in der gewählten **Spalte** der ausgewählten **Tabelle** unter Verwendung des angegebenen **Werts** durch.

## **Einrichtung und Konfiguration:**

* **Tabelle auswählen:**\
  Wählen Sie die **Tabelle**, auf die die Änderungen angewendet werden.
* **Spalte wählen:**\
  Wählen Sie die **Spalte** innerhalb der Tabelle, die Sie aktualisieren möchten.
* **Operation auswählen:**\
  Wählen Sie die mathematische Operation (**+**, **-**, **\***, **/**), die auf die Werte der ausgewählten Spalte angewendet wird.
* **Wert eingeben:**\
  Geben Sie den **Wert** an, der in der ausgewählten Operation verwendet wird.

## **Fazit:**

Die Workflow-Karte **"Change Entries in Table"** ermöglicht automatisierte Aktualisierungen von Datenbankeinträgen durch die Auswahl einer **Tabelle**, einer **Spalte** und der gewünschten **mathematischen Operation**. Diese Karte ist unverzichtbar, um Massendatenänderungen oder Berechnungen innerhalb Ihrer Datenbank durchzuführen.

<!-- workflow-card-practical-example-20261021 -->

## Praxisbeispiel

**Verwendungszweck:** Wenden Sie eine numerische Anpassung auf eine vorhandene Tabellenspalte an.

**Konfiguration:** Demotabelle auswählen `lines`, numerische Spalte `quantity`, Addition und Wert `1`.

**Erwartetes Ergebnis und Gegenbeispiel:** Eine vorhandene Menge von `2` wird zu `3`. Das Wiederholen dieser Aktion erzeugt `4`, also verwenden Sie es nur, wenn eine wiederholte Zugabe beabsichtigt ist.

Dies ist eine beispielhafte Konfiguration und ein erwartetes Ergebnis. Verwenden Sie in Ihrer Testorganisation konfigurierte Felder, Benutzer und Gruppen. Es wird nicht behauptet, dass dieses Beispiel ausgeführt wurde.

**Passende Anleitungen** · [P1: Tabellen berechnen und Regex-Abhängigkeit prüfen](../../../workflow-learning-path/table-calculations.md) · [Field is, Docfield is und zwei Felder vergleichen](../../../workflow-learning-path/field-conditions.md)
