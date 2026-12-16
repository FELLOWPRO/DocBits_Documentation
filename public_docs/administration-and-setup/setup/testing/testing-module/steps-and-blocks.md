# Gotowe kroki i bloki

Ta strona opisuje, jak zbudować szablon w edytorze ([Szablony](templates.md)): grupy kroków, ustawienia
**Advanced** kroku, gotowe bloki oraz to, jak test przekazuje wartości z jednego kroku do następnego.

## Dodawanie kroku

W edytorze szablonu wybierz **+ Add step**. Menu **What should happen next?** zawiera listę kroków. Pięć
podstawowych kroków to **Open page**, **Click**, **Enter something**, **Wait until something is visible** i **Check**.
Cztery **grupy** zawierają bardziej wyspecjalizowane kroki. Wybierz grupę, aby zobaczyć jej kroki:

| Grupa | Kroki |
|---|---|
| **Table** | **Check table row**, **Click table row**, **Check count**. Dla list, takich jak lista dokumentów na dashboardzie. |
| **Page** | **Check page address**, **Reload page** (zobacz [Przeładowanie i wznowienie](reload-and-resume.md)), **Hover over element**. |
| **Document** | **Wait for document status**: czeka, aż dokument osiągnie status, na przykład *Ready for validation*. |
| **Values** | **Remember value**: zachowuje tekst ze strony dla późniejszych kroków. |

**Ready-made blocks** dodają kilka kroków naraz (zobacz poniżej). **More …** oferuje dalsze kroki: wybierz opcję, prześlij plik, naciśnij klawisz,
przełącz przełącznik i zrób zrzut ekranu (kroki zrzutu ekranu są pomijane przez runner w przeglądarce).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups.png" alt="Add step menu with the groups Table, Page, Document and Values; the group Page is open"><figcaption><p>Add step menu with the groups Table, Page, Document and Values; the group Page is open</p></figcaption></figure>

Aby wskazać krok na element strony, wybierz go z listy lub użyj **Pick in app**
([Wskazywanie elementu w aplikacji](pick-in-app.md)).

## Ustawienia zaawansowane kroku

Każdy krok ma wiersz **Advanced**. Wybierz go, aby otworzyć ustawienia tego kroku. Zwinięty wiersz pokazuje to, co
zmieniono, na przykład *Advanced · 120 s* lub *Advanced · Cleanup*.

| Ustawienie | Znaczenie |
|---|---|
| **Time limit (seconds)** | Jak długo krok może trwać, maksymalnie 120 sekund. Pozostaw puste, aby użyć domyślnych 30 sekund. Kroki, które czekają na dokument, mają własny, dłuższy limit. |
| **Retries** | Jak często DocBits powtarza krok, jeśli się nie powiedzie (0 do 3). |
| **Optional step (failure does not fail the test)** | Jeśli krok się nie powiedzie, log pokazuje go jako pominięty wraz z jego błędem, a test jest kontynuowany. |
| **Continue on failure** | Tylko w krokach **Check**: test jest kontynuowany po nieudanym sprawdzeniu i nie przechodzi na końcu. W przeciwieństwie do kroku opcjonalnego błąd pozostaje widoczny jako odchylenie przebiegu. |
| **Section** | **Prepare**, **Check** lub **Cleanup**. Domyślnie **Check**. |

Kroki **Prepare** przygotowują test. Kroki **Check** to sam test. Kroki **Cleanup** usuwają to, co test pozostawił
po sobie, na przykład dokument, który przesłał. **Kroki czyszczące uruchamiają się nawet wtedy, gdy test się nie powiódł** lub przekroczył limit czasu, a
nieudany krok czyszczący nigdy nie zmienia wyniku testu. Muszą być ostatnimi krokami szablonu; edytor zgłasza błąd, jeśli po kroku czyszczącym następuje
zwykły krok. Nie są uruchamiane, jeśli zatrzymasz test lub zamkniesz kartę.
Szablon z krokami czyszczącymi jest zapisywany jako schema 1.3 (zobacz [Dla developerów](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step.png" alt="Advanced settings of a step: time limit, retries, optional step and section, with Cleanup selected"><figcaption><p>Advanced settings of a step: time limit, retries, optional step and section, with Cleanup selected</p></figcaption></figure>

**Continue on failure** jest oferowane tylko w krokach **Check**, na przykład **Check field**. Dzięki niemu nieudane
sprawdzenie nie zatrzymuje ani testu, ani następnego pliku szablonu regresyjnego: log rejestruje nieprawidłową wartość, a
test kończy się jako nieudany. Pozostaw tę opcję wyłączoną, gdy nieudane sprawdzenie musi zatrzymać test na tym kroku.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Advanced settings of a Wait for document status step: time limit 600 seconds, Optional step and Continue on failure, Section Check"><figcaption><p>Ustawienia zaawansowane kroku <strong>Wait for document status</strong> z <strong>Continue on failure</strong>.</p></figcaption></figure>

## Gotowe bloki

Wybierz **+ Add step**, a następnie **Ready-made blocks**. Blok dodaje kroki typowej sekwencji wraz z
potrzebnymi parametrami. Każdy krok możesz później zmienić.

| Blok | Co dodaje |
|---|---|
| **Upload a document** | Otwiera dashboard, otwiera okno przesyłania, wybiera plik testowy i potwierdza. |
| **Check a document field** | Otwiera dokument i porównuje pole z oczekiwaną wartością. |
| **Check export status** | Otwiera dokument i porównuje jego status. |
| **Upload document and wait until processed** | Przesyła plik testowy, zapamiętuje nowy dokument i czeka na jego status. |
| **Find row in table** | Sprawdza, czy wiersz listy dashboardu o podanym numerze faktury istnieje, i otwiera go. |
| **Remember value** | Zachowuje tekst ze strony dla późniejszych kroków. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks.png" alt="Ready-made blocks in the Add step menu"><figcaption><p>Ready-made blocks in the Add step menu</p></figcaption></figure>

### Upload document and wait until processed

Użyj tego bloku, gdy późniejszy krok potrzebuje dokumentu, który test właśnie przesłał. Rozpoznaje nowy dokument
samodzielnie, a nie po pierwszym wierszu listy, więc starszy dokument nigdy nie zostanie wybrany przez pomyłkę. Następnie odczytuje
`document_id` z **Field value → Validation header**, zapamiętuje go do sprawdzenia statusu i czeka, aż
dokument osiągnie oczekiwany status (domyślnie *Ready for validation*, maksymalnie 10 minut; zatrzymuje się natychmiast, jeśli
dokument otrzyma status *Error*).
Dodaje wartości wejściowe **fixture** (plik testowy) i **expected_status** oraz podnosi czas całego testu do co najmniej 15 minut.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Steps of the block Upload document and wait until processed, with document_id read from the validation header"><figcaption><p>Steps of the block Upload document and wait until processed</p></figcaption></figure>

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
grupy **Table**; **Check count** liczy wiersze lub dowolny inny element.

## Zapamiętaj wartość i użyj jej później

Test często potrzebuje wartości, która istnieje tylko podczas jego działania, na przykład ID dokumentu, który właśnie przesłał.

1. Dodaj **Remember value** (grupa **Values**). Wybierz, skąd pochodzi wartość: tekst ze strony, adres
   strony (część ścieżki lub parametr zapytania) albo komórka wiersza tabeli. Wpisz nazwę w **Remember as**,
   na przykład `document_id`. Włącz **Treat as secret (never shown)** dla wartości, które nie mogą pojawić się nigdzie.
2. W późniejszym kroku wybierz zapamiętaną wartość zamiast ją wpisywać. Krok pokazuje chip taki jak
   *document_id · remembered*. W JSON szablonu jest zapisana jako `{{vars.document_id}}`.

W kroku można użyć dwóch rodzajów wartości:

| Rodzaj | Zapis | Pochodzenie | Przykład |
|---|---|---|---|
| **Input** | `{{params.name}}` | Zapisane [wejście](inputs.md): jest takie samo dla każdego uruchomienia tego wejścia. Utwórz je przyciskiem parametru obok wartości. | *fixture · changes per run* |
| **Remembered value** | `{{vars.name}}` | Wcześniejszy krok **Remember value** w tym samym przebiegu. | *document_id · remembered* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait.png" alt="Remember value stores the document ID; the next step waits for that document"><figcaption><p>Remember value stores the document ID; the next step waits for that document</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value.png" alt="A step that uses the input value fixture"><figcaption><p>A step that uses the input value fixture</p></figcaption></figure>

Zapamiętana wartość istnieje tylko dla bieżącego przebiegu i nigdy nie jest zapisywana w szablonie ani w logu. Zapamiętane
wartości przetrwają [przeładowanie strony](reload-and-resume.md) w teście, o ile nie są oznaczone jako tajne.
