# Drzewa decyzyjne

{% embed url="https://youtu.be/omFWSkSjlL0" %}
Jak utworzyć drzewo decyzyjne w DocBits (warunki, polityki, testowanie i eksport)
{% endembed %}

## Przegląd

Drzewo decyzyjne to tabela reguł: opisujesz warunki dla pól dokumentu (na przykład *Total Amount <= 1000*) oraz to, co ma zostać zwrócone, gdy warunki są spełnione (na przykład użytkownika lub grupę). DocBits ocenia reguły dla dokumentu i zwraca wynik, dzięki czemu możesz automatyzować decyzje o kierowaniu i przypisywaniu bez skryptów. Typowe zastosowanie to wybór grupy zatwierdzającej fakturę na podstawie jej kwoty.

Drzewa decyzyjne są używane z przepływów pracy: karta przepływu może zapytać drzewo decyzyjne o użytkownika lub grupę, na przykład w celu przypisania zadania. Zobacz [Workflow](../../workflow/README.md).

Otwórz stronę w **Settings → Document Processing → Decision Trees**. Widzą ją tylko administratorzy.

#### Kluczowe komponenty

* **Lista drzew decyzyjnych**: jest to główny interfejs, w którym wyświetlane są wszystkie istniejące drzewa decyzyjne. Każde drzewo decyzyjne może być powiązane z określonym typem dokumentu, takim jak `INVOICE` lub `QUOTE`.
* **Projektant drzewa decyzyjnego**: ten interfejs umożliwia tworzenie i edytowanie drzew decyzyjnych, w którym można zdefiniować reguły, operatory i działania, jakie należy podjąć po spełnieniu określonych warunków.

## Interfejs drzewa decyzyjnego

#### Lista drzew decyzyjnych

Lista drzew decyzyjnych wyświetla wszystkie skonfigurowane drzewa decyzyjne.

<figure><img src="../../../.gitbook/assets/site-extra-decision-trees-pl.png" alt="Lista drzew decyzyjnych z ukrytymi nazwami i danymi organizacji. Zamaskowane wiersze nie oznaczają pustej listy."><figcaption><p>Lista drzew decyzyjnych z ukrytymi nazwami i danymi organizacji. Zamaskowane wiersze nie oznaczają pustej listy.</p></figcaption></figure>

Każdy wpis pokazuje:

| Kolumna | Opis |
|--------|-------------|
| **Name** | Nazwa drzewa decyzyjnego. Kliknij ją, aby otworzyć Projektanta. |
| **Document Type** | Typ dokumentu, którego dotyczy drzewo (np. `INVOICE`, `QUOTE`). |
| **Last Modified By** | Użytkownik, który ostatnio edytował drzewo. |
| **Last Modified At** | Znacznik czasu ostatniej zmiany. |
| **Actions** | Menu z trzema kropkami umożliwiające edycję, kopiowanie, eksport lub usunięcie drzewa. |

#### Tworzenie drzewa decyzyjnego

1. Kliknij **+ Add Decision Tree** w prawym górnym rogu.
2. Wprowadź **Name** i wybierz **Document Type**.
3. Użyj Projektanta drzewa decyzyjnego (poniżej), aby zdefiniować warunki, polityki i wyniki.

#### Importowanie drzewa decyzyjnego

Kliknij **Import Decision Tree**, aby przesłać wcześniej wyeksportowany plik drzewa decyzyjnego (w formacie JSON). Jest to przydatne do kopiowania drzewa między organizacjami lub środowiskami.

## Projektant drzewa decyzyjnego

Projektant drzewa decyzyjnego umożliwia konfigurowanie reguł, które określają sposób podejmowania decyzji.

### **Komponenty Projektanta drzewa decyzyjnego**

* **Select Decision Tree Policy**: wybiera, jak kilka pasujących reguł jest łączonych w jeden wynik. Jest wymagane; drzewa nie można zapisać bez polityki. Zobacz [Polityka drzewa decyzyjnego](#polityka-drzewa-decyzyjnego).
* **Reguły**: każda reguła to jeden wiersz. Składa się z warunków i wyniku.
* **Select Source**: ta lista rozwijana umożliwia wskazanie pola źródłowego do oceny.
* **Select Operator**: definiuje operator logiczny (np. `<=`, `>=`, `=`, `!=`), który ma zostać zastosowany do pola źródłowego.
* **Result**: definiuje wynik zwracany, gdy wszystkie warunki wiersza są spełnione. Dla każdej kolumny wyniku wybierasz **Return Type**:

| Return Type | Co zwraca reguła |
| --- | --- |
| **Return Value** | Stałą wartość, którą wpisujesz. |
| **Return User** | Użytkownika. Jeśli zwróconych zostanie kilku użytkowników, przypisany jest tylko pierwszy. |
| **Return Group** | Grupę. |
| **Priority** | Numer priorytetu, używany przez politykę Priority. |
| **Return Document Field** | Wartość wybranego pola dokumentu. |
| **Set Document Field** | Zapisuje wartość w wybranym polu dokumentu. |

* **Add New Row**: umożliwia dodanie kolejnych reguł do drzewa decyzyjnego.

### Przykład konfiguracji drzewa decyzyjnego

To drzewo decyzyjne ocenia pole **Total Amount** i przypisuje je do różnych grup na podstawie zdefiniowanych wcześniej warunków. Każda reguła porównuje kwotę całkowitą z określoną wartością, a w zależności od tego, który warunek jest spełniony, zwracana jest odpowiednia **Group**.

| Reguła | Warunek | Return Group |
| ---- | --------- | ------------ |
| 1 | Total Amount <= 1000 | GROUP_1 |
| 2 | Total Amount <= 5000 | GROUP_2 |
| 3 | Total Amount <= 20000 | GROUP_3 |

To drzewo decyzyjne ocenia dwa kluczowe warunki, aby ustalić, którą grupę należy przypisać: **Total Amount** oraz **Warehouse Status**. Drzewo wykorzystuje progi oparte na kwocie całkowitej, aby określić, która grupa jest zwracana, z dodatkowym rozróżnieniem, czy magazyn jest oznaczony jako „Warehouse Main", „Warehouse Sub", czy „Not Warehouse Main".

<figure><img src="../../../.gitbook/assets/decision_tree_example_warehouse_status.png" alt="Przykład drzewa decyzyjnego – Warehouse Status"><figcaption></figcaption></figure>

To, jak kilka pasujących reguł jest łączonych, zależy od wybranej polityki (patrz poniżej). Zwróć uwagę, że w powyższym przykładzie kwota 800 pasuje do wszystkich trzech reguł, więc o zwróconej grupie decyduje polityka.

## Polityka drzewa decyzyjnego

Polityka drzewa decyzyjnego określa sposób przetwarzania wielu reguł w obrębie drzewa decyzyjnego. Wybierz politykę w **Select Decision Tree Policy** u góry projektanta.

| Jeśli chcesz... | Użyj |
| --- | --- |
| Upewnić się, że może pasować dokładnie jedna reguła, a wszystko inne traktować jako błąd | [Unikalny](decision-trees/unique-policy.md) |
| Wziąć pierwszą pasującą regułę od góry | [Pierwszy](decision-trees/first-policy.md) |
| Nadać każdej regule priorytet i wziąć najlepszą | [Priorytet](decision-trees/priority-policy.md) |
| Zsumować wartości wszystkich pasujących reguł | [Zbierz (Suma)](decision-trees/collect-sum-policy.md) |
| Uzyskać najmniejszą lub największą wartość albo liczbę pasujących reguł | [Zbierz (min./maks./Licz)](decision-trees/collect-min-max-count-policy.md) |
| Uzyskać wyniki wszystkich pasujących reguł jako listę, w kolejności reguł | [Kolejność reguł](decision-trees/rule-order-policy.md) |
| Zaakceptować kilka pasujących reguł tylko wtedy, gdy wszystkie zwracają ten sam wynik | [Każdy](decision-trees/any-policy.md) |
| Znaleźć łańcuch dwóch osób zatwierdzających poprzez zamawiającego | [Pierwszy i Sąsiedni](decision-trees/first-and-adjacent-policy.md) |

Możesz wybrać spośród tych polityk:

* [Unikalny](decision-trees/unique-policy.md)
* [Pierwszy](decision-trees/first-policy.md)
* [Priorytet](decision-trees/priority-policy.md)
* [Zbierz (Suma)](decision-trees/collect-sum-policy.md)
* [Zbierz (min./maks./Licz)](decision-trees/collect-min-max-count-policy.md)
* [Kolejność reguł](decision-trees/rule-order-policy.md)
* [Każdy](decision-trees/any-policy.md)
* [Pierwszy i Sąsiedni](decision-trees/first-and-adjacent-policy.md)
* **First & Next**: zwraca wynik pierwszej pasującej reguły oraz wynik reguły znajdującej się bezpośrednio pod nią.

## **Testowanie drzewa decyzyjnego**

**Przegląd:**
Projektant drzewa decyzyjnego zawiera funkcję testowania, która umożliwia walidację logiki skonfigurowanych reguł. Funkcja ta pozwala użytkownikom przetestować drzewo decyzyjne poprzez podanie określonych wartości wejściowych dla wybranych pól.

**Kroki korzystania z funkcji testowania:**

1.  **Znajdź przycisk Test:**

    * W Projektancie drzewa decyzyjnego znajdź przycisk **Test**.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_button.png" alt="Przycisk Test drzewa decyzyjnego" width="563"><figcaption></figcaption></figure>
2.  **Otwórz okno testowe:**

    * Kliknij przycisk **Test**.
    * Pojawi się okno podręczne z polami wejściowymi odpowiadającymi kryteriom używanym w drzewie decyzyjnym.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_popup.png" alt="Okno testowe drzewa decyzyjnego" width="421"><figcaption></figcaption></figure>
3. **Podaj wartości wejściowe:**
   *   Wprowadź wartości w polach wejściowych, aby zasymulować rzeczywisty scenariusz.

       <figure><img src="../../../.gitbook/assets/decision_tree_test_input.png" alt="Dane wejściowe testu drzewa decyzyjnego" width="428"><figcaption></figcaption></figure>
4.  **Oceń wyniki:**

    * Po wprowadzeniu danych wejściowych drzewo przetwarza je na podstawie wybranej polityki.
    * System wyróżnia regułę (lub reguły), które pasują do podanych danych wejściowych.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_result.png" alt="Wynik testu drzewa decyzyjnego" width="563"><figcaption></figcaption></figure>
5. **Przejrzyj informacje zwrotne w przypadku braku dopasowania:**
   * Jeśli żadna reguła nie zostanie wyróżniona, system wyświetli informację zwrotną wyjaśniającą, dlaczego żadna reguła nie została dopasowana.
   * Skorzystaj z tej informacji zwrotnej, aby dostosować dane wejściowe lub przejrzeć konfigurację drzewa pod kątem potencjalnych problemów.

## Eksport i zapis

* **Save**: zapisuje bieżącą konfigurację drzewa decyzyjnego.
* **Export**: umożliwia wyeksportowanie konfiguracji drzewa decyzyjnego, którą można następnie zaimportować do innego środowiska lub wykorzystać do celów tworzenia kopii zapasowej.

## Przypadki użycia

* **Przepływy zatwierdzania** — kierowanie faktur do różnych osób zatwierdzających na podstawie progów kwotowych (na przykład kwoty powyżej 10 000 wymagają zatwierdzenia przez menedżera).
* **Reguły walidacji** — automatyczna walidacja wartości pól i oznaczanie dokumentów, które nie spełniają skonfigurowanych kryteriów.
* **Przypisywanie sekwencyjne** — przypisywanie dokumentów użytkownikom w określonej kolejności na podstawie warunków.
