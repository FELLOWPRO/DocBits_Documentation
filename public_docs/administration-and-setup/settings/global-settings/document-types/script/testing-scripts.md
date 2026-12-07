# Testowanie skryptów

Skrypt automatycznie zmienia dane dokumentu. Błędny skrypt może zapisać złe wartości w każdym dokumencie danego typu, dlatego przetestuj każdy skrypt, zanim zostanie uruchomiony na prawdziwych dokumentach. Jest to szczególnie ważne w środowiskach klientów, takich jak sandbox, demo i produkcja.

Edytor skryptów nie ma przycisku **Test**. Skrypt testujesz, przetwarzając prawdziwe lub testowe dokumenty, jak opisano poniżej.

## Jak testować skrypt

1. **Najpierw pracuj w organizacji testowej lub środowisku deweloperskim.** Nie wypróbowuj nowego skryptu na produkcji.
2. **Zachowaj skrypt nieaktywny na czas testów.** Utwórz skrypt lub wersję roboczą zmienionej wersji i pozostaw ją nieaktywną albo ją wyłącz. Zobacz [Aktywacja skryptów i zarządzanie nimi](script-activation-and-management.md): opublikowana wersja jest tylko do odczytu, więc zmiany wprowadza się w wersji roboczej i aktywuje dopiero wtedy, gdy jest gotowa.
3. **Wybierz reprezentatywne dokumenty.** Uwzględnij zwykły dokument, dokumenty z brakującymi wartościami oraz dokument z nietypowymi wartościami, takimi jak inne waluty lub daty.
4. **Włącz skrypt i przetwórz dokumenty.** Prześlij je lub uruchom ponownie istniejące dokumenty testowe, aby skrypt został uruchomiony przy swoim wyzwalaczu.
5. **Sprawdź wynik.** Porównaj wartości pól z oczekiwanymi. Na ekranie walidacji dokumentu log skryptów wymienia uruchomione skrypty (nazwa, wyzwalacz, status, ostatnie wykonanie i czas), dzięki czemu widać, czy Twój skrypt został uruchomiony i czy zawiódł.
6. **Popraw i powtórz.** Edytuj wersję roboczą, zapisz ją i uruchom te same dokumenty ponownie, aż wynik będzie prawidłowy.
7. **Wdróż.** Uczyń przetestowaną wersję aktywną w środowisku docelowym i sprawdź pierwsze prawdziwe dokumenty.

## Typowe błędy

* Błędny **Trigger On** lub **Execution order**: skrypt uruchamia się za wcześnie lub za późno albo po innym skrypcie, który nadpisuje jego wynik. Kolejność wykonania sortuje tylko skrypty z tym samym wyzwalaczem.
* Literówka w nazwie pola: `get_field_value` zwraca wtedy wartość domyślną, a `set_field_value` tworzy nowe pole zamiast wypełnić istniejące. Sprawdź techniczne nazwy pól na stronie [Pola](../fields/README.md).
* Skrypt, który działa na jednym dokumencie, ale zawodzi na dokumentach z pustą wartością: zawsze testuj z pustymi wartościami.

Jeśli skrypt zawodzi lub nie daje żadnego efektu, sprawdź najpierw status w logu skryptów, a potem kod. [Asystent AI](script-ai-assistant.md) może pomóc wyjaśnić błąd.
