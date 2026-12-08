# Definiowanie koloru aplikacji (App-Color)

## Przegląd

Ustawienie **App-Color** pozwala administratorowi zdefiniować kolor podstawowy interfejsu DocBits dla organizacji. Służy głównie do rozróżniania środowisk, na przykład testowego, sandbox i produkcyjnego: gdy każde z nich wygląda inaczej, użytkownicy od razu zauważają, w którym środowisku pracują, i rzadziej wykonują krytyczne działanie w niewłaściwym.

App-Color to jedna z kart strony **Wygląd**. Wygląd steruje także pełnym motywem kolorystycznym, promieniem zaokrągleń, gęstością, cieniem i czcionką; zobacz [Wygląd](../../appearance.md). Ta strona opisuje wyłącznie kartę App-Color. Nie jest ona już częścią strony Informacje o firmie.

## Gdzie to znaleźć

Otwórz **Ustawienia → Organizacja i dostęp → Wygląd** (tylko dla administratorów organizacji) i znajdź kartę **App-Color** (*Dostosuj kolory i branding aplikacji dla różnych środowisk*). Karta znajduje się pod **Szablonami** i nad sekcją **Ogólne**.

## Ustawianie App-Color

1. Kliknij ikonę pipety po prawej stronie pola **Kolor**. Otworzy się próbnik kolorów. Możesz też wpisać w polu wartość szesnastkową: trzy lub sześć cyfr, z początkowym `#` lub bez (na przykład `#2388AE` lub `2388ae`); wielkość liter nie ma znaczenia.
2. Wybierz kolor. Pole **Kolor** pokazuje wartość szesnastkową wybranego koloru. Podczas wpisywania lub wybierania DocBits stosuje kolor na żywo w aplikacji w Twojej własnej sesji przeglądarki, więc możesz go od razu ocenić. Inni użytkownicy jeszcze niczego nie widzą. Jeśli opuścisz stronę bez zapisania, poprzedni kolor zostanie przywrócony.
3. Kliknij przycisk **Zapisz** na pasku nagłówka strony Wygląd. Dla App-Color nie ma osobnego zapisu: ten sam przycisk zapisuje także wszelkie zmiany motywu. Po zapisaniu interfejs używa nowego koloru.

Aby wrócić do koloru domyślnego **#2388AE**, kliknij **Nastawić** na karcie App-Color. Przycisk ten tylko wstawia wartość domyślną do pola (jest nieaktywny, gdy ustawiony jest już kolor domyślny); zmiana zaczyna obowiązywać po kliknięciu **Zapisz**. Przycisk **Resetuj motyw** w nagłówku strony nie wpływa na App-Color; zobacz [Wygląd](../../appearance.md).

<figure><img src="../../../../.gitbook/assets/appearance-app-color-20261207-pl.png" alt="Karta Kolor aplikacji na stronie Wygląd z otwartym próbnikiem kolorów"><figcaption><p>Karta Kolor aplikacji z próbnikiem kolorów otwieranym ikoną pipety.</p></figcaption></figure>

Jeśli na stronie Wygląd wyświetlany jest komunikat „Organisation themes are not available for this organisation”, zablokowana jest tylko część dotycząca motywu. App-Color nadal można zmieniać i zapisywać.

## Wybieraj kolory, które pozwalają odróżnić środowiska

* Nadaj każdemu środowisku wyraźnie inny kolor, na przykład ciepły kolor, taki jak żółty lub pomarańczowy, dla środowiska testowego, niebieski dla sandbox i kolor domyślny dla produkcji.
* Wybieraj kolory o wystarczającym kontraście względem białego tekstu i białego tła. Bardzo jasny kolor (biały lub jasnoszary) może utrudniać czytanie przycisków i tekstu.
* Uzgodnij schemat kolorów z zespołem i zapisz go, aby każde nowe środowisko go stosowało.

## Powiązane strony

* [Wygląd](../../appearance.md)
* [Informacje o firmie](README.md)
