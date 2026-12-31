# Konfigurowanie nowej wersji formularza

Jeśli w formularzu przetwarzanym już przez DocBits zmienią się pola lub ich położenie, na przykład na początku nowego roku, można nadal obsługiwać obie wersje. Skopiuj dotychczasowy podtyp i skonfiguruj kopię jako nowy podtyp tego samego typu dokumentu. Zachowaj poprzedni podtyp, dopóki wpływają stare formularze. Konfigurację wykonuje się w każdej organizacji osobno, bez pisania kodu.

## Procedura

Kroki od 2 do 9 wykonaj w **organizacji testowej**. Zmiany w **organizacji produkcyjnej** wprowadź dopiero w kroku 10 po pomyślnym zakończeniu testów.

1. **Porównaj obie wersje formularza.** Sprawdź pola, ich położenie i liczbę stron. Zapisz każdą różnicę, którą trzeba uwzględnić w konfiguracji. Zachowaj po jednym przykładzie każdej wersji do testów w kroku 9.
2. **Skopiuj poprzedni podtyp.** Na liście podtypów dokumentów otwórz menu **Akcje** przy poprzednim podtypie i wybierz **Kopiuj**. W nazwie uwzględnij rok nowej wersji. Nazwy nie można później zmienić. Następnie wybierz **Edytuj** i ustaw tytuł. Zobacz [Korzystanie z akcji](using-actions.md).
3. **Sprawdź pola i układ.** Kopia obejmuje układy oraz pola z grup należących do samego podtypu. Ponownie dodaj pola, które umieszczono w grupie nadrzędnego typu dokumentu. Niektóre ustawienia, takie jak lista wartości czy etykieta pola, również mogą się nie skopiować. Porównaj każde pole z odpowiednikiem w poprzednim podtypie. Oprócz listy ustawień sprawdź też przetworzony dokument testowy nowego podtypu. Dodaj, usuń lub przenieś pola zgodnie z nowym formularzem. Na potrzeby kroku 8 zapisz, które pola dodano lub usunięto i którym zmieniono nazwę. Zobacz [Konfigurowanie podtypów](configure-subtypes.md).
4. **Ponownie przypisz skrypty.** Skrypty ograniczone do poprzedniego podtypu nie są kopiowane. W sekcji [Skrypty](configure-subtypes.md#skrypty) przypisz skrypty potrzebne w nowej wersji i aktywuj je.
5. **Określ sposób przypisywania nowego podtypu.** Kopiowanie nie zmienia istniejących reguł. Reguły wskazujące poprzedni podtyp nadal przypisują go również nowym formularzom.
   * Sprawdź wszystkie [reguły klasyfikacji](../../document-processing/classification-and-extraction/README.md#classification-rules), w których wybrano poprzedni podtyp dokumentu. Utwórz dla nowego podtypu regułę ze wzorcem pasującym wyłącznie do nowej wersji, na przykład jej kodem kreskowym. W oknie konfiguracji nie można użyć wzorca zajętego przez inną regułę. Jeśli zmienisz dotychczasową regułę, pasujące stare formularze także otrzymają nowy podtyp.
   * Jeśli organizacja korzysta z [modeli AI](../../document-processing/classification-and-extraction/README.md#ai-models), sprawdź podtyp dokumentu przypisany do etykiet. Okno edycji etykiety nie umożliwia wyboru podtypu. Poproś konsultanta DocBits o zmianę przypisania.
6. **Sprawdź pozostałe odwołania do poprzedniego podtypu.** Te ustawienia nie obejmują automatycznie kopii. Dodaj nowy podtyp tam, gdzie dokumenty mają być obsługiwane tak samo. Zachowaj stary podtyp, dopóki wpływają stare formularze.
   * Sprawdź [warunki](rule-conditions-applies-when.md) dotyczące podtypu dokumentu w regułach walidacji, transformacji i wyboru układu.
   * Przejrzyj [reguły wyboru układu](layout-manager/layout-selection-rules.md) wskazujące układ poprzedniego podtypu. Kopia ma własne układy.
   * Sprawdź [przepływy pracy](../../../workflow/README.md) z warunkiem dotyczącym podtypu.
   * Przejrzyj skrypty całego typu dokumentu, które sprawdzają podtyp w kodzie.
7. **Zaimportuj przykłady i wytrenuj model.** [Zaimportuj przykładowe pliki PDF](model-training/import-data-model-training.md) nowej wersji i rozpocznij trenowanie. Obejmuje ono całą organizację i dotyczy tylko nowych dokumentów. [Przetestuj klasyfikację](model-training/testing-the-model.md) przed wykorzystaniem wyniku. Podczas trenowania zapisywany jest typ dokumentu i źródło przykładu, ale nie jego podtyp. Dlatego krok 5 jest nadal konieczny.
8. **Zaktualizuj eksport.** DocBits wybiera konfigurację eksportu według typu dokumentu, więc obie wersje korzystają z tej samej konfiguracji.
   * Do pliku mapowania lub pliku eksportu, na przykład wynikowego pliku XML, dodaj wszystkie pola z kroku 3 potrzebne w systemie docelowym. Sprawdź wpisy dla pól usuniętych i tych, których nazwy zmieniono. Zachowaj wpisy nadal potrzebne w poprzedniej wersji. Zobacz [Eksport](../../document-processing/export/README.md).
   * Ustawienie eksportu niedopasowanych pozycji zamówienia zakupu jest zapisywane osobno dla każdego podtypu i nie jest kopiowane. Na stronie ustawień zamówień nie można wybrać podtypu. Jeżeli poprzedni podtyp ma własną wartość, poproś konsultanta DocBits o ustawienie jej dla nowego podtypu.
9. **Przetestuj rzeczywiste dokumenty.** W organizacji testowej przetwórz kilka nowych formularzy i co najmniej jeden stary. Sprawdź podtyp, wartości pól, układ, przepływ pracy i wynik eksportu. Jeśli podtyp jest błędny, wróć do kroku 5.
10. **Powtórz konfigurację w organizacji produkcyjnej.** Wykonaj kroki od 2 do 8 i sprawdź pierwsze przetworzone dokumenty. Klucz wewnętrzny podtypu zawiera identyfikator organizacji. W regułach ponownie wybierz lub wpisz podtyp bez kopiowania wartości z organizacji testowej. Usuń poprzedni podtyp dopiero wtedy, gdy stare formularze przestaną wpływać i nie pozostaną żadne dokumenty tej wersji.

Wdrożenie oprogramowania jest potrzebne tylko wtedy, gdy skrypt, eksport lub integracja wymaga nowego kodu.

## Odpowiedzialność i potwierdzenie wykonania

| Krok | Warunek wstępny | Osoba odpowiedzialna | Potwierdzenie |
| --- | --- | --- | --- |
| 1. Porównanie formularzy | Nowy formularz i poprzedni podtyp | Konsultant | Notatki i przykładowe pliki |
| 2. Skopiowanie podtypu | Krok 1 | Administrator | Nowy podtyp na liście z nazwą i tytułem |
| 3. Sprawdzenie pól i układu | Kroki 1 i 2 | Administrator | Porównanie ustawień pól, podgląd układu i lista zmian |
| 4. Przypisanie skryptów | Kroki 2 i 3 | Administrator | Lista aktywnych skryptów |
| 5. Ustawienie przypisania | Krok 2 | Administrator | Reguła klasyfikacji z nowym podtypem |
| 6. Sprawdzenie odwołań | Kroki 2 i 3 | Administrator | Lista sprawdzonych reguł i przepływów pracy |
| 7. Import i trenowanie | Krok 1 i przykłady | Administrator | Lista treningowa i wynik testu klasyfikacji |
| 8. Aktualizacja eksportu | Lista pól z kroku 3 | Osoba odpowiedzialna za ERP | Plik mapowania z nowymi polami |
| 9. Testy dokumentów | Kroki od 3 do 8 | Konsultant | Przetworzone dokumenty testowe obu wersji |
| 10. Konfiguracja produkcyjna | Pomyślny test w kroku 9 | Administrator | Podtyp w organizacji produkcyjnej i pierwsze przetworzone dokumenty |

## Powiązane strony

* [Podtypy Dokumentów](document-sub-types.md)
* [Konfiguruj podtypy](configure-subtypes.md)
* [Korzystanie z akcji](using-actions.md)
* [Trenowanie modelu](model-training/README.md)
* [Classification And Extraction](../../document-processing/classification-and-extraction/README.md)
* [Warunki reguł (Dotyczy, gdy)](rule-conditions-applies-when.md)
* [Eksport](../../document-processing/export/README.md)
