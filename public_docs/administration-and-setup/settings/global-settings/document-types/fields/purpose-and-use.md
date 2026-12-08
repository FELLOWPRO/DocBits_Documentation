# Cel i zastosowanie

**Ustawienia pola** określają dla każdego typu dokumentu, jak traktowane jest każde pole podczas przetwarzania i walidacji: czy musi być wypełnione, czy użytkownicy mogą je widzieć lub edytować, czy człowiek musi je potwierdzić oraz jak pewne musi być rozpoznanie, zanim wartość zostanie zaakceptowana bez ostrzeżenia.

Otwórz stronę w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i wybierz **Pola** na karcie typu dokumentu.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-pl.png" alt="Strona Ustawienia pola typu dokumentu Faktura z suwakami rozpoznawania u góry i grupą Szczegóły faktury z jednym wierszem na pole poniżej"><figcaption><p>Ustawienia pola typu dokumentu Faktura: suwaki rozpoznawania u góry, poniżej po jednym wierszu na pole.</p></figcaption></figure>

## Kiedy zmieniać ustawienia pól

* Wartość regularnie brakuje lub jest błędna, a użytkownicy nie mogą ukończyć dokumentu bez niej: oznacz pole jako **Wymagany**.
* Wartość musi być zawsze sprawdzona przez człowieka, na przykład kwota, która jest wypłacana: użyj **Wymuszenia walidacji**.
* Wartość jest tylko wyświetlana informacyjnie lub wypełniana przez skrypt: użyj **Tylko do czytania** lub **Ukryty**.
* Zbyt wiele pól jest oznaczanych ostrzeżeniem o niskiej pewności lub niskim dopasowaniu, albo zbyt mało: dostosuj progi **OCR** i **Wynik dopasowania**.

## O czym pamiętać

* Zmiana dotyczy tylko wybranego typu dokumentu. Inne typy dokumentów zachowują własne ustawienia.
* Zmiany w wierszach pól są stosowane po kliknięciu **Zapisz ustawienia**. **Przywróć ustawienia domyślne**, **Utwórz pole** i **Utwórz nową grupę** działają natychmiast.
* Ustawienia takie jak **Wymagany** i **Wymuszenie walidacji** zmieniają to, co użytkownicy muszą zrobić, zanim dokument będzie mógł zostać zwalidowany. Po każdej zmianie sprawdź kilka prawdziwych dokumentów, najlepiej najpierw w organizacji testowej.

Szczegóły każdej kolumny opisano w [Pola](README.md) i [Konfigurowanie właściwości pól](configuring-field-properties-1.md).
