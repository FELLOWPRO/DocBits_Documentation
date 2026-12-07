# Kolejność reguł

Ta polityka sprawdza każdą regułę i zwraca wyniki **wszystkich** pasujących reguł jako listę, w kolejności, w jakiej reguły występują w drzewie decyzyjnym. W przeciwieństwie do [polityki Pierwszy](first-policy.md) nie zatrzymuje się na pierwszym dopasowaniu.

Użyj jej, gdy dokument może zasadnie kwalifikować się do kilku wyników naraz, na przykład gdy chcesz zebrać wszystkie pasujące grupy i pozwolić kolejnemu krokowi zdecydować, jak użyć listy.

**Przykład:**

| Reguła | Warunek            | Zwracana grupa |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Zakładając, że wartością wejściową jest **Total Amount = 2500**, ocena reguł wyglądałaby następująco:

* **Reguła 1**: Total Amount <= 1000 (brak dopasowania)
* **Reguła 2**: Total Amount <= 2000 (brak dopasowania)
* **Reguła 3**: Total Amount <= 3000 (dopasowanie)
* **Reguła 4**: Total Amount <= 4000 (dopasowanie)
* **Reguła 5**: Total Amount <= 5000 (dopasowanie)

W ramach polityki **Kolejność reguł** wszystkie pasujące reguły są zwracane w kolejności, w jakiej są wymienione:

* **Reguła 3**: GROUP_3
* **Reguła 4**: GROUP_4
* **Reguła 5**: GROUP_5

**Wynik**: **GROUP_3**, **GROUP_4**, **GROUP_5**

Jeśli żadna reguła nie pasuje, nie jest zwracany żaden wynik.
