# Ustawianie walidacji i wyniku dopasowania

**Wymuszenie walidacji**, **OCR** i **Wynik dopasowania** decydują, kiedy wartość pola wymaga uwagi człowieka. Są to osobne ustawienia i można je ustawić dla każdego pola typu dokumentu.

Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, wybierz **Pola** na karcie typu dokumentu i użyj **Szukaj według nazwy**, aby znaleźć pole, na przykład `invoice_id` (wyświetlane jako **Numer faktury**). Po każdej zmianie kliknij **Zapisz ustawienia**.

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-pl.png" alt="Wiersz pola invoice_id (Numer faktury) z osobnymi kolumnami Wymuszenie walidacji, OCR i Wynik dopasowania"><figcaption><p>Wymuszenie walidacji, OCR i Wynik dopasowania to osobne kolumny w wierszu pola.</p></figcaption></figure>

## Wymuszenie walidacji

Gdy **Wymuszenie walidacji** jest włączone, użytkownik musi potwierdzić wartość pola na ekranie walidacji. Do tego czasu pole jest zgłaszane jako „wymaga walidacji”, a dokument nie jest gotowy. Używaj go dla wartości, w których błąd jest kosztowny, takich jak kwoty lub dane bankowe.

* Jest niezależne od **Wymagany**. **Wymagany** sprawdza tylko, czy pole ma wartość; oznaczenie pola jako wymaganego nie włącza Wymuszenia walidacji.
* Pole wyboru jest zablokowane dla pól **Ukryty**; włączenie **Ukryty** wyłącza też Wymuszenie walidacji.
* Nie tworzy reguły porównania ani wyrażenia regularnego. Niestandardowe kontrole konfiguruje się osobno, zob. [Niestandardowe reguły walidacji](../custom-validation-rules.md).

## Próg OCR

Wartość **OCR** to minimalna pewność rozpoznania (od 0 do 100), jakiej wymaga wartość. Jeśli pewność wyodrębnionej wartości jest niższa i nikt jeszcze nie potwierdził pola, DocBits oznacza pole komunikatem o „niskiej pewności”, aby użytkownik je sprawdził.

## Próg wyniku dopasowania

Wartość **Wynik dopasowania** to minimalny wynik dopasowania (od 0 do 100), jakiego wymaga wartość. Jeśli wynik wyodrębnionej wartości jest niższy i nikt jeszcze nie potwierdził pola, DocBits oznacza pole komunikatem o „niskim wyniku dopasowania”.

## Wartości domyślne i wartości dla pojedynczych pól

* Każdy wiersz pola ma własną wartość **OCR** i **WYNIK DOPASOWANIA**, ustawioną na 50, o ile nie zmieniono. Suwaki u góry zapisują swoją wartość we wszystkich wierszach naraz i zastępują wartości pojedynczych pól.
* Wartość w wierszu pola dotyczy tylko tego pola; nie ma dziedziczenia z suwaków.
* Wyższy próg powoduje więcej ostrzeżeń i więcej ręcznych kontroli; niższy próg powoduje ich mniej. Zacznij od wartości domyślnych i zmieniaj próg tylko dla pól, które regularnie powodują błędne wartości lub zbędne ostrzeżenia.
* **Przywróć ustawienia domyślne** resetuje wszystkie ustawienia pól typu dokumentu (nie tylko progi), natychmiast i bez potwierdzenia. Używaj go tylko wtedy, gdy chcesz odrzucić wszystkie własne ustawienia.

Pole jest sprawdzane w tej kolejności: **Wymagany** (brak wartości), następnie **Wymuszenie walidacji**, a potem progi OCR i Wyniku dopasowania.

Informacje o pozostałych kolumnach znajdziesz w [Pola](README.md) i [Konfigurowanie właściwości pól](configuring-field-properties-1.md).

**Kiedy dopasowanie jest wiarygodne?** · [Diagnostyka](../../../../../practice/50-cases.md#set-6)
