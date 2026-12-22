# Kontynuuj z określonym prawdopodobieństwem

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_continue_chance_v2-pl-pl.png" alt="Kontynuuj z określonym prawdopodobieństwem, Wersja 2" width="634"><figcaption><p>Wersja 2</p></figcaption></figure>

## **Cel:**

Ta karta DocBits wprowadza warunek probabilistyczny, umożliwiając przepływom pracy kontynuowanie z ustalonym prawdopodobieństwem. Karta jest przydatna do scenariuszy testowych, losowych wyborów lub kontrolowanej zmienności w ramach procesów.

## **Funkcjonalność:**

* **Kontynuacja warunkowa:** Ta karta kontynuuje przepływ pracy na podstawie określonego prawdopodobieństwa, ustawionego przez użytkownika jako wartość procentowa. Karta generuje losowy wynik i porównuje go z podanym procentem, tworząc kontrolowaną szansę na kontynuację przepływu pracy.
* **Chance Percentage:** Użytkownicy określają wartość procentową (0-100%), która reprezentuje prawdopodobieństwo kontynuacji przepływu pracy. Na przykład:
  * **0%:** Przepływ pracy nigdy nie będzie kontynuowany.
  * **50%:** Przepływ pracy ma szansę 50/50 na kontynuację.
  * **100%:** Przepływ pracy zawsze będzie kontynuowany.

## **Zastosowanie:**

Ta karta jest przydatna w scenariuszach, w których potrzebne są losowe ścieżki przepływu pracy, takich jak testy A/B, kontrolowane próbkowanie lub symulacja procesu. Można ją również zastosować w celu dodania zmienności w zautomatyzowanych przepływach pracy.

## **Przykładowy scenariusz:**

* Użytkownik konfiguruje kartę z **szansą 30%**. Gdy przepływ pracy dociera do tej karty, istnieje 30% prawdopodobieństwo, że przepływ pracy przejdzie do następnego kroku. Taka konfiguracja jest idealna dla scenariuszy, w których pożądane jest losowe próbkowanie lub częściowe przetwarzanie.

Korzystając z karty "Conditional Continuation", organizacje mogą wprowadzić kontrolowaną losowość do przepływów pracy, ułatwić eksperymenty procesowe i usprawnić podejmowanie decyzji za pomocą warunków probabilistycznych.

**Powiązane instrukcje** · [Kiedy uruchamia się mój workflow?](../../../workflow-learning-path/workflow-execution-model.md) · [Wybór Field is, Docfield is lub Compare two Fields](../../../workflow-learning-path/field-conditions.md)
