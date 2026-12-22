# Erstellen Sie eine neue Aufgabe und weisen Sie sie dem Benutzer im Dokumentfeld zu

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_assign_task_to_user_from_field_with_fallback_v1-de-de.png" alt="Erstellen Sie eine neue Aufgabe und weisen Sie sie dem Benutzer im Dokumentfeld zu, Version 1" width="634"><figcaption><p>Version 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_action_assign_task_to_user_from_field_with_fallback_v3-de-de.png" alt="Erstellen Sie eine neue Aufgabe und weisen Sie sie dem Benutzer im Dokumentfeld zu, Version 3" width="634"><figcaption><p>Version 3</p></figcaption></figure>

## **Zweck:**

Die Workflow-Karte **„Feldbasierte Aufgabe oder Benachrichtigung erstellen“** wird verwendet, um Aufgaben oder Benachrichtigungen zu erstellen, die dynamisch Benutzern zugewiesen werden, die innerhalb bestimmter Dokumentfelder identifiziert werden. Diese Karte bietet einen optionalen Ersatzmechanismus, um einen reibungslosen Workflow-Ablauf auch dann sicherzustellen, wenn das Dokumentfeld keinen gültigen Benutzer angibt.

## **Bestandteile der Karte:**

1. **Titel**
   * **Beschreibung**: Gibt den Titel der Aufgabe oder Benachrichtigung an.
   * **Detailliert**: Wird verwendet, um die erstellte Aufgabe oder Benachrichtigung zu benennen und zu kennzeichnen.
2. **Beschreibung**
   * **Beschreibung**: Liefert zusätzliche Details zur Aufgabe oder Benachrichtigung.
   * **Detailliert**: Stellt sicher, dass der Empfänger den Zweck und Kontext der Aufgabe oder Benachrichtigung versteht.
3. **Priorität**
   * **Beschreibung**: Legt die Dringlichkeit der Aufgabe oder Benachrichtigung fest.
   * **Optionen**:
     * **Hoch**: Erfordert sofortige Aufmerksamkeit.
     * **Mittel**: Wichtig, aber weniger dringend.
     * **Niedrig**: Kann zu einem späteren Zeitpunkt bearbeitet werden.
4. **Feldname**
   * **Beschreibung**: Gibt das Dokumentfeld an, das zur Zuweisung der Aufgabe oder Benachrichtigung verwendet wird.
   * **Detailliert**: Das ausgewählte Feld bestimmt dynamisch den Benutzer, dem die Aufgabe oder Benachrichtigung zugewiesen wird. Ist das Feld leer oder ungültig, wird die Aufgabe oder Benachrichtigung dem aus der Dropdown-Liste ausgewählten Ersatzbenutzer zugewiesen.
5. **E-Mail-Benachrichtigung**
   * **Beschreibung**: Konfiguriert, ob der zugewiesene Benutzer per E-Mail benachrichtigt wird.
   * **Optionen**:
     * **True**: Sendet eine E-Mail-Benachrichtigung an den zugewiesenen Benutzer.
     * **False**: Es wird keine E-Mail-Benachrichtigung gesendet.
6. **Ersatzbenutzer**
   * **Beschreibung**: Ermöglicht die Auswahl eines Benutzers aus einer Dropdown-Liste, um die Aufgabe oder Benachrichtigung zuzuweisen, wenn im Dokumentfeld kein gültiger Benutzer gefunden wird.
   * **Detailliert**: Stellt sicher, dass die Aufgabe oder Benachrichtigung auch dann zugewiesen wird, wenn das Dokumentfeld leer oder ungültig ist.

## **Zusätzliche Komponenten in Version 3:**

1. **Benachrichtigungstyp**
   * **Beschreibung**: Gibt an, ob die Karte eine Aufgabe oder eine Benachrichtigung erstellt.
   * **Optionen**:
     * **Aufgabe**: Erstellt eine Aufgabe, die dem angegebenen Benutzer zugewiesen wird.
     * **Notification**: Sendet eine Benachrichtigung, anstatt eine Aufgabe zu erstellen.

## **Funktionalität:**

* **Bedingungsauswertung**:\
  Die Karte führt ihre Aktion nur aus, wenn sowohl der **„Wenn“**- als auch der **„Und“**-Abschnitt als erfüllt ausgewertet werden.
* **Erstellung von Aufgabe oder Benachrichtigung**:
  * Weist die Aufgabe oder Benachrichtigung dem im Dokumentfeld identifizierten Benutzer zu.
  * In Version 3 ist die Erstellung entweder einer Aufgabe oder einer Benachrichtigung möglich.
* **Ersatzmechanismus**:\
  Identifiziert das Dokumentfeld keinen gültigen Benutzer, weist die Karte die Aufgabe oder Benachrichtigung dem aus der Dropdown-Liste ausgewählten Ersatzbenutzer zu.
* **E-Mail-Benachrichtigung**:\
  Sendet eine E-Mail-Benachrichtigung an den zugewiesenen Benutzer, sofern entsprechend konfiguriert.

## **Einrichtung und Konfiguration:**

1. **Details der Aufgabe oder Benachrichtigung definieren**: Geben Sie Titel, Beschreibung und Priorität ein.
2. **Dokumentfeld auswählen**: Wählen Sie das Feld, das den Benutzer für die Zuweisung der Aufgabe oder Benachrichtigung angibt.
3. **E-Mail-Benachrichtigung aktivieren**: Legen Sie fest, ob eine E-Mail-Benachrichtigung an den zugewiesenen Benutzer gesendet werden soll.
4. **Ersatzbenutzer auswählen**: Wählen Sie einen Ersatzbenutzer aus der Dropdown-Liste für die Zuweisung, falls das Dokumentfeld keinen gültigen Benutzer identifiziert.
5. **Benachrichtigungstyp angeben (Version 3)**: Geben Sie an, ob die Karte eine Aufgabe oder Benachrichtigung erstellt.

## **Fazit:**

Die Workflow-Karte **„Feldbasierte Aufgabe oder Benachrichtigung erstellen“** optimiert das Management von Aufgaben und Benachrichtigungen, indem sie Verantwortlichkeiten dynamisch auf Basis von Dokumentfeldern zuweist. Ihr Ersatzbenutzer-Mechanismus und die erweiterten Optionen in Version 3 bieten Flexibilität und stellen sicher, dass Aufgaben oder Benachrichtigungen stets zugewiesen werden, auch wenn die Dokumentdaten unvollständig sind.

<!-- workflow-card-practical-example-20261021 -->

## Praxisbeispiel

**Verwendungszweck:** Erstellen Sie eine Überprüfungsaufgabe für den in den Dokumentdaten genannten Benutzer.

**Konfiguration:** Wählen Sie `reviewer_name`, Ersatzbenutzer `Demo Reviewer A`, Titel `Review invoice` und Priorität.

**Erwartetes Ergebnis und Gegenbeispiel:** Ein auflösbarer Benutzer im Feld erhält die Aufgabe. Ein leeres oder nicht auflösbares Feld verwendet den konfigurierten Fallback; Testen Sie beide Pfade.

Dies ist eine beispielhafte Konfiguration und ein erwartetes Ergebnis. Verwenden Sie in Ihrer Testorganisation konfigurierte Felder, Benutzer und Gruppen. Es wird nicht behauptet, dass dieses Beispiel ausgeführt wurde.

**Passende Anleitungen** · [P1: Zuweisung, Aufgabe und sequenzielle Freigabe unterscheiden](../../../workflow-learning-path/assignment-task-sequential.md) · [Workflow-Protokolle](../../../workflow-logs.md)
