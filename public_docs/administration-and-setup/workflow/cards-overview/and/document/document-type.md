# Dokumenttyp

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_type_is_isnot_v1-de-de.png" alt="Dokumenttyp, Version 1" width="634"><figcaption><p>Version 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_type_is_isnot_v2-de-de.png" alt="Dokumenttyp, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

## Zweck:

Diese Workflow-Karte ist darauf ausgelegt auszuwerten, ob ein Dokument einem bestimmten Typ entspricht. Indem geprüft wird, ob das Dokument dem angegebenen Typ entspricht, können Workflows fortgesetzt werden oder alternative Aktionen auf Basis dieser Bedingung ausführen. Dies hilft, Prozesse zu automatisieren, bei denen der Dokumenttyp die nächsten Schritte im Workflow bestimmt.

## Bestandteile der Karte:

1. **Operator**
   * **Beschreibung**: Legt fest, ob das Dokument vom angegebenen Typ sein soll oder nicht.
   * **Optionen**:
     * **Is**: Das Dokument muss dem angegebenen Typ entsprechen, damit die Bedingung erfüllt ist.
     * **Ist nicht**: Das Dokument darf nicht dem angegebenen Typ entsprechen, damit die Bedingung erfüllt ist.
2. **Typ**
   * **Beschreibung**: Gibt den Dokumenttyp an, mit dem verglichen wird.
   * **Detailliert**: Diese umfasst verschiedene Dokumenttypen wie "Invoice", "Purchase Order" usw., auf deren Grundlage die Bedingung (is/is not) ausgewertet wird.

## Funktionalität:

* **Bedingungsauswertung**: Das System wertet aus, ob der Dokumenttyp im angegebenen Feld die durch den Operator definierte Bedingung erfüllt. Es vergleicht den Feldwert mit dem angegebenen Dokumenttyp.
* **Ausführung der Aktion**:
  * **Bedingung erfüllt (True)**: Stimmt der Dokumenttyp mit dem angegebenen Typ überein (oder nicht, je nach Operator), fährt der Workflow mit der True-Bedingung fort. Dies kann Aktionen auslösen, etwa die weitere Verarbeitung des Dokuments, das Senden zur Freigabe oder das Anwenden bestimmter Regeln auf Basis des Dokumenttyps.
  * **Bedingung nicht erfüllt (False)**: Stimmt der Dokumenttyp nicht mit dem angegebenen Typ überein, fährt der Workflow mit der False-Bedingung fort. Dies kann alternative Aktionen auslösen, etwa das Weiterleiten des Dokuments an einen anderen Prozess oder das Stoppen weiterer Aktionen.

## Einrichtung und Konfiguration:

* Benutzer konfigurieren die Karte, indem sie das Dokumentfeld, das den Dokumenttyp enthält, aus einer Liste verfügbarer Felder auswählen. Anschließend wird der Operator ausgewählt, um festzulegen, ob das Dokument dem angegebenen Typ entsprechen muss oder nicht. Zuletzt legen die Benutzer die Fortsetzungsbedingung (True oder False) fest, die die nächste Aktion auf Basis des Dokumenttyps bestimmt.

## Fazit:

Die Workflow-Karte **Document Type** lässt einen Workflow nur für die von Ihnen genannten Dokumenttypen fortfahren. Durch den Vergleich des Dokumenttyps hilft sie Organisationen, die Weiterleitung und Verarbeitung von Dokumenten zu automatisieren und sicherzustellen, dass Dokumente je nach Typ angemessen behandelt werden.

<!-- workflow-card-practical-example-20261021 -->

## Praxisbeispiel

**Verwendungszweck:** Führen Sie eine rechnungsspezifische Prüfung durch.

**Konfiguration:** Wählen Sie den Dokumenttyp `Invoice` und den Gleichheitsoperator.

**Erwartetes Ergebnis und Gegenbeispiel:** Eine Rechnung wird angenommen. Eine Gutschrift erfüllt diese Bedingung nicht.

Dies ist eine beispielhafte Konfiguration und ein erwartetes Ergebnis. Verwenden Sie in Ihrer Testorganisation konfigurierte Felder, Benutzer und Gruppen. Es wird nicht behauptet, dass dieses Beispiel ausgeführt wurde.

**Passende Anleitungen** · [Karten verstehen und zuverlässig konfigurieren](../../../workflow-learning-path/card-reference-standard.md) · [Workflow-Protokolle](../../../workflow-logs.md)
