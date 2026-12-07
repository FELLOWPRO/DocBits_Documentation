# Najlepsze praktyki

Zalecenia dla skryptów uruchamianych w przetwarzaniu dokumentów DocBits. Mechanikę opisują [Aktywacja skryptów i zarządzanie nimi](script-activation-and-management.md) oraz [Skrypty w DocBits](scripting-in-docbits/README.md).

## Każdy skrypt ma być mały i mieć jeden cel

* Jeden skrypt na jedno zadanie, na przykład „oblicz termin płatności” lub „sprawdź dostawcę”. Małe skrypty łatwiej testować, wyłączać i wyjaśniać.
* Kilka skryptów przy typie dokumentu jest uruchamianych jeden po drugim. Ustaw **Execution order**, gdy jeden skrypt zależy od wyniku innego skryptu z tym samym wyzwalaczem (najpierw uruchamiane są niższe numery). Skrypty z różnymi wyzwalaczami są uruchamiane w kolejności etapów przetwarzania.
* Nadaj każdemu skryptowi nazwę, która mówi, co robi.

## Wybieraj wyzwalacz świadomie

* Używaj `AFTER_FORMATTING` do kontroli i obliczeń na świeżo przetworzonych dokumentach; uruchamia się raz na przebieg przetwarzania.
* Używaj `ON_FIELD_CHANGE` tylko dla reguł, które muszą reagować, gdy osoba edytuje dokument, takich jak „wymagane, jeśli”. Uruchamia się przy każdej zmianie pola, więc takie skrypty powinny być krótkie.
* Lista wyzwalaczy znajduje się w [Przykładowych skryptach](scripting-in-docbits/sample-scripts/README.md#triggers).

## Korzystaj z funkcji dostarczanych przez DocBits

* Odczytuj i zapisuj wartości za pomocą `get_field_value()` i `set_field_value()` oraz sprawdzaj wynik za pomocą `set_field_as_invalid()` i `set_field_as_valid()`, aby użytkownicy widzieli czytelny komunikat przy polu.
* Zabezpieczaj obliczenia: pole może być puste, a `float("abc")` zgłasza błąd. Otocz konwersje blokiem `try` / `except ValueError` i używaj wartości domyślnych.
* Nie polegaj na `print()`; jego wyjście trafia do logu serwera i nie jest widoczne w edytorze.

## Testuj przed aktywacją

* Przetestuj każdy nowy lub zmieniony skrypt w organizacji testowej na reprezentatywnych dokumentach, także na dokumentach z pustymi polami i nietypowymi wartościami.
* Opublikowana wersja jest tylko do odczytu. Zmieniasz ją, tworząc wersję roboczą w **Version History**, testując ją, a następnie ustawiając jako wersję aktywną. Zachowaj poprzednią wersję, aby móc do niej wrócić.
* Skrypty zmieniające statusy, tworzące zadania lub eksportujące dokumenty mają skutki w dalszych krokach. Testuj je ze szczególną starannością.

## Dbaj o bezpieczeństwo i możliwość śledzenia

* Nie umieszczaj w skrypcie haseł, tokenów ani innych sekretów.
* Wyłącz skrypt, który nie jest już potrzebny (**Inactive**), zamiast zostawiać go aktywnym z niejasnym celem.
* Dodawaj krótkie komentarze wyjaśniające biznesowy powód („Dostawca X zawsze wysyła kwotę netto bez transportu”), a nie tylko to, co robi kod.
