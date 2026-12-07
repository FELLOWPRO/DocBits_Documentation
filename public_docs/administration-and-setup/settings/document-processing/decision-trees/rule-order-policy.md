# Regelvolgorde

Dit beleid controleert elke regel en geeft de resultaten van **alle** overeenkomende regels terug als lijst, in de volgorde waarin de regels in de beslissingsboom staan. In tegenstelling tot het beleid [Eerst](first-policy.md) stopt het niet bij de eerste overeenkomst.

Gebruik het wanneer een document terecht voor meerdere resultaten tegelijk in aanmerking kan komen, bijvoorbeeld wanneer u elke toepasselijke groep wilt verzamelen en een vervolgstap wilt laten bepalen hoe de lijst wordt gebruikt.

**Voorbeeld:**

| Regel | Voorwaarde           | Geretourneerde groep |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Gegeven dat de invoerwaarde **Total Amount = 2500** is, zou de evaluatie van de regels als volgt zijn:

* **Regel 1**: Total Amount <= 1000 (komt niet overeen)
* **Regel 2**: Total Amount <= 2000 (komt niet overeen)
* **Regel 3**: Total Amount <= 3000 (komt overeen)
* **Regel 4**: Total Amount <= 4000 (komt overeen)
* **Regel 5**: Total Amount <= 5000 (komt overeen)

Onder **Regelvolgorde** worden alle overeenkomende regels teruggegeven in de volgorde waarin ze zijn vermeld:

* **Regel 3**: GROUP_3
* **Regel 4**: GROUP_4
* **Regel 5**: GROUP_5

**Resultaat**: **GROUP_3**, **GROUP_4**, **GROUP_5**

Als er geen regel overeenkomt, wordt er geen resultaat teruggegeven.
