# Elk

Meerdere regels mogen overeenkomen, maar alleen als ze allemaal hetzelfde resultaat teruggeven. Geven de overeenkomende regels verschillende resultaten, dan geeft de beslissingsboom geen resultaat en meldt hij dat twee of meer overeenkomende regels verschillende uitkomsten gaven. Gebruik dit beleid wanneer overlappende regels geen probleem zijn zolang ze het eens zijn.

**Voorbeeld:**

| Regel | Voorwaarde           | Geretourneerde groep |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Als het totaalbedrag **2500** is, worden de volgende regels geëvalueerd:

* **Regel 1**: Total Amount <= 1000 (komt niet overeen)
* **Regel 2**: Total Amount <= 2000 (komt niet overeen)
* **Regel 3**: Total Amount <= 3000 (komt overeen)
* **Regel 4**: Total Amount <= 4000 (komt overeen)
* **Regel 5**: Total Amount <= 5000 (komt overeen)

Om **Elk** toe te passen, moeten alle overeenkomende regels dezelfde **Return Group** retourneren. Omdat de groepen niet overeenkomen tussen de verschillende regels, geeft **Elk** geen resultaat (de boom meldt een fout).

**Voorbeeld waarin het beleid slaagt:**

| Regel | Voorwaarde           | Geretourneerde groep |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_A     |
| 2    | Total Amount <= 2000 | GROUP_A     |
| 3    | Total Amount <= 3000 | GROUP_B     |

Als het totaalbedrag **800** is, komen regel 1 en 2 overeen. Beide geven **GROUP_A** terug, dus het resultaat is **GROUP_A**. Regel 3 komt niet overeen, want alleen regels waarvan de voorwaarden waar zijn, tellen mee.

**Gerelateerde handleidingen** · [Beslissingsbomen](README.md) · [P1: Een beslissingstabel tot de toewijzing volgen](../../../workflow/workflow-learning-path/decision-table-routing.md)
