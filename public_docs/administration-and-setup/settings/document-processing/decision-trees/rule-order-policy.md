# Regelreihenfolge

Diese Policy prüft jede Regel und gibt die Ergebnisse **aller** zutreffenden Regeln als Liste zurück, und zwar in der Reihenfolge, in der die Regeln im Entscheidungsbaum erscheinen. Im Gegensatz zur Policy [Erste](first-policy.md) hört sie nicht bei der ersten zutreffenden Regel auf.

Verwenden Sie sie, wenn ein Dokument berechtigterweise mehrere Ergebnisse gleichzeitig erfüllen kann, zum Beispiel wenn Sie jede zutreffende Gruppe sammeln und einen Folgeschritt entscheiden lassen möchten, wie die Liste verwendet wird.

**Beispiel:**

| Regel | Bedingung            | Rückgabegruppe |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Bei dem Eingabewert **Total Amount = 2500** würde die Auswertung der Regeln wie folgt aussehen:

* **Regel 1**: Total Amount <= 1000 (trifft nicht zu)
* **Regel 2**: Total Amount <= 2000 (trifft nicht zu)
* **Regel 3**: Total Amount <= 3000 (trifft zu)
* **Regel 4**: Total Amount <= 4000 (trifft zu)
* **Regel 5**: Total Amount <= 5000 (trifft zu)

Bei **Regelreihenfolge** werden alle zutreffenden Regeln in der Reihenfolge zurückgegeben, in der sie aufgeführt sind:

* **Regel 3**: GROUP_3
* **Regel 4**: GROUP_4
* **Regel 5**: GROUP_5

**Ergebnis**: **GROUP_3**, **GROUP_4**, **GROUP_5**

Trifft keine Regel zu, wird kein Ergebnis zurückgegeben.
