# Appearance

**Appearance** pozwala administratorowi nadać kopii DocBits w organizacji własny wygląd: główny kolor aplikacji, motyw kolorystyczny dla trybu jasnego i ciemnego, promień narożników, gęstość, cienie i czcionkę. Wszyscy w organizacji widzą wynik po następnym załadowaniu strony. Ustawienie nigdy nie zmienia układu ani działania funkcji, tylko sposób ich wyświetlania.

> **Dostęp:** Appearance to strona tylko dla administratorów. Otwórz **Settings → Organization & Access → Appearance**.

## Kto może to zmieniać

Tylko administratorzy organizacji mogą otworzyć stronę oraz zapisać lub zresetować motyw. Wszyscy pozostali w organizacji widzą wyłącznie wynik.

## Układ strony

Pasek nagłówka w prawym górnym rogu zawiera cztery przyciski, które dotyczą całej strony:

| Przycisk | Co robi |
|---|---|
| **Import JSON** | Wczytuje plik motywu (`.json`) do edytora. Nic nie jest zapisywane, dopóki nie klikniesz **Save**. |
| **Export** | Pobiera motyw aktualnie wyświetlany w edytorze jako plik `.json`. Jest nieaktywny, gdy motyw zawiera błąd (na przykład nieprawidłową linię nadpisania). |
| **Reset theme** | Po potwierdzeniu usuwa zapisany motyw organizacji. Jest nieaktywny, dopóki dla organizacji nie zapisano żadnego motywu. |
| **Save** | Zapisuje stronę: App-Color i motyw w jednym kroku. Jest nieaktywny, dopóki coś się nie zmieni. |

Pod nagłówkiem strona pokazuje poniższe karty, od góry do dołu. Na szerokich ekranach (1280 px i więcej) znajdują się w kolumnie po lewej, a **Preview** pozostaje widoczny po prawej; na węższych ekranach podgląd przesuwa się pod karty.

| Karta | Co zawiera |
|---|---|
| **Templates** | Trzy gotowe motywy startowe (DocBits Default, Christmas, Purple Glossy). **Apply** wczytuje wybrany do edytora (jeszcze nie zapisany); **Download** zapisuje jego plik `.json`. |
| **App-Color** | Główny kolor interfejsu, używany na przykład do odróżniania środowisk testowego, sandbox i produkcyjnego. Zobacz [Defining the App-Color](global-settings/company-information/defining-app-color-in-company-settings.md). |
| **General** | Nazwa motywu (do 64 znaków), **Font**, **Corner radius**, **Density** i **Shadow**. |
| **Colours** | Zakładki **Light** i **Dark** z jednym polem koloru na każdy kolor, pogrupowane w Surfaces, Brand, Neutrals, Status, Charts oraz, jeśli występują, Other. Zwinięta lista **Derived colours** tylko do odczytu pokazuje kolory, które DocBits wylicza z powyższych (stany hover, pierścienie fokusu i podobne). |
| **Advanced overrides** | Jedna linia `--token: value` na wpis, na rzadki przypadek, gdy powyższe kontrolki nie wystarczają. |

Jeden przycisk **Save** obejmuje wszystkie karty. Nie ma osobnego zapisu dla App-Color.

<figure><img src="../../.gitbook/assets/appearance-page-20261207-pl.png" alt="Strona Wygląd z paskiem nagłówka oraz kartami Szablony, Kolor aplikacji, Ogólny i Zabarwienie oraz panelem Podgląd"><figcaption><p>Strona Wygląd: pasek nagłówka z przyciskami Importuj JSON, Eksport, Zresetuj motyw i Zapisz, karty po lewej oraz panel Podgląd po prawej.</p></figcaption></figure>

{% hint style="warning" %}
**Motywy organizacji nie są dostępne dla tej organizacji.** Jeśli strona pokazuje tę informację, usługa motywów nie odpowiada dla Twojej organizacji, co się zdarza, gdy organizacja nie korzysta z kanału wydań Nova ([release channel](global-settings/company-information/README.md#release-channel)). Stosowanie szablonów, zapisywanie i resetowanie motywu są wtedy nieaktywne, a aktywny pozostaje domyślny motyw DocBits. Karta App-Color nadal działa i można ją zapisać.
{% endhint %}

### Zmiana kolorów

Każdy kolor ma próbkę (kliknij ją, aby otworzyć próbnik kolorów przeglądarki) i pole szesnastkowe obok, w którym możesz wpisywać lub wklejać wartość. Pozostaw kolor pusty, aby zachować domyślną wartość DocBits: pole pokazuje wartość domyślną jako tekst zastępczy, a próbka ma przerywaną ramkę, dopóki jest pusta. Przycisk czyszczenia obok pola ponownie je opróżnia. Przełącz zakładkę **Light** / **Dark**, aby ustawić drugi tryb; kolor, którego nie ustawisz w trybie ciemnym, zachowuje własną domyślną wartość DocBits dla trybu ciemnego i nie kopiuje wartości jasnej.

<figure><img src="../../.gitbook/assets/appearance-colours-dark-20261207-pl.png" alt="Karta Zabarwienie na zakładce Ciemny obok panelu Podgląd"><figcaption><p>Karta Zabarwienie na zakładce Ciemny. Podgląd pokazuje wynik w trybie ciemnym.</p></figcaption></figure>

{% hint style="info" %}
Kolory wprowadza się w zapisie szesnastkowym: `#rrggbb` lub `#rrggbbaa` (z kanałem alfa). Nazwy kolorów i wartości `rgb()` nie są akceptowane, mimo że komunikat błędu pola wspomina `rgb()`.
{% endhint %}

### Promień narożników, gęstość, cień i czcionka

* **Corner radius**: `None`, `Small`, `Medium` (domyślnie), `Large` lub `Extra large`. Określa zaokrąglenie kart, przycisków, pól wejściowych i okien dialogowych w całej aplikacji.
* **Density**: `Compact`, `Comfortable` (domyślnie) lub `Spacious`. Określa wysokość przycisków, pól wejściowych i wierszy tabel oraz podstawowy rozmiar tekstu.
* **Shadow**: `None`, `Subtle`, `Default` lub `Strong`. Określa, jak wyraźne są cienie wyniesionych elementów.
* **Font**: krótka lista dołączonych czcionek (Geist jest domyślną czcionką DocBits; do wyboru także Inter, Roboto, IBM Plex Sans, Source Sans 3, Nunito Sans, Manrope, Kanit lub **System**, czyli własna czcionka systemowa odwiedzającego). Wszystkie czcionki są już dołączone, więc nie trzeba niczego przesyłać.

### Advanced overrides

Dla tokenu designu, którego powyższe kontrolki nie udostępniają bezpośrednio (na przykład konkretnej wysokości wiersza tabeli), dodaj linię w **Advanced overrides**:

```
--table-row-h: 30px
```

Jedno nadpisanie na linię, `--token: value`, maksymalnie 100 linii, każda wartość do 64 znaków. Nieprawidłowa linia (błędna składnia, zduplikowany token, nieznany token, token, którego nie można dostosować, niedozwolona lub zbyt długa wartość albo wartość niepasująca do oczekiwań tokenu) jest wyświetlana jako błąd pod polem. **Dopóki jakakolwiek linia jest nieprawidłowa, motywu nie można zapisać ani wyeksportować**: najpierw popraw lub usuń linię. Zmieniony App-Color można w tym czasie nadal zapisać.

<figure><img src="../../.gitbook/assets/appearance-overrides-error-20261207-pl.png" alt="Pole Zaawansowane nadpisania z nieprawidłową linią, komunikatem o błędzie i nieaktywnym przyciskiem Zapisz"><figcaption><p>Nieprawidłowa linia nadpisania wyświetla błąd i pozostawia przycisk Zapisz nieaktywny.</p></figcaption></figure>

## Podgląd

Zmiany motywu natychmiast aktualizują panel **Preview**, nie wpływając na to, co widzą inni. Podgląd ma własne zakładki (Overview, Buttons, Forms, Surfaces, Indicators), aby sprawdzić kontrast i czytelność w częściach interfejsu najbardziej wrażliwych na kolor. Jeśli zmiana sprawi, że motyw będzie nieprawidłowy, podgląd nadal pokazuje ostatnią prawidłową wersję.

Jedynym wyjątkiem jest **App-Color**: podczas wpisywania lub wybierania koloru DocBits stosuje go na żywo do rzeczywistej aplikacji w Twojej sesji przeglądarki (nagłówek, przyciski, zakładki), a nie tylko do podglądu. Inni użytkownicy nie widzą niczego, dopóki nie klikniesz **Save**. Jeśli opuścisz stronę bez zapisania, poprzedni kolor zostanie przywrócony.

## Zapisywanie i resetowanie

* **Save** zapisuje App-Color i motyw dla całej organizacji. Jest nieaktywny, dopóki coś się nie zmieni. Część dotycząca motywu jest zapisywana tylko wtedy, gdy jest prawidłowa i motywy organizacji są dostępne. Po udanym zapisie wszyscy widzą zmianę po następnym załadowaniu strony.
* **Reset theme** prosi o potwierdzenie („Remove the organisation theme and return to the default look?”), a następnie usuwa zapisany motyw organizacji i przywraca wszystkim domyślny motyw DocBits. **Nie** zmienia App-Color; użyj do tego przycisku **Reset** na karcie App-Color. Resetu nie można cofnąć ze strony: kolory trzeba wprowadzić ponownie lub zaimportować ponownie.
* Nieudany zapis lub reset wyświetla problem nad edytorem i pozostawia stronę bez zmian.

<figure><img src="../../.gitbook/assets/appearance-reset-dialog-20261207-pl.png" alt="Okno potwierdzenia usunięcia motywu organizacji"><figcaption><p>Okno potwierdzenia Zresetuj motyw. Anulować pozostawia zapisany motyw bez zmian.</p></figcaption></figure>

Przed zapisaniem nie ma sprawdzania kontrastu; patrz [Wskazówki](#wskazówki).

## Eksport i import

* **Export** pobiera motyw aktualnie wyświetlany w edytorze (zapisany lub nie) jako plik `.json`, nazwany od motywu. Plik zawiera tylko ustawione przez Ciebie kolory oraz promień, gęstość, czcionkę i, jeśli zmieniono, cień i nadpisania. To **nie** jest pełna paleta. Aby uzyskać plik lub stan edytora z kompletną paletą, najpierw zastosuj szablon **DocBits Default**.
* **Import JSON** odczytuje plik motywu `.json` i wczytuje go do edytora. Nadal trzeba go przejrzeć i zapisać, aby zadziałał. Nieprawidłowy plik lub plik większy niż 32 KB jest odrzucany z błędem i nic się nie zmienia. App-Color nie jest częścią pliku motywu.

Eksport to wygodny sposób wykonania kopii motywu przed eksperymentami lub skopiowania wyglądu jednej organizacji do innej.

## Co widzą użytkownicy

Po zapisaniu motyw obowiązuje w całej aplikacji, na każdej stronie, w trybie jasnym i ciemnym, dla każdego członka organizacji po jego następnym załadowaniu strony (nie od razu w już otwartych sesjach). Podorganizacje i konta dostawców dziedziczą motyw organizacji nadrzędnej. Reset przywraca wszystkim domyślny wygląd DocBits przy następnym załadowaniu strony, dokładnie tak, jakby motyw organizacji nigdy nie został ustawiony.

## Wskazówki

* **Sprawdź kontrast w obu trybach.** Edytor nie ostrzega o kombinacjach o niskim kontraście (na przykład jasny kolor marki z jasnym tekstem). Użyj zakładek Light i Dark w podglądzie, aby przed zapisaniem sprawdzić, czy tekst pozostaje czytelny.
* **Nie zmieniaj kolorów statusu, jeśli nie masz ku temu powodu.** Kolory błędu, sukcesu, ostrzeżenia i informacji zachowują swoje znaczenie w całej aplikacji; ich zmiana może sprawić, że błąd na pierwszy rzut oka wygląda jak sukces.
* **Zacznij od pełnej palety.** Zastosuj szablon **DocBits Default**, aby mieć wartość każdego koloru bazowego do edycji, zamiast zgadywać, które kolory istnieją.
* **Zmiana motywu dotyczy każdego użytkownika w organizacji przy następnym załadowaniu strony.** Nie ma podglądu tylko dla części użytkowników; sam sprawdź wynik w trybie jasnym i ciemnym, zanim powiesz zespołowi, że jest gotowy.
