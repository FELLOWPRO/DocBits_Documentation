# Każdy

Kilka reguł może pasować, ale tylko wtedy, gdy wszystkie zwracają ten sam wynik. Jeśli pasujące reguły zwracają różne wyniki, drzewo decyzyjne nie daje żadnego wyniku i zgłasza, że dwa lub więcej pasujących wierszy dało różne wyniki. Użyj tej polityki, gdy nakładające się reguły są w porządku, o ile są zgodne.

**Przykład:**

| Reguła | Warunek            | Zwracana grupa |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Jeśli kwota całkowita wynosi **2500**, ocenione reguły będą następujące:

* **Reguła 1**: Total Amount <= 1000 (brak dopasowania)
* **Reguła 2**: Total Amount <= 2000 (brak dopasowania)
* **Reguła 3**: Total Amount <= 3000 (dopasowanie)
* **Reguła 4**: Total Amount <= 4000 (dopasowanie)
* **Reguła 5**: Total Amount <= 5000 (dopasowanie)

Aby polityka **Każdy** została zastosowana, wszystkie dopasowane reguły muszą zwracać tę samą **Return Group**. Ponieważ grupy nie są zgodne w poszczególnych regułach, polityka **Każdy** nie zwraca wyniku (drzewo zgłasza błąd).

**Przykład, w którym polityka się powodzi:**

| Reguła | Warunek | Zwracana grupa |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_A     |
| 2    | Total Amount <= 2000 | GROUP_A     |
| 3    | Total Amount <= 3000 | GROUP_B     |

Jeśli kwota całkowita wynosi **800**, pasują reguły 1 i 2. Obie zwracają **GROUP_A**, więc wynikiem jest **GROUP_A**. Reguła 3 nie pasuje, ponieważ liczą się tylko reguły, których warunki są prawdziwe.

**Powiązane instrukcje** · [Drzewa decyzyjne](../decision-trees.md) · [P1: od tabeli decyzyjnej do przypisania dokumentu](../../../workflow/masterclass/decision-table-routing.md)
