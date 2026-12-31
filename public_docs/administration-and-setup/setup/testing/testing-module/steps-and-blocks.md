# Gotowe kroki i bloki

Ta strona opisuje, jak zbudować szablon w edytorze ([Szablony](templates.md)): grupy kroków, ustawienia
**Zaawansowane** kroku, gotowe bloki oraz to, jak test przekazuje wartości z jednego kroku do następnego.

## Dodawanie kroku

W edytorze szablonu wybierz **+ Dodaj krok**. Menu **Co powinno się wydarzyć dalej?** zawiera listę kroków. Pięć
podstawowych kroków to **Otwórz stronę**, **Kliknij**, **Wpisz coś**, **Poczekaj, aż coś będzie widoczne** i **Sprawdź**.
Cztery **grupy** zawierają bardziej wyspecjalizowane kroki. Wybierz grupę, aby zobaczyć jej kroki:

| Grupa | Kroki |
|---|---|
| **Tabela** | **Sprawdź wiersz tabeli**, **Kliknij wiersz tabeli**, **Sprawdź liczbę**. Dla list, takich jak lista dokumentów na dashboardzie. |
| **Strona** | **Sprawdź adres strony**, **Załaduj stronę ponownie** (zobacz [Przeładowanie i wznowienie](reload-and-resume.md)), **Najedź na element**. |
| **Dokument** | **Czekaj na status dokumentu**: czeka, aż dokument osiągnie status, na przykład *Gotowy do walidacji*. |
| **Wartości** | **Zapamiętaj wartość**: zachowuje tekst ze strony dla późniejszych kroków. |

**Gotowe bloki** dodają kilka kroków naraz (zobacz poniżej). **Więcej …** oferuje dalsze kroki: wybierz opcję, prześlij plik, naciśnij klawisz,
przełącz przełącznik i zrób zrzut ekranu (kroki zrzutu ekranu są pomijane przez runner w przeglądarce).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups-pl.png" alt="Menu dodawania kroku z rozwiniętą grupą Strona"><figcaption><p>W grupie Strona możesz sprawdzić adres strony, ponownie ją załadować lub najechać kursorem na element.</p></figcaption></figure>

Aby wskazać krok na element strony, wybierz go z listy lub użyj **Pick in app**
([Wskazywanie elementu w aplikacji](pick-in-app.md)).

## Ustawienia zaawansowane kroku

Każdy krok ma wiersz **Zaawansowane**. Wybierz go, aby otworzyć ustawienia tego kroku. Zwinięty wiersz pokazuje to, co
zmieniono, na przykład *Zaawansowane · 120 s* lub *Zaawansowane · Porządkowanie*.

| Ustawienie | Znaczenie |
|---|---|
| **Limit czasu (sekundy)** | Jak długo krok może trwać, maksymalnie 120 sekund. Pozostaw puste, aby użyć domyślnych 30 sekund. Kroki, które czekają na dokument, mają własny, dłuższy limit. |
| **Ponowne próby** | Jak często DocBits powtarza krok, jeśli się nie powiedzie (0 do 3). |
| **Krok opcjonalny (niepowodzenie nie powoduje niepowodzenia testu)** | Jeśli krok się nie powiedzie, log pokazuje go jako pominięty wraz z jego błędem, a test jest kontynuowany. |
| **Continue on failure** | Tylko w krokach z sekcji **Sprawdzenie**: test jest kontynuowany po nieudanym sprawdzeniu i nie przechodzi na końcu. W przeciwieństwie do kroku opcjonalnego błąd pozostaje widoczny jako odchylenie przebiegu. |
| **Sekcja** | **Przygotowanie**, **Sprawdzenie** lub **Porządkowanie**. Domyślnie **Sprawdzenie**. |

Sekcja **Przygotowanie** służy do przygotowania testu. Sekcja **Sprawdzenie** zawiera właściwy test. Kroki w sekcji **Porządkowanie** usuwają to, co test pozostawił
po sobie, na przykład dokument, który przesłał. **Kroki czyszczące uruchamiają się nawet wtedy, gdy test się nie powiódł** lub przekroczył limit czasu, a
nieudany krok czyszczący nigdy nie zmienia wyniku testu. Muszą być ostatnimi krokami szablonu; edytor zgłasza błąd, jeśli po kroku czyszczącym następuje
zwykły krok. Nie są uruchamiane, jeśli zatrzymasz test lub zamkniesz kartę.
Szablon z krokami czyszczącymi jest zapisywany jako schema 1.3 (zobacz [Dla developerów](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step-pl.png" alt="Ustawienia zaawansowane kroku z wybraną sekcją Porządkowanie"><figcaption><p>DocBits wykonuje kroki porządkowania także wtedy, gdy test kończy się niepowodzeniem.</p></figcaption></figure>

**Continue on failure** jest oferowane tylko w krokach z sekcji **Sprawdzenie**, na przykład **Check field**. Dzięki niemu nieudane
sprawdzenie nie zatrzymuje ani testu, ani następnego pliku szablonu regresyjnego: log rejestruje nieprawidłową wartość, a
test kończy się jako nieudany. Pozostaw tę opcję wyłączoną, gdy nieudane sprawdzenie musi zatrzymać test na tym kroku.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Ustawienia oczekiwania na status dokumentu z limitem czasu 600 sekund"><figcaption><p>W angielskiej wersji opcja <strong>Continue on failure</strong> pozwala kontynuować test po błędzie.</p></figcaption></figure>

## Gotowe bloki

Wybierz **+ Dodaj krok**, a następnie **Gotowe bloki**. Blok dodaje kroki typowej sekwencji wraz z
potrzebnymi parametrami. Każdy krok możesz później zmienić.

| Blok | Co dodaje |
|---|---|
| **Prześlij dokument** | Otwiera dashboard, otwiera okno przesyłania, wybiera plik testowy i potwierdza. |
| **Sprawdź pole dokumentu** | Otwiera dokument i porównuje pole z oczekiwaną wartością. |
| **Sprawdź status eksportu** | Otwiera dokument i porównuje jego status. |
| **Prześlij dokument i poczekaj na przetworzenie** | Przesyła plik testowy, zapamiętuje nowy dokument i czeka na jego status. |
| **Znajdź wiersz w tabeli** | Sprawdza, czy wiersz listy dashboardu o podanym numerze faktury istnieje, i otwiera go. |
| **Zapamiętaj wartość** | Zachowuje tekst ze strony dla późniejszych kroków. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks-pl.png" alt="Lista gotowych bloków w menu dodawania kroku"><figcaption><p>Gotowy blok dodaje kilka kroków naraz. Jeden z bloków przesyła dokument i czeka na zakończenie przetwarzania.</p></figcaption></figure>

### Upload document and wait until processed

Użyj tego bloku, gdy późniejszy krok potrzebuje dokumentu, który test właśnie przesłał. Rozpoznaje nowy dokument
samodzielnie, a nie po pierwszym wierszu listy, więc starszy dokument nigdy nie zostanie wybrany przez pomyłkę. Następnie odczytuje
`document_id` z **Field value → Validation header**, zapamiętuje go do sprawdzenia statusu i czeka, aż
dokument osiągnie oczekiwany status (domyślnie *Gotowy do walidacji*, maksymalnie 10 minut; zatrzymuje się natychmiast, jeśli
dokument otrzyma status *Błąd*).
Dodaje wartości wejściowe **fixture** (plik testowy) i **expected_status** oraz podnosi czas całego testu do co najmniej 15 minut.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Blok przesyłania pliku odczytuje document_id z nagłówka ekranu walidacji"><figcaption><p>Widok w języku angielskim pokazuje przesyłanie dokumentu i oczekiwanie na zakończenie przetwarzania.</p></figcaption></figure>

{% hint style="info" %}
**Gdzie trafiają przesyłane pliki:** jeśli Twoja organizacja ma podorganizacje i dashboard pokazuje je wszystkie, okno przesyłania
zwykle pyta, do której podorganizacji należy dokument. Test nie może odpowiedzieć na to pytanie. Gdy
test działa w karcie, plik trafia do **pierwszej podorganizacji oferowanej przez okno**, bez pytania.
Poza testem nic się nie zmienia. Aby przesłać plik do konkretnej podorganizacji, uruchom test z widoku tej
podorganizacji.
{% endhint %}

### Find row in table

Blok sprawdza, czy lista dashboardu ma wiersz o podanym numerze faktury (wartość wejściowa **row_value**)
i otwiera go. Aby wyszukać po innej kolumnie, zmień kolumnę i wartość w kroku. Oba kroki należą do
grupy **Tabela**; **Sprawdź liczbę** liczy wiersze lub dowolny inny element.

## Zapamiętaj wartość i użyj jej później

Test często potrzebuje wartości, która istnieje tylko podczas jego działania, na przykład ID dokumentu, który właśnie przesłał.

1. Dodaj **Zapamiętaj wartość** (grupa **Wartości**). Wybierz, skąd pochodzi wartość: tekst ze strony, adres
   strony (część ścieżki lub parametr zapytania) albo komórka wiersza tabeli. Wpisz nazwę w **Zapamiętaj jako**,
   na przykład `document_id`. Włącz **Traktuj jako tajne (nigdy nie jest pokazywane)** dla wartości, które nie mogą pojawić się nigdzie.
2. W późniejszym kroku wybierz zapamiętaną wartość zamiast ją wpisywać. Krok pokazuje chip taki jak
   *document_id · zapamiętane*. W JSON szablonu jest zapisana jako `{{vars.document_id}}`.

W kroku można użyć dwóch rodzajów wartości:

| Rodzaj | Zapis | Pochodzenie | Przykład |
|---|---|---|---|
| **Wartość wejściowa** | `{{params.name}}` | Zapisane [wejście](inputs.md): jest takie samo dla każdego uruchomienia tego wejścia. Utwórz je przyciskiem parametru obok wartości. | *fixture · zmienia się w każdym przebiegu* |
| **Zapamiętana wartość** | `{{vars.name}}` | Wcześniejszy krok **Zapamiętaj wartość** w tym samym przebiegu. | *document_id · zapamiętane* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait-pl.png" alt="Kroki zapamiętywania identyfikatora dokumentu i sprawdzania jego statusu"><figcaption><p>Pierwszy krok zapisuje identyfikator jako document_id. Następny czeka, aż ten sam dokument uzyska status Gotowy do walidacji.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value-pl.png" alt="Przesyłanie pliku testowego wskazanego przez parametr fixture"><figcaption><p>Parametr fixture pozwala użyć innego pliku przy każdym uruchomieniu testu bez zmiany kroku.</p></figcaption></figure>

Zapamiętana wartość istnieje tylko dla bieżącego przebiegu i nigdy nie jest zapisywana w szablonie ani w logu. Zapamiętane
wartości przetrwają [przeładowanie strony](reload-and-resume.md) w teście, o ile nie są oznaczone jako tajne.
