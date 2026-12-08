# PO-Deaktivierungsstatus

## **Überblick**

Die Einstellung **PO-Deaktivierungsstatus** legt fest, welche Status von Bestellzeilen (PO) vom Abgleich ausgeschlossen sind. Eine Zeile mit einem deaktivierten Status wird im Abgleichbildschirm durchgestrichen dargestellt und lässt sich nicht in einen Abgleich ziehen. Nutzen Sie die Einstellung, um zu verhindern, dass Rechnungen Zeilen zugeordnet werden, die Ihr Prozess als abgeschlossen behandelt, zum Beispiel stornierte oder gelöschte Zeilen.

Die Auswahl erfolgt je Dokumenttyp. Standardmäßig ist kein Status ausgewählt, sodass jede Zeile abgeglichen werden kann.

## **Aktivierungsschritte**

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Suchen Sie den Dokumenttyp, den Sie konfigurieren möchten. Das folgende Beispiel verwendet **Rechnung**. Öffnen Sie über die Zahnrad-Schaltfläche die **Weiteren Einstellungen**.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/po-disable-statuses-invoice-card-native-en-20261102.png" alt="Dokumenttyp-Karte Rechnung mit dem Zahnrad für die Weiteren Einstellungen"><figcaption><p>Die Karte Rechnung und ihr Zahnrad für die Weiteren Einstellungen.</p></figcaption></figure>

3. Öffnen Sie das Akkordeon **Bestellung** und suchen Sie **PO-Deaktivierungsstatus**.

<figure><img src="../../../../../../.gitbook/assets/settings-po-status-control-20261208-de.png" alt="Weitere Einstellungen für Rechnungen mit dem Feld PO-Deaktivierungsstatus und der Schaltfläche Anwenden"><figcaption><p>Wählen Sie unter PO-Deaktivierungsstatus die gewünschten Status aus und übernehmen Sie sie mit Anwenden.</p></figcaption></figure>

### **So erkennen Sie eine deaktivierte Bestellzeile**

Im [Bildschirm für den Bestellabgleich](https://docs.docbits.com/end-user-and-partner-section/end-user-section/purchase-order-matching) wird eine Zeile, deren Status deaktiviert ist, durchgestrichen markiert und kann nicht in einen Abgleich gezogen werden. Wenn sich eine Zeile nicht abgleichen lässt, vergleichen Sie ihren Status mit der Liste der deaktivierten Status des Dokumenttyps.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/po-disabled-row-historical-strike-strokes-masked-20261102.png" alt="Stornierte Bestellzeile mit Durchstreichung"><figcaption><p>Eine Bestellzeile mit dem Status Canceled wird durchgestrichen dargestellt und kann nicht abgeglichen werden. Kennungen und Zahlen sind verdeckt.</p></figcaption></figure>

### **So richten Sie es ein**

1. Klicken Sie auf das Feld **PO-Deaktivierungsstatus**, um die verfügbaren Status zu öffnen.
2. Wählen Sie die Kontrollkästchen der Status aus, die Ihr Prozess vom Abgleich ausschließt. Entfernen Sie ein Häkchen, um diesen Status aus der Auswahl zu nehmen.

<figure><img src="../../../../../../.gitbook/assets/settings-po-status-options-20261208-de.png" alt="Geöffnetes Dropdown PO-Deaktivierungsstatus mit den elf Statusoptionen"><figcaption><p>Öffnen Sie das Dropdown und markieren Sie die Status, die für diesen Dokumenttyp vom Abgleich ausgeschlossen werden sollen.</p></figcaption></figure>

3. Klicken Sie auf **Anwenden**, um die Auswahl für diesen Dokumenttyp zu speichern.

**Verfügbare Status**

Das sind die Status der Bestellzeile, wie Ihr ERP sie liefert. Üblicherweise werden die Status deaktiviert, die bedeuten, dass die Bestellung nicht mehr abgerechnet werden kann, etwa Canceled, Deleted oder Closed. Status wie Open oder Partially Received bleiben normalerweise aktiviert, weil Rechnungen gegen sie abgeglichen werden.

* Abgesagt (`Canceled`)
* Gelöscht (`Deleted`)
* In Rechnung gestellt (`Invoiced`)
* Offen (`Open`)
* Teilweise in Rechnung gestellt (`Partially Invoiced`)
* Teilweise erhalten (`Partially Received`)
* Erhalten (`Received`)
* Abgelehnt (`Rejected`)
* Nicht genehmigt (`Unapproved`)
* on hold (`Hold`)
* Geschlossen (`Closed`)
