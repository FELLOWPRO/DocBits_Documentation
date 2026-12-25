# Instrukcje AI

[AI Table](README.md) · [Structured Output dla tabel](structured-output.md)

## Podaj instrukcje dla AI

Pod tabelą karta **Instrukcje dla sztucznej inteligencji** mówi AI, co ma zrobić inaczej. Ma dwa pola i cztery przyciski, z których będziesz korzystać cały czas.

<figure><img src="../../../.gitbook/assets/ai-table-instructions-pl.png" alt="Karta Instrukcje dla sztucznej inteligencji z promptem, dodatkowymi kolumnami i przyciskami"><figcaption><p>Karta Instrukcje dla sztucznej inteligencji.</p></figcaption></figure>

* **Prompt dla sztucznej inteligencji.** Napisz po jednej instrukcji w wierszu, zwykłym językiem. Wpisz **@**, aby wstawić nazwę kolumny, dzięki czemu AI dokładnie wie, o którą kolumnę chodzi.
* **Dodatkowe kolumny dla sztucznej inteligencji.** Wybierz kolumny, które AI ma zwrócić oprócz zwykłych.
* **Status szkolenia.** Chip pokazuje **Szkolenie zastosowane**, gdy w ostatnim uruchomieniu użyto zapisanego szkolenia, albo **Brak zastosowanego szkolenia**.

<figure><img src="../../../.gitbook/assets/ai-table-prompt-mention-pl.png" alt="Wpisanie @ otwiera listę kolumn tabeli"><figcaption><p>Wpisz <strong>@</strong> w prompcie, aby wybrać kolumnę. Gdy tylko coś się zmieni, obok przycisku <strong>Zastosuj</strong> pojawia się <strong>Zmiana testu</strong>.</p></figcaption></figure>

{% hint style="warning" %}
Zmieniony prompt sprawia, że AI odczytuje tabelę ponownie i może zmienić każdą kolumnę, nie tylko tę, o którą Ci chodziło. Sprawdź potem całą tabelę.
{% endhint %}

### Zasugeruj za pomocą Nexus

Nie wiesz, co napisać? Kliknij **Zasugeruj za pomocą Nexus**. DocBits analizuje ekstrakcję tego dokumentu i proponuje instrukcje lub dodatkowe kolumny. Nic nie jest stosowane, dopóki nie klikniesz **Wstaw** (dodaje wiersz do promptu) lub **Dodaj kolumnę**.

<figure><img src="../../../.gitbook/assets/ai-table-nexus-suggest-pl.png" alt="Sugestia Nexus z przyciskiem Wstaw"><figcaption><p>Sugestia z Nexus. <strong>Wstaw</strong> kopiuje ją do promptu.</p></figcaption></figure>

Jeśli Twoja organizacja wyłączyła doradcę AI, DocBits informuje o tym zamiast składać sugestie.

### Test, zastosowanie, zapis: co robi każdy przycisk

| Przycisk | Co się dzieje | Zapisane dla kolejnych dokumentów? |
| --- | --- | --- |
| **Zmiana testu** | Uruchamia Twoją zmianę i pokazuje porównanie. **Nic nie jest zapisywane**, ani w dokumencie, ani jako reguła. | Nie |
| **Zastosuj** | Odbudowuje tabelę z Twoimi zmianami i umieszcza wynik w tym dokumencie w edytorze. AI odczytuje tabelę ponownie tylko wtedy, gdy zmienił się prompt lub dodatkowe kolumny; w przeciwnym razie DocBits używa zapisanego wyniku AI. Wynik staje się trwały dopiero po zapisaniu dokumentu. | Nie |
| **Zapisz jako szkolenie** (podpowiedź *Zapisz zasady*) | Zapisuje prompt, dodatkowe kolumny, mapowanie kolumn, ukryte kolumny, formaty kwot i ustawienia **Extract From** dla tego układu dostawcy. Kolejne dokumenty o tym układzie są odczytywane w ten sam sposób. | Tak |
| **Usuwać** (podpowiedź *Usuń zasady*) | Usuwa zapisane reguły tabeli tego układu dostawcy, bez dodatkowego potwierdzenia, i ponownie wyodrębnia tabelę bez nich. Usuwa także klasyczne szkolenie tabeli zapisane dla tego samego układu. Zapisz dokument, aby zachować nową tabelę. | Usuwa je |
| **Eksport** | Pobiera tabelę jako plik CSV. | Nie |

{% hint style="info" %}
Zmiany mapowania nagłówków, **Usuń kolumnę**, **Formatowanie kwoty**, **Extract From** i **Przywróć kolumnę tabeli** działają jak **Zastosuj**: od razu odbudowują tabelę dla tego dokumentu i są zapisywane razem z dokumentem, a nie jako reguła. Tylko **Zapisz jako szkolenie** uczy DocBits na potrzeby kolejnych dokumentów.
{% endhint %}

Jeśli dokument ma już pozycje dopasowane do zamówienia zakupu, Zastosuj i zapis ostrzegają, że **możesz utracić połączenia z zamówieniem**. Wybierz **Zrobione**, aby kontynuować, i dopasuj ponownie później.

<figure><img src="../../../.gitbook/assets/ai-table-test-change-pl.png" alt="Okno Zmiana testu z czterema zmienionymi komórkami w kolumnie DESCRIPTION"><figcaption><p>Okno <strong>Zmiana testu</strong> porównuje nowy wynik z tabelą, którą widzisz teraz. Tutaj instrukcja zmieniła cztery opisy na wielkie litery.</p></figcaption></figure>

Okno **Zmiana testu** zlicza, co by się zmieniło: zmienione komórki, dodane kolumny, brakujące kolumny i ponownie przypisane kolumny. Każda komórka jest oznaczona jako **W dodatku**, **Zmieniono**, **Zaginiony**, **Ponownie przypisany** lub **Bez zmian**. Na dole okno wymienia dowody dla uruchomienia: *Skuteczne wskazówki*, *Wybrane szkolenie*, *Polityka kolumnowa* i *Użyto nadpisań żądań*. Wybierz **Zastosuj wynik do tego dokumentu**, aby go przejąć (a następnie zapisz dokument), albo **Wyrzucać**, aby go odrzucić. Jeśli po teście zmienisz prompt, wynik jest oznaczany jako nieaktualny i musisz przetestować ponownie.

Po **Zapisz jako szkolenie** DocBits informuje, że szkolenie zostanie użyte przy następnym ponownym przetwarzaniu; bieżące uruchomienie jeszcze go nie użyło. Sprawdź przy następnym dokumencie o tym układzie, czy chip pokazuje **Szkolenie zastosowane**.

### Ponowne wyodrębnianie tabeli AI krok po kroku <a id="re-extract-the-ai-table-step-by-step"></a>

1. Otwórz dokument na ekranie walidacji i wybierz zakładkę **Wyodrębniona tabela AI**. Musisz mieć możliwość edycji dokumentu.
2. Pod tabelą zmień **Prompt dla sztucznej inteligencji** lub **Dodatkowe kolumny dla sztucznej inteligencji**. Bez zmiany w tym miejscu AI nie odczyta tabeli ponownie.
3. Wybierz **Zmiana testu**, aby najpierw porównać, a potem **Zastosuj wynik do tego dokumentu**. Możesz też od razu wybrać **Zastosuj**.
4. Jeśli dokument jest dopasowany do zamówienia, pojawia się ostrzeżenie. **Zrobione** kontynuuje i usuwa dopasowania; potem dopasuj wiersze ponownie.
5. Sprawdź całą tabelę, a następnie zapisz dokument. Bez zapisania nowa tabela zostanie utracona.
6. Jeśli kolejne dokumenty o tym układzie mają być odczytywane tak samo, wybierz **Zapisz jako szkolenie**.

Inne sposoby ponownego wyodrębnienia tabeli, na przykład po zmianie modelu AI: [Ponowne wyodrębnianie tabeli AI](README.md#re-extract-the-ai-table).
