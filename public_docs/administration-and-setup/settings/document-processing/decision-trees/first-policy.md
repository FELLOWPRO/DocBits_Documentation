# Eerst

De eerste overeenkomende regel wordt toegepast en er worden geen verdere regels geëvalueerd.

**Voorbeeld:**

| Regel | Voorwaarde           | Geretourneerde groep |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 5000 | GROUP_5     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 3000 | GROUP_3     |

Als het totaalbedrag **1500** is, worden de volgende regels geëvalueerd:

* **Regel 1**: Total Amount <= 1000 (komt niet overeen)
* **Regel 2**: Total Amount <= 2000 (komt overeen) → De beslissingsboom stopt met het evalueren van verdere regels en past **GROUP_2** toe.

**Gerelateerde handleidingen** · [Beslissingsbomen](../decision-trees.md) · [P1: Een beslissingstabel tot de toewijzing volgen](../../../workflow/masterclass/decision-table-routing.md)
