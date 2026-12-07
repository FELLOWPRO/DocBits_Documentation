# Rozwiązywanie problemów

Typowe problemy z polami i sposób znalezienia stojącego za nimi ustawienia. Wszystkie ustawienia znajdują się na stronie **Ustawienia pola**: **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, a następnie **Pola** na karcie typu dokumentu.

| Objaw | Co sprawdzić |
| --- | --- |
| Pole pozostaje puste po ekstrakcji | W wierszu pola sprawdź **Użyj sztucznej inteligencji**. **Nie** oznacza, że ekstrakcja AI nie wypełnia pola; **Domyślne** zachowuje wbudowane zachowanie pola. |
| Dokumentu nie można zwalidować, a pole jest oznaczone jako wymagane | Pole jest **Wymagany** i nie ma wartości. Wypełnij pole lub wyłącz **Wymagany** dla typu dokumentu, jeśli wartość nie zawsze występuje. |
| Pole pokazuje „wymaga walidacji” | **Wymuszenie walidacji** jest włączone dla pola. Użytkownik musi potwierdzić wartość na ekranie walidacji. Wyłącz je tylko wtedy, gdy wartość nie wymaga ręcznej kontroli. |
| Pole pokazuje komunikat o niskiej pewności lub niskim wyniku dopasowania | Pewność rozpoznania jest poniżej progu **OCR** lub dopasowanie jest poniżej progu **Wynik dopasowania** pola (albo domyślnych suwaków u góry). Sprawdź wartość; obniż próg tylko wtedy, gdy ostrzeżenia nie są przydatne. |
| Pola nie można edytować | Dla pola włączone jest **Tylko do czytania**. |
| Pole nie jest wyświetlane | Dla pola włączone jest **Ukryty**. Włączenie Ukryty wyłącza też Wymagany i Wymuszenie walidacji. |
| Zmiana nie ma efektu | Nie kliknięto **Zapisz ustawienia** albo zmieniono inny typ dokumentu. Ustawienia są zapisywane dla każdego typu dokumentu. |
| Wiele pól zmieniło się naraz | Pole wyboru w nagłówku kolumny włącza lub wyłącza tę kolumnę dla wszystkich pól typu dokumentu. Przejrzyj wiersze przed zapisem lub pamiętaj, że **Przywróć ustawienia domyślne** resetuje wszystkie ustawienia pól typu dokumentu natychmiast, bez potwierdzenia. Suwaki OCR i Wyniku dopasowania nadpisują wartość każdego wiersza. |

Znaczenie każdej kolumny opisano w [Pola](README.md) i [Ustawianie walidacji i wyniku dopasowania](setting-validation-and-match-score.md).
