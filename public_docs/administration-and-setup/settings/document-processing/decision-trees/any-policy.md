# Irgendeine

Mehrere Regeln können zutreffen, aber nur dann, wenn sie alle dasselbe Ergebnis zurückgeben. Liefern die zutreffenden Regeln unterschiedliche Ergebnisse, gibt der Entscheidungsbaum kein Ergebnis zurück und meldet, dass zwei oder mehr zutreffende Zeilen unterschiedliche Ausgaben geliefert haben. Verwenden Sie diese Policy, wenn sich Regeln überschneiden dürfen, solange sie übereinstimmen.

**Beispiel:**

| Regel | Bedingung            | Rückgabegruppe |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Wenn der Gesamtbetrag **2500** ist, werden die Regeln wie folgt ausgewertet:

* **Regel 1**: Total Amount <= 1000 (trifft nicht zu)
* **Regel 2**: Total Amount <= 2000 (trifft nicht zu)
* **Regel 3**: Total Amount <= 3000 (trifft zu)
* **Regel 4**: Total Amount <= 4000 (trifft zu)
* **Regel 5**: Total Amount <= 5000 (trifft zu)

Damit **Irgendeine** angewendet wird, müssen alle zutreffenden Regeln dieselbe **Return Group** zurückgeben. Da die Gruppen über die verschiedenen Regeln hinweg nicht übereinstimmen, gibt **Irgendeine** kein Ergebnis zurück (der Baum meldet einen Fehler).

**Beispiel, in dem die Policy erfolgreich ist:**

| Regel | Bedingung            | Rückgabegruppe |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_A     |
| 2    | Total Amount <= 2000 | GROUP_A     |
| 3    | Total Amount <= 3000 | GROUP_B     |

Wenn der Gesamtbetrag **800** ist, treffen die Regeln 1 und 2 zu. Beide geben **GROUP_A** zurück, das Ergebnis ist also **GROUP_A**. Regel 3 trifft nicht zu, denn es zählen nur die Regeln, deren Bedingungen wahr sind.

**Passende Anleitungen** · [Entscheidungsbäume](README.md) · [P1: Entscheidungstabelle bis zur Zuweisung nachvollziehen](../../../workflow/workflow-learning-path/decision-table-routing.md)
