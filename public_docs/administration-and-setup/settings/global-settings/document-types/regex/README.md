# Wyrażenia regularne (Regex)

Wyrażenie regularne (regex) opisuje wzorzec tekstu, na przykład słowo takie jak „Gutschrift” lub kształt numeru zamówienia. DocBits używa wyrażeń regularnych w dwóch miejscach: do klasyfikowania dokumentów za pomocą Regex Manager oraz w skryptach do odczytywania lub czyszczenia wartości.

## Klasyfikowanie dokumentów za pomocą Regex Manager

Regex Manager klasyfikuje dokument, wyszukując w jego tekście wzorzec. Jeśli wzorzec pasuje, dokument otrzymuje typ dokumentu (a w przypadku wzorca pochodzenia także pochodzenie), do którego wzorzec należy. Wzorzec dla „Gutschrift” może na przykład sklasyfikować dokument jako notę kredytową.

Pracujesz z nim podczas tworzenia własnego typu dokumentu: w kroku tworzenia wybierz **Regex** zamiast **Auto**. Na kartach typów dokumentów nie ma osobnej pozycji Regex. Kroki opisano w artykule [Regex Manager](../../../../setup/document-types/regex-manager.md).

## Wyrażenia regularne w skryptach

Skrypty mogą wyszukiwać i zamieniać tekst za pomocą funkcji `re_search`, `re_sub` i `re_findall`, na przykład aby wyodrębnić numer zamówienia z tekstu dokumentu lub usunąć niechciane znaki z numeru faktury. Zobacz [Funkcje pomocnicze](../script/scripting-in-docbits/utility-functions.md) oraz [Skrypty w DocBits](../script/scripting-in-docbits/README.md).

## Pisanie i testowanie wzorca

1. Zapisz, co wzorzec ma znajdować, i zbierz rzeczywiste przykłady, także wartości, które **nie** mogą pasować.
2. Utrzymuj wzorzec jak najprostszy. Użyj `\d` dla cyfry, `\w` dla litery, cyfry lub podkreślenia, `\s` dla spacji, `.` dla dowolnego znaku, `?` dla zera lub jednego wystąpienia, `+` dla jednego lub więcej i `*` dla dowolnej liczby powtórzeń. Znaki specjalne, takie jak `.`, poprzedź ukośnikiem odwrotnym, jeśli chodzi o sam znak.
3. Bądź na tyle precyzyjny, by uniknąć fałszywych dopasowań, na przykład `Order number:\s*(\d+)` zamiast `\d+`.
4. Przetestuj na dokumentach różnych dostawców i o różnych układach, zanim zaczniesz polegać na wzorcu. W środowisku klienta najpierw testuj w organizacji testowej.
5. Opisz, do czego służy wzorzec, aby współpracownicy mogli go utrzymywać.

Jeśli wzorzec dopasowuje zbyt wiele, sprawdź zachłanne części, takie jak `.*`, i uczyń je bardziej precyzyjnymi. Jeśli nic nie dopasowuje, sprawdź spacje, podziały wierszy i znaki specjalne w tekście dokumentu.
