# Przeznaczenie i zastosowanie: trenowanie modelu

Trenowanie modelu poprawia sposób, w jaki DocBits rozpoznaje Twoje dokumenty. Dostarczasz przykładowe dokumenty PDF danego typu dokumentu i uruchamiasz trening, a DocBits na ich podstawie decyduje, do jakiego typu dokumentu i pochodzenia należą nowe dokumenty.

## Kiedy trenować

* Nowi dostawcy lub układy są klasyfikowani jako zły typ dokumentu.
* Dodano typ dokumentu i chcesz, aby DocBits rozpoznawał go automatycznie.
* Wiele dokumentów jednego typu wymaga ręcznej korekty typu.

Trening nie jest potrzebny przy każdej zmianie. Brakujące lub błędne wartości pól obsługują [ustawienia pól](../fields/README.md), [skrypty](../script/README.md) lub konfiguracja tabel i ekstrakcji, a nie trenowanie modelu.

## Co zmienia i na co uważać

* DocBits trenuje model również automatycznie co godzinę, także na podstawie wyeksportowanych i ręcznie poprawionych dokumentów. Kliknięcie **Trenuj model** tylko przyspiesza wejście zmiany w życie.
* Trening zmienia model całej organizacji, a nie tylko jednego typu dokumentu, i obowiązuje tylko nowe dokumenty. Dokumenty już sklasyfikowane nie są zmieniane. Nie ma wycofywania ani historii wersji modelu.
* Po treningu nowe dokumenty są klasyfikowane zaktualizowanym modelem. Sprawdź potem kilka dokumentów głównych typów, ponieważ zmieniony model może też zmienić sposób rozpoznawania innych dokumentów.
* W środowisku klienta wprowadzaj i testuj zmiany w organizacji testowej, zanim wytrenujesz model na produkcji.

Kolejne kroki: [Import przykładowych dokumentów](import-data-model-training.md), [Zarządzanie danymi treningowymi](manage-training-data.md), [Testowanie modelu](testing-the-model.md).
