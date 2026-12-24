# Zuweisung & Status — Praxisbeispiele

Die neuen Abbildungen zeigen ungespeicherte Entwürfe der jeweiligen Aktion. Rollen und Bedingungen in den Beispielen sind an die eigene Organisation anzupassen.

Um den Überblick zu behalten, können Sie den Workflows verschiedene Überschriften geben, damit Sie sofort erkennen, worum es bei diesem Workflow geht.

Erstellen Sie einen neuen Workflow: Klicken Sie auf **+ Neuer Workflow**.

![Workflow-Liste mit den Schaltflächen Neuer Workflow, Vorlagen und Workflow importieren](../../../.gitbook/assets/workflow_example_add_workflow.png)

Sie können diese Workflows verwenden, um verschiedene Dokumente automatisch dem richtigen Mitarbeiter im Unternehmen zuzuweisen.

![Workflow-Liste mit drei Beispiel-Workflows](../../../.gitbook/assets/workflow_example_list.png)

Wenn eine Rechnung oder ein anderes Dokument einen bestimmten Gesamtbetrag überschreitet, der eine vorherige Prüfung und Genehmigung erfordert, können diese Dokumente sofort der richtigen Person zugewiesen werden.

<figure><img src="../../../.gitbook/assets/workflow_example_amount_check.png" alt="Beispiel-Workflow: Rechnungen mit einem Gesamtbetrag über 1000 werden einem Testbenutzer zugewiesen"><figcaption></figcaption></figure>

**Test 1: Logikkarte**

Wenn: **Zugewiesen an:** Eingangsprüfung

Und: **Dokumenttyp ist:** Invoice

Dann: **Dokument zuweisen an:** Rechnungsprüfung

![Dokumentzeile einer Beispielrechnung mit Status „Ready for validation“, einem Testbenutzer zugewiesen](../../../.gitbook/assets/workflow_example_invoice_assigned.png)

**Test 2: Logikkarte**

Wenn: **Zugewiesen an:** Eingangsprüfung

Und: **Dokumenttyp ist:** Delivery Note

Dann: **Dokument zuweisen an:** Lieferscheinprüfung

![Dokumentzeile eines Beispiel-Lieferscheins mit Status „Ready for validation“, einem Testbenutzer zugewiesen](../../../.gitbook/assets/workflow_example_delivery_note_assigned.png)

**Test 3: Logikkarte**

**Wenn:** **Zugewiesen an:** Eingangsprüfung

**Und:** **Dokumenttyp ist:** Order Confirmation

**Dann:** **Dokument zuweisen an:** Auftragsprüfung

![Dokumentzeile einer Beispiel-Auftragsbestätigung mit Status „Ready for validation“, einem Testbenutzer zugewiesen](../../../.gitbook/assets/workflow_example_order_confirmation_assigned.png)

Es ist auch möglich, ein Dokument von Anfang an einem bestimmten Mitarbeiter zuzuweisen, wenn es nicht einer einzelnen Person zugeordnet ist.

<figure><img src="../../../.gitbook/assets/workflow_assign_to_employee_start.png" alt="Dokument zu Beginn des Workflows einem Mitarbeiter zuweisen" width="375"><figcaption></figcaption></figure>

Für eine einfachere Übersicht darüber, was mit einem Dokument geschehen soll, können Sie in diesem Workflow den Status für eingehende Dokumente festlegen. Dieser Workflow ermöglicht es, sofort zu erkennen, ob beispielsweise eine ausstehende Genehmigung vorliegt.

**Test 4: Logikkarte**

**Wenn:** **Dokumenttyp ist:** Delivery Note

**Und:** **Zugewiesen an:** Eingangsprüfung

**Dann:** **Status ändern in:** Genehmigung ausstehend

<figure><img src="../../../.gitbook/assets/s150-workflow_test4_delivery_note_status-de.png" alt="Ungespeicherter Workflow-Entwurf zum Ändern eines Dokumentstatus."><figcaption><p>Ungespeicherter Workflow-Entwurf zum Ändern eines Dokumentstatus.</p></figcaption></figure>

![Dokumentzeile eines Beispiel-Lieferscheins mit Status „Pending Approval“, einem Testbenutzer zugewiesen](../../../.gitbook/assets/workflow_example_delivery_note_pending_approval.png)

**Test 5: Logikkarte**

Wenn: **Dokumenttyp ist:** Invoice

Und: **Zugewiesen an:** Rechnungsprüfung

Dann: **Status ändern in:** Zweite Genehmigung ausstehend

<figure><img src="../../../.gitbook/assets/workflow_test5_invoice_approval_status.png" alt="Workflow-Test 5: Genehmigungsstatus der Rechnung"><figcaption></figcaption></figure>

![Dokumentzeile einer Beispielrechnung mit Status „Pending second approval“, einem Testbenutzer zugewiesen](../../../.gitbook/assets/workflow_example_invoice_pending_second_approval.png)

Wenn eine Rechnung oder ein anderes Dokument einen bestimmten Gesamtbetrag überschreitet, der eine vorherige Prüfung und Genehmigung erfordert, können diese Dokumente sofort der richtigen Person zugewiesen werden.

![](<../../../.gitbook/assets/11 (1).png>)

**Test 6: Logikkarte**

Wenn: **Zugewiesen an:** Eingangsprüfung

Und: Das Dokumentfeld **total\_amount** ist **größer als 500**

Dann: **Dokument zuweisen an:** Freigabeverantwortliche

<figure><img src="../../../.gitbook/assets/workflow_test6_total_amount_assign.png" alt="Workflow-Test 6: Dokument anhand des Gesamtbetrags zuweisen"><figcaption></figcaption></figure>

![Dokumentliste: Eine Beispielrechnung mit Status „Ready for validation“ ist einem Testbenutzer zugewiesen, darunter steht eine zweite Rechnung mit Status „Pending Approval“](../../../.gitbook/assets/workflow_example_invoice_list_approval_owner.png)

Es ist auch möglich, den Status in den Workflow einzutragen, sodass die zugewiesene Person sofort erkennen kann, welchen Status dieses Dokument hat und was als Nächstes damit geschehen soll.

**Test 7: Logikkarte**

**Wenn:** **Zugewiesen an:** Eingangsprüfung

**Und:** Das Dokumentfeld **total\_amount** ist **größer als 500**

**Dann:** **Dokument zuweisen an:** Freigabeverantwortliche

**Status ändern in:** Genehmigung ausstehend

<figure><img src="../../../.gitbook/assets/s150-workflow_test7_status_update-de.png" alt="Statusänderung als Aktion in einem ungespeicherten Workflow-Entwurf."><figcaption><p>Statusänderung als Aktion in einem ungespeicherten Workflow-Entwurf.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/workflow_example_invoice_pending_approval.png" alt="Dokumentzeile einer Beispielrechnung mit Status „Pending Approval“, einem Testbenutzer zugewiesen"><figcaption></figcaption></figure>

Wenn beispielsweise bestimmte oder wichtige Informationen in einem Dokument fehlen, die aber für die weitere Verarbeitung wichtig sind und enthalten sein müssen, können Sie den Workflow so einrichten, dass diese Dokumente sofort an den Einkäufer und einen Stellvertreter (Ersatz) weitergeleitet werden.

<figure><img src="../../../.gitbook/assets/workflow_test8_missing_info.png" alt="Workflow-Test 8: fehlende Informationen"><figcaption></figcaption></figure>

**Test 9:**

Der Workflow mit diesen Logic Cards ist darauf ausgelegt, automatisch zu überprüfen, ob die in einer Auftragsbestätigung angegebene Menge, der Stückpreis oder der Rabatt mit den entsprechenden Angaben in der Bestellung übereinstimmen. Diese Überprüfung gewährleistet Konsistenz und Genauigkeit zwischen dem, was bestellt wurde, und dem, was der Lieferant zu liefern bestätigt.

Sie können diesen Dokumenten einen bestimmten Status geben oder sie einem bestimmten Mitarbeiter zuweisen.

<div align="center"><figure><img src="../../../.gitbook/assets/s150-workflow_test9_match_check_overview-de.png" alt="Ungespeicherter Workflow-Entwurf mit einer Bestellabgleich-Aktion."><figcaption><p>Ungespeicherter Workflow-Entwurf mit einer Bestellabgleich-Aktion.</p></figcaption></figure></div>

<figure><img src="../../../.gitbook/assets/s150-workflow_test9_match_check_detail-de.png" alt="Workflow-Baustein für den Bestellabgleich im deutschen Auswahldialog."><figcaption><p>Workflow-Baustein für den Bestellabgleich im deutschen Auswahldialog.</p></figcaption></figure>

**Logikkarte: Übereinstimmung von Menge, Stückpreis oder Rabatt**

Diese Logic Card ist darauf ausgelegt, automatisch zu überprüfen, ob die in einer Auftragsbestätigung angegebene Menge, der Stückpreis oder der Rabatt mit den entsprechenden Angaben in der Bestellung übereinstimmen. Diese Überprüfung gewährleistet Konsistenz und Genauigkeit zwischen dem, was bestellt wurde, und dem, was der Lieferant zu liefern bestätigt.

**Auslösebedingung**

Die Logik wird aktiviert, wenn eine der folgenden Bedingungen in einer Auftragsbestätigung im Vergleich zur ursprünglichen Bestellung erfüllt ist:

* **Menge**: Die Menge der bestellten Artikel stimmt mit der vom Lieferanten bestätigten Menge überein.
* **Stückpreis**: Der vereinbarte Preis pro Artikel stimmt mit der Bestätigung des Lieferanten überein.
* **Rabatt**: Etwaige gewährte Rabatte sind zwischen Bestellung und Auftragsbestätigung konsistent.
* **Vergleichsparameter definieren**: Legen Sie die spezifischen Felder (Menge, Stückpreis, Rabatt) fest, die die Logic Card auf Übereinstimmung prüfen soll.
* **Überprüfung automatisieren**: Konfigurieren Sie das System so, dass es diese Details beim Eingang einer Auftragsbestätigung automatisch vergleicht.
* **Benachrichtigungen anpassen**: Legen Sie den Workflow für den Umgang mit Abweichungen fest, einschließlich der Anpassung von Benachrichtigungen für die manuelle Prüfung.

Diese Logic Card ist entscheidend, um sicherzustellen, dass die Details einer Auftragsbestätigung mit der ursprünglichen Bestellung übereinstimmen, und schützt so die Integrität des Beschaffungszyklus.

**Test 10:**

Wenn Sie eine andere Berechnung für Zuschläge haben oder diese nur bei einigen Artikeln auftreten, können Sie die generischen Tabellenberechnungs-Cards verwenden. Einige davon erlauben auch das Filtern nach regulären Ausdrücken.

<figure><img src="../../../.gitbook/assets/workflow_example_surcharge_calculation.png" alt="Then-Karte: Berechnung in der Auftragsbestätigungstabelle für Artikelnummern, die zu einem regulären Ausdruck passen, mit Ergebnis in der Spalte MTZ"><figcaption></figcaption></figure>

Oben sehen Sie ein Berechnungsbeispiel für MTZ mit einem Filter für Artikelnummern, die mit 01, 06, 9, 001 oder 000 beginnen.

Bei einer manuellen Einrichtung wird empfohlen, Berechnungen, die von neuen Spalten abhängen, in einen separaten Workflow auszulagern. Um mit der Berechnung fortzufahren, können Sie die Run Workflow Card verwenden.

**Workflow ausführen**

<figure><img src="../../../.gitbook/assets/workflow_example_run_workflow.png" alt="Then-Karte, die einen weiteren Workflow ausführt"><figcaption></figcaption></figure>

Mit dieser Card können Sie den Namen eines Workflows angeben, der nach dem aktuellen Workflow ausgeführt werden soll, wenn dessen Bedingungen erfüllt sind und nach den vorherigen Then-Cards des aktuellen Workflows. Während sie ausführbare, aktive Workflows priorisiert, ermöglicht sie auch das Ausführen deaktivierter Workflows, sofern das Dokument die Bedingungen des Workflows erfüllt.

### **Berechnete Zuschläge in eine bestehende Spalte einfügen** <a href="#pekg4i18rshn" id="pekg4i18rshn"></a>



Wenn Sie alle Zuschläge als negativen Rabatt in die Rabattspalte einfügen möchten, können Sie die Berechnungs-Card verwenden. Es kann sein, dass in dieser Spalte bereits Einträge vorhanden sind; Sie können sie als eine der Variablen auf der Card festlegen, davon den MTZ abziehen und das Ergebnis wieder in diese Spalte einfügen. Falls leere Felder vorhanden sind (Zuschläge nur für einige Artikel), wird für die Berechnung ein Wert von 0 angenommen.

**Benutzer benachrichtigen, um die Auftragsbestätigung in DocBits zu autorisieren**

Nach der Berechnung der Zuschläge möchten Sie möglicherweise einen bestimmten Benutzer benachrichtigen, um die Auftragsbestätigung zu autorisieren. Dafür können Sie die Benachrichtigungs-Card verwenden.

<figure><img src="../../../.gitbook/assets/workflow-notification-card-20261207-de.png" alt="Die Karte Aufgabe/Benachrichtigung im Bereich Dann eines ungespeicherten Workflow-Entwurfs"><figcaption></figcaption></figure>

Je nach Einstellungen wird dem Benutzer eine neue Aufgabe in DocBits zugewiesen und optional eine E-Mail gesendet, um ihn über seine neue Aufgabe zu informieren.

**Passende Anleitungen** · [Wann läuft mein Workflow?](../workflow-learning-path/workflow-execution-model.md) · [Workflow-Fehler systematisch diagnostizieren](../workflow-learning-path/workflow-troubleshooting.md)
