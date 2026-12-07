# Zarządzanie danymi treningowymi

Lista treningowa na stronie [Trenowanie modelu](README.md) pokazuje według nazwy pliku dokumenty przykładowe zaimportowane dla typu dokumentu. Przykładów treningowych, które DocBits zbiera automatycznie z przetworzonych dokumentów, tu nie ma; są jedynie liczone w **Eksportowano** i **Company Σ**. Możesz dodawać dokumenty i ponownie je usuwać.

## Dodawanie dokumentów

Użyj **Import**, aby dodać dokumenty PDF, zob. [Import przykładowych dokumentów do trenowania modelu](import-data-model-training.md). Dokumentu, który już jest na liście, nie można dodać dwa razy.

## Usuwanie dokumentów

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i wybierz **Szkolenie modelowe** na karcie typu dokumentu.
2. W wierszu dokumentu otwórz menu z trzema kropkami w kolumnie **Actions** i wybierz **Delete**.

Usuwaj dokumenty, które nie są reprezentatywne, należą do innego typu dokumentu lub zostały zaimportowane przez pomyłkę. **Delete** działa natychmiast, nie prosi o potwierdzenie i nie można go cofnąć.

Edycja dokumentu treningowego, jego etykiet lub metadanych nie jest możliwa. Aby poprawić próbkę, usuń ją i zaimportuj poprawiony plik.

## Po zmianach

Kliknij ponownie **Trenuj model**, aby model użył zmienionej listy, a następnie sprawdź wynik za pomocą [Test klasyfikacji](testing-the-model.md).
