# Rozwiązywanie problemów

Typowe powody, dla których skrypt nie robi tego, czego oczekujesz, i co sprawdzić. Edytor pokazuje skrypt; lista skryptów pokazuje jego wyzwalacz, kolejność wykonania, wersję i status (zobacz [Aktywacja skryptów i zarządzanie nimi](script-activation-and-management.md)).

## Skrypt w ogóle się nie uruchamia

| Sprawdź | Wyjaśnienie |
| --- | --- |
| Czy skrypt jest **Active**? | Nieaktywny skrypt nie jest uruchamiany podczas przetwarzania dokumentów. Sprawdź przełącznik na karcie skryptu. |
| Czy aktywna jest właściwa wersja? | Zapisanie wersji roboczej jej nie aktywuje. W **Version History** uruchamiana jest wersja oznaczona **ACTIVE**. |
| Czy jest przypisany do właściwego typu dokumentu? | Skrypt jest uruchamiany tylko dla dokumentów typu wybranego w skrypcie. |
| Czy wyzwalacz jest prawidłowy? | Skrypt z `AFTER_FORMATTING` jest uruchamiany raz na przebieg przetwarzania i nie reaguje na późniejsze edycje użytkownika; do tego służy wyzwalacz `ON_FIELD_CHANGE`. Zobacz [Przykładowe Skrypty](scripting-in-docbits/sample-scripts/README.md#triggers). |
| Czy inny skrypt nadpisuje wynik? | Skrypty z tym samym wyzwalaczem są uruchamiane według kolejności wykonania, a skrypt z wyższym numerem może ponownie zmienić wartość. Skrypty z różnymi wyzwalaczami są uruchamiane w kolejności etapów przetwarzania (na przykład **After Extraction** przed **Before Validation**), niezależnie od numerów; **All** jest uruchamiane na końcu. Sprawdź etykiety wyzwalacza i **Execution order** na kartach. |

## Skrypt się uruchamia, ale wynik jest błędny lub go brak

| Objaw | Prawdopodobna przyczyna | Co zrobić |
| --- | --- | --- |
| Pole pozostaje puste lub bez zmian | Nazwa pola w skrypcie różni się od nazwy pola Twojego typu dokumentu | Porównaj nazwę z listą pól typu dokumentu. |
| `ValueError` przy obliczaniu | Wartość jest pusta lub nie jest zwykłą liczbą, na przykład `1.234,56` albo pusty ciąg | Konwertuj za pomocą `try` / `except ValueError` i użyj wartości domyślnej, jak w [przykładach](scripting-in-docbits/sample-scripts/README.md). |
| Tabela nie zostaje znaleziona | Nazwa tabeli w `tables_dict.get("...")` nie jest nazwą Twojej tabeli | Sprawdź nazwę tabeli typu dokumentu. Skrypt działający na `INVOICE_TABLE` nic nie znajdzie w innej tabeli. |
| Data lub kwota wygląda inaczej, niż oczekiwano | Wartości są formatowane zgodnie z formatem daty i kwoty dokumentu | Użyj `set_date_value()` i `set_amount_value()`, które stosują format, zobacz [Funkcje Pól](scripting-in-docbits/field-functions.md). |
| Funkcja wyszukiwania zgłasza `Fulltext search license is missing` | Wyszukiwanie pełnotekstowe nie jest włączone dla organizacji | Zobacz [Funkcje Wyszukiwania Fulltext i Wektorowego](scripting-in-docbits/fulltext-search-functions.md) albo zapytaj swój kontakt w DocBits. |

## Jak znaleźć przyczynę

1. Odtwórz problem na jednym dokumencie testowym w organizacji testowej.
2. Uwidocznij wartości pośrednie: użyj `set_field_as_invalid()` lub `set_field_as_valid()` z komunikatem zawierającym wartość, na przykład `f"net={net}"`. Wyjście `print()` trafia do logu serwera, a nie do edytora. Usuń takie komunikaty testowe po zakończeniu.
3. Tymczasowo wyłącz inne skrypty typu dokumentu albo porównaj ich kolejność wykonania, aby znaleźć skrypt, który zmienia wartość.
4. Zmieniaj jedną rzecz naraz w wersji roboczej, testuj ją i dopiero potem uczyń wersję roboczą wersją aktywną.
5. Jeśli korzystasz z [Asystenta AI w edytorze skryptów](script-ai-assistant.md), podaj mu objaw i przykładową wartość; sprawdź jego sugestię względem tej strony, zanim ją aktywujesz.

Jeśli przyczyna pozostaje niejasna, skontaktuj się z pomocą techniczną, podając nazwę skryptu, wersję, typ dokumentu, wyzwalacz i przykładowy dokument.
