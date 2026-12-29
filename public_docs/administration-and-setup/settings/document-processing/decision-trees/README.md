# Entscheidungsbäume

{% embed url="https://youtu.be/omFWSkSjlL0" %}
So erstellen Sie einen Entscheidungsbaum in DocBits (Bedingungen, Policies, Testen & Export)
{% endembed %}

## Überblick

Ein Entscheidungsbaum ist eine Regeltabelle: Sie beschreiben Bedingungen für Dokumentfelder (zum Beispiel *Total Amount <= 1000*) und legen fest, was zurückgegeben werden soll, wenn die Bedingungen zutreffen (zum Beispiel ein Benutzer oder eine Gruppe). DocBits wertet die Regeln für ein Dokument aus und liefert das Ergebnis, sodass Sie Weiterleitungs- und Zuweisungsentscheidungen ohne Skripte automatisieren können. Ein typischer Einsatz ist die Wahl der Freigabegruppe für eine Rechnung anhand ihres Betrags.

Entscheidungsbäume werden aus Workflows heraus verwendet: Eine Workflow-Karte kann einen Entscheidungsbaum nach einem Benutzer oder einer Gruppe fragen, zum Beispiel um eine Aufgabe zuzuweisen. Siehe [Workflow](../../../workflow/README.md).

Öffnen Sie die Seite über **Settings → Document Processing → Decision Trees**. Nur Administratoren sehen sie.

#### Wichtige Komponenten

* **Entscheidungsbaum-Liste**: Dies ist die zentrale Oberfläche, in der alle vorhandenen Entscheidungsbäume aufgelistet werden. Jeder Entscheidungsbaum kann einem bestimmten Dokumenttyp zugeordnet werden, etwa einer `INVOICE` oder einem `QUOTE`.
* **Entscheidungsbaum-Designer**: Diese Oberfläche ermöglicht das Erstellen und Bearbeiten von Entscheidungsbäumen. Hier können Sie Regeln, Operatoren und Aktionen definieren, die ausgeführt werden, wenn bestimmte Bedingungen erfüllt sind.

## Entscheidungsbaum-Oberfläche

#### Entscheidungsbaum-Liste

Die Entscheidungsbaum-Liste zeigt alle konfigurierten Entscheidungsbäume an.

<figure><img src="../../../../.gitbook/assets/decision_trees-de.png" alt="Liste der Entscheidungsbäume mit ausgeblendeten Organisationsnamen und Werten. Ausgeblendete Zeilen bedeuten nicht, dass die Liste leer ist."><figcaption><p>Liste der Entscheidungsbäume mit ausgeblendeten Organisationsnamen und Werten. Ausgeblendete Zeilen bedeuten nicht, dass die Liste leer ist.</p></figcaption></figure>

Jeder Eintrag zeigt:

| Spalte | Beschreibung |
|--------|-------------|
| **Name** | Der Name des Entscheidungsbaums. Klicken Sie darauf, um den Designer zu öffnen. |
| **Document Type** | Der Dokumenttyp, für den der Baum gilt (z. B. `INVOICE`, `QUOTE`). |
| **Last Modified By** | Der Benutzer, der den Baum zuletzt bearbeitet hat. |
| **Last Modified At** | Zeitstempel der letzten Änderung. |
| **Actions** | Drei-Punkte-Menü zum Bearbeiten, Kopieren, Exportieren oder Löschen des Baums. |

#### Einen Entscheidungsbaum erstellen

1. Klicken Sie oben rechts auf **+ Add Decision Tree**.
2. Geben Sie einen **Name** ein und wählen Sie den **Document Type** aus.
3. Verwenden Sie den Entscheidungsbaum-Designer (siehe unten), um Bedingungen, Policies und Ergebnisse zu definieren.

#### Einen Entscheidungsbaum importieren

Klicken Sie auf **Import Decision Tree**, um eine zuvor exportierte Entscheidungsbaum-Datei (im JSON-Format) hochzuladen. Dies ist hilfreich, um einen Baum zwischen Organisationen oder Umgebungen zu kopieren.

## Entscheidungsbaum-Designer

Der Entscheidungsbaum-Designer ermöglicht es Ihnen, Regeln zu konfigurieren, die festlegen, wie Entscheidungen getroffen werden.

### **Komponenten des Entscheidungsbaum-Designers**

* **Select Decision Tree Policy**: Wählt, wie mehrere zutreffende Regeln zu einem Ergebnis zusammengeführt werden. Das ist erforderlich; ein Baum lässt sich ohne Policy nicht speichern. Siehe [Entscheidungsbaum-Policy](#entscheidungsbaum-policy).
* **Rules**: Jede Regel ist eine Zeile. Sie besteht aus Bedingungen und einem Ergebnis.
* **Select Source**: Über dieses Dropdown geben Sie das auszuwertende Quellfeld an.
* **Select Operator**: Definiert den Logikoperator (z. B. `<=`, `>=`, `=`, `!=`), der auf das Quellfeld angewendet wird.
* **Result**: Definiert das Ergebnis, das zurückgegeben wird, wenn alle Bedingungen der Zeile erfüllt sind. Für jede Ergebnisspalte wählen Sie einen **Return Type**:

| Return Type | Was die Regel zurückgibt |
| --- | --- |
| **Return Value** | Einen festen Wert, den Sie eingeben. |
| **Return User** | Einen Benutzer. Werden mehrere Benutzer zurückgegeben, wird nur der erste zugewiesen. |
| **Return Group** | Eine Gruppe. |
| **Priority** | Eine Prioritätszahl, die von der Policy Priorität verwendet wird. |
| **Return Document Field** | Den Wert eines ausgewählten Dokumentfelds. |
| **Set Document Field** | Schreibt einen Wert in ein ausgewähltes Dokumentfeld. |

* **Add New Row**: Ermöglicht es Ihnen, weitere Regeln zum Entscheidungsbaum hinzuzufügen.

### Beispiel für eine Entscheidungsbaum-Konfiguration

Dieser Entscheidungsbaum wertet das Feld **Total Amount** aus und ordnet das Dokument auf Basis vordefinierter Bedingungen verschiedenen Gruppen zu. Jede Regel vergleicht den Gesamtbetrag mit einem bestimmten Wert, und je nachdem, welche Bedingung wahr ist, wird die entsprechende **Group** zurückgegeben.

| Regel | Bedingung | Return Group |
| ---- | --------- | ------------ |
| 1 | Total Amount <= 1000 | GROUP_1 |
| 2 | Total Amount <= 5000 | GROUP_2 |
| 3 | Total Amount <= 20000 | GROUP_3 |

Dieser Entscheidungsbaum wertet zwei zentrale Bedingungen aus, um zu bestimmen, welche Gruppe zugewiesen werden soll: **Total Amount** und **Warehouse Status**. Der Baum verwendet Schwellenwerte auf Basis des Gesamtbetrags, um festzulegen, welche Gruppe zurückgegeben wird, mit der zusätzlichen Unterscheidung, ob das Lager als „Warehouse Main“, „Warehouse Sub“ oder „Not Warehouse Main“ gekennzeichnet ist.

<figure><img src="../../../../.gitbook/assets/decision_tree_example_warehouse_status.png" alt="Entscheidungsbaum-Beispiel Warehouse Status"><figcaption></figcaption></figure>

Wie mehrere zutreffende Regeln zusammengeführt werden, hängt von der gewählten Policy ab (siehe unten). Beachten Sie, dass bei dem Beispiel oben ein Betrag von 800 alle drei Regeln erfüllt; die Policy entscheidet also, welche Gruppe zurückgegeben wird.

## Entscheidungsbaum-Policy

Die Entscheidungsbaum-Policy legt fest, wie mehrere Regeln innerhalb eines Entscheidungsbaums verarbeitet werden. Wählen Sie die Policy in **Select Decision Tree Policy** oben im Designer.

| Wenn Sie ... möchten | Verwenden Sie |
| --- | --- |
| Sicherstellen, dass genau eine Regel zutreffen kann, und alles andere als Fehler behandeln | [Einzigartig](unique-policy.md) |
| Die erste zutreffende Regel von oben nehmen | [Erste](first-policy.md) |
| Jeder Regel eine Priorität geben und die beste nehmen | [Priorität](priority-policy.md) |
| Werte aller zutreffenden Regeln addieren | [Sammeln (Summe)](collect-sum-policy.md) |
| Den kleinsten oder größten Wert oder die Anzahl der zutreffenden Regeln erhalten | [Sammeln (Min/Max/Zählen)](collect-min-max-count-policy.md) |
| Die Ergebnisse aller zutreffenden Regeln als Liste in Regelreihenfolge erhalten | [Regelreihenfolge](rule-order-policy.md) |
| Mehrere zutreffende Regeln nur akzeptieren, wenn sie alle dasselbe Ergebnis liefern | [Irgendeine](any-policy.md) |
| Eine Kette aus zwei Genehmigern über den Anforderer finden | [Erste & Angrenzende](first-and-adjacent-policy.md) |

Sie können aus diesen Policies wählen:

* [Einzigartig](unique-policy.md)
* [Erste](first-policy.md)
* [Priorität](priority-policy.md)
* [Sammeln (Summe)](collect-sum-policy.md)
* [Sammeln (Min/Max/Zählen)](collect-min-max-count-policy.md)
* [Regelreihenfolge](rule-order-policy.md)
* [Irgendeine](any-policy.md)
* [Erste & Angrenzende](first-and-adjacent-policy.md)
* **First & Next**: gibt das Ergebnis der ersten zutreffenden Regel und das Ergebnis der Regel direkt darunter zurück.

## **Den Entscheidungsbaum testen**

**Überblick:**
Der Entscheidungsbaum-Designer enthält eine Testfunktion, um die Logik der konfigurierten Regeln zu validieren. Mit dieser Funktion können Benutzer den Entscheidungsbaum testen, indem sie für die ausgewählten Felder bestimmte Eingabewerte angeben.

**Schritte zur Nutzung der Testfunktion:**

1.  **Den Test-Button finden:**

    * Suchen Sie im Entscheidungsbaum-Designer die Schaltfläche **Test**.

    <figure><img src="../../../../.gitbook/assets/decision_tree_test_button.png" alt="Entscheidungsbaum Test-Button" width="563"><figcaption></figcaption></figure>
2.  **Das Test-Popup öffnen:**

    * Klicken Sie auf die Schaltfläche **Test**.
    * Es erscheint ein Popup-Fenster mit Eingabefeldern, die den im Entscheidungsbaum verwendeten Kriterien entsprechen.

    <figure><img src="../../../../.gitbook/assets/decision_tree_test_popup.png" alt="Entscheidungsbaum Test-Popup" width="421"><figcaption></figcaption></figure>
3. **Eingabewerte angeben:**
   *   Geben Sie Werte in die Eingabefelder ein, um ein reales Szenario zu simulieren.

       <figure><img src="../../../../.gitbook/assets/decision_tree_test_input.png" alt="Entscheidungsbaum Testeingabe" width="428"><figcaption></figcaption></figure>
4.  **Die Ergebnisse auswerten:**

    * Nach der Eingabe verarbeitet der Baum die Werte auf Basis der gewählten Policy.
    * Das System hebt die Regel(n) hervor, die den angegebenen Eingaben entsprechen.

    <figure><img src="../../../../.gitbook/assets/decision_tree_test_result.png" alt="Entscheidungsbaum Testergebnis" width="563"><figcaption></figcaption></figure>
5. **Rückmeldung bei fehlender Übereinstimmung prüfen:**
   * Wenn keine Regel hervorgehoben wird, zeigt das System eine Rückmeldung an, die erläutert, warum keine Regel zutraf.
   * Nutzen Sie diese Rückmeldung, um die Eingaben anzupassen oder die Konfiguration des Baums auf mögliche Probleme zu überprüfen.

## Export und Speichern

* **Save**: Speichert die aktuelle Konfiguration des Entscheidungsbaums.
* **Export**: Ermöglicht es Ihnen, die Konfiguration des Entscheidungsbaums zu exportieren, die anschließend in eine andere Umgebung importiert oder für Sicherungszwecke verwendet werden kann.

## Anwendungsfälle

* **Genehmigungs-Workflows** — Rechnungen je nach Betragsschwellen an verschiedene Genehmiger weiterleiten (zum Beispiel erfordern Beträge über 10.000 die Genehmigung durch einen Manager).
* **Validierungsregeln** — Feldwerte automatisch validieren und Dokumente markieren, die die konfigurierten Kriterien nicht erfüllen.
* **Sequenzielle Zuweisung** — Dokumente auf Basis von Bedingungen Benutzern in einer bestimmten Reihenfolge zuweisen.
