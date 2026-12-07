# Przykładowe Skrypty

Te przykłady pokazują typowe zadania skryptów w przetwarzaniu dokumentów. Każdy ma krótki opis, wyzwalacz, dla którego jest przeznaczony, pełny skrypt, wyjaśnienie i użyte funkcje.

{% hint style="warning" %}
**Dostosuj przed użyciem.** Przykłady są punktami wyjścia, a nie gotowymi rozwiązaniami. Nazwy pól (na przykład `supplier_id`, `purchase_order`, `net_amount`), nazwy tabel i kolumn, tabele wyszukiwania, grupy użytkowników, progi, waluty i kody podatkowe to symbole zastępcze, które musisz dopasować do własnego typu dokumentu i organizacji. Przetestuj każdy skrypt w organizacji testowej na reprezentatywnych dokumentach, zanim aktywujesz go dla dokumentów produkcyjnych.
{% endhint %}

## Gdzie tworzy się skrypty

Skrypty należą do typu dokumentu. Otwórz **Settings → Document Types** (grupa **Document Processing**), wybierz **Scripts** przy typie dokumentu i użyj **New**. Wybrany tam **Trigger** decyduje, kiedy skrypt jest uruchamiany. Zobacz [Aktywacja skryptów i zarządzanie nimi](../../script-activation-and-management.md) oraz [Testowanie skryptów](../../testing-scripts.md).

## Wyzwalacze

Poniższe nazwy wyzwalaczy to te, które oferuje edytor skryptów, z jednym wyjątkiem: `ON_AUTO_LOOKUP_POPULATION` jest uruchamiany przez system, gdy wyszukiwanie wypełnia pola, i **nie można go wybrać** w edytorze. Przykłady używają głównie `AFTER_FORMATTING` i `ON_FIELD_CHANGE`.

| Wyzwalacz | Kiedy skrypt jest uruchamiany |
| --- | --- |
| `AFTER_EXTRACTION` | Po wyodrębnieniu wartości z dokumentu. |
| `BEFORE_TRANSFORMATION`, `AFTER_TRANSFORMATION` | Przed lub po kroku transformacji. |
| `BEFORE_PO_MATCHING` | Przed dopasowaniem PO. |
| `BEFORE_VALIDATION`, `AFTER_VALIDATION` | Przed lub po kroku walidacji. |
| `BEFORE_FORMATTING`, `AFTER_FORMATTING` | Przed lub po sformatowaniu wartości (daty, kwoty). `AFTER_FORMATTING` to zwykły wybór dla kontroli i obliczeń na świeżo przetworzonych dokumentach; uruchamia się raz na przebieg przetwarzania. |
| `ON_FIELD_CHANGE` | Gdy użytkownik zmienia pole na ekranie walidacji, dzięki czemu reguły takie jak „wymagane, jeśli” pozostają aktualne podczas pracy. |
| `ON_TABLE_CHANGE` | Gdy użytkownik zmienia tabelę. |
| `ON_AUTO_LOOKUP_POPULATION` | Gdy wyszukiwanie automatycznie wypełnia pola. Nie można go wybrać w edytorze. |
| `ON_SAVE` | Gdy użytkownik zapisuje dokument. |
| `APPROVAL` | W kroku zatwierdzania. |
| `ALL` | W większości punktów wyzwalania i zawsze po skryptach z konkretnym wyzwalaczem. Używaj ostrożnie, ponieważ skrypt jest wtedy uruchamiany bardzo często. |

## Przykłady według zastosowania

### Walidacja danych
- [Walidacja Dostawcy przez Lookup](lookup-supplier-validation.md) — Walidacja dostawcy względem danych głównych
- [Walidacja Sumy Tabeli](table-sum-validation.md) — Sprawdzenie, czy sumy linii zgadzają się z kwotą netto

### Automatyzacja
- [Automatyczne Dopasowanie ZZ](auto-po-matching.md) — Uruchomienie automatycznego dopasowania PO
- [Auto-Eksport na Podstawie Warunków](status-auto-export.md) — Pomijanie walidacji dla faktur niskiego ryzyka (używaj ostrożnie)
- [Obliczanie Terminu Płatności](due-date-calculation.md) — Obliczanie warunków płatności z pomijaniem weekendów

### Reguły biznesowe
- [Wykrywanie Kodu Podatkowego](tax-code-detection.md) — Wyprowadzenie kodu podatkowego z tekstu dokumentu i kwot
- [Zadanie dla Wysokiej Kwoty](task-high-amount.md) — Tworzenie zadania zatwierdzenia dla dużych faktur
- [Dynamiczne Pola Wymagane](dynamic-required-fields.md) — Zmiana pól wymaganych w zależności od waluty

### Wyszukiwanie Fulltext i Wektorowe
Te przykłady wymagają włączenia wyszukiwania pełnotekstowego dla Twojej organizacji (zobacz [Funkcje Wyszukiwania Fulltext i Wektorowego](../fulltext-search-functions.md)).
- [Wykrywanie Duplikatow Faktur](duplicate-invoice-detection.md) — Znajdowanie możliwych duplikatów faktur
- [Wykrywanie Podobnych Dokumentow](similar-document-detection.md) — Pokazanie wskazówki dla bardzo podobnych dokumentów
- [Wyszukiwanie Tekstu Zgodnosci](compliance-text-search.md) — Użycie archiwum do znalezienia dostawców, którzy wcześniej użyli frazy zgodności
- [Walidacja Dostawcy ERP](erp-vendor-validation.md) — Walidacja dostawcy względem danych głównych ERP
- [Uzupelnianie Brakujacych Pol z Historii](fill-missing-fields-from-history.md) — Sugerowanie nazwy dostawcy na podstawie wcześniejszych dokumentów

### Więcej przykładów
- [Obliczanie Łącznych Opłat](calculating-total-charges-script-for-docbits-1.md) — Dodawanie kwot frachtu i pakowania
- [Usuwanie Pustych Wierszy](delete-lines-with-empty-quantity-and-amount.md) — Usuwanie pustych wierszy i sprawdzenie kwoty netto
- [Formatowanie i łączenie pól](more-examples.md) — Dopełnianie numerów referencyjnych, budowanie rozszerzonych numerów faktur
- [USD jako Domyślna Waluta](usd-as-default-currency.md) — Ustawienie i sprawdzenie domyślnej waluty
