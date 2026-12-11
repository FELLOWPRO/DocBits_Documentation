# Rozwiązywanie problemów

Większość problemów rozwiązuje **Rebuild Document** (ponowne przetworzenie dokumentu) lub bardziej precyzyjne pytanie. Tabele zawierają tylko przypadki, które zaobserwowaliśmy w naszych testach. Jak dotrzeć do poszczególnych funkcji, opisano w [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md).

## Dokumenty i przetwarzanie

| Objaw | Przyczyna (krótko) | Działanie |
| --- | --- | --- |
| Dokument pokazuje **May be stuck**; oś czasu podaje „No progress for N minutes” | Przetwarzanie od dłuższego czasu nic nie zgłasza. | Otwórz dokument, otwórz jego potok przetwarzania, wybierz **Stop parsing**, a następnie **Rebuild Document**. Jeśli nic nie zrobisz, system po pewnym czasie sam ustawi dokument jako Failed. |
| Dokument pokazuje **Failed** z komunikatem „task stuck in processing…” | Zatrzymanie zostało zakończone automatycznie. | **Rebuild Document**. Jeśli nic się nie zmienia, zgłoś nazwę dokumentu do wsparcia. |
| Zeskanowany PDF po przetworzeniu nie ma tekstu albo pokazuje Failed, a komunikat wspomina o rozpoznawaniu tekstu | Nie udało się połączyć z rozpoznawaniem tekstu albo obraz obejmuje tylko część strony i strona jest traktowana jako strona tekstowa. | Wykonaj **Rebuild Document** nieco później. Skany twórz, jeśli to możliwe, na całą stronę. Jeśli problem się utrzymuje, skontaktuj się z administratorem. |
| Uszkodzony plik pokazuje **Failed** | Plik nie może zostać odczytany. W przypadku uszkodzonych plików Word może minąć około 3 minut, zanim pojawi się Failed. | Otwórz plik w jego oryginalnym programie, zapisz go ponownie i prześlij jeszcze raz. |
| Przesłanie jest odrzucane | Pliki e-mail (.eml), pliki XML, puste pliki oraz plik, który już jest w bazie wiedzy, nie są akceptowane. Import z adresu internetowego jest wyłączony. | Przekonwertuj plik do obsługiwanego formatu, na przykład PDF. W przypadku duplikatu istniejący dokument pozostaje bez zmian. |
| Przesyłanie zatrzymuje się z komunikatem **Storage quota exceeded** | Osiągnięto limit miejsca na dane Twojej organizacji. | Usuń dokumenty, których już nie potrzebujesz; miejsce zostanie zwolnione. Aby uzyskać więcej miejsca, skontaktuj się z administratorem. Dokument napisany w **Online Edit** może też później zakończyć jako Failed, gdy limit zostanie osiągnięty. |
| Nie można przesłać zdjęcia, **Upload and parse** jest szary | We wcześniejszych wersjach testowych przetwarzanie obrazów („Multimodal”) musiało być włączone i wybrany model, zanim na ekranie można było przesłać zdjęcia. Nie sprawdzaliśmy tego ponownie w bieżącej wersji. | Włącz przetwarzanie obrazów i wybierz model (administrator). Jeśli przycisk pozostaje szary, skontaktuj się ze wsparciem. |
| Po **Save and Close** w ustawieniach bazy wiedzy wartości są nieprawidłowe | W naszych testach zapisywanie rozmiaru sekcji nie działało niezawodnie; istniejące ustawienia mogły zostać zresetowane. Nie sprawdzaliśmy tego ponownie w bieżącej wersji. | Sprawdź wartości po zapisaniu i nie zmieniaj ich bez potrzeby. Przeglądanie i zamknięcie bez zapisywania jest nieszkodliwe. |
| Dokument Excel jest przeszukiwalny, ale nie ma krótkiego opisu | Automatyczny opis dokumentów tabelarycznych czasami się nie udaje. Treść jest mimo to odczytana. | Nie trzeba nic robić, pytania działają. Wpisz opis ręcznie, jeśli go potrzebujesz. |

## Pytania i odpowiedzi

| Objaw | Przyczyna (krótko) | Działanie |
| --- | --- | --- |
| Odpowiedź brzmi „nie ma w dokumentach”, choć znasz dokument | Dokument nie ma jeszcze statusu Completed, został usunięty albo numer w pytaniu jest inny. Asystent nie myli podobnych numerów. | Sprawdź status, skopiuj numer dokładnie z dokumentu i zapytaj ponownie. |
| Pytanie o ważność („Czy … jest jeszcze ważne?”) kończy się „To be clarified” lub „Not unambiguous” zamiast Tak lub Nie | Dokument podaje przeterminowaną datę ważności, ale sam zawiera adnotację „valid”. Odpowiedź jest wtedy asekuracyjna. | Dodaj: **„Odpowiedz tak lub nie i podaj datę ważności.”** Przy takim sformułowaniu asystent w sprawdzonych przypadkach dawał jednoznaczne Nie wraz z datą. |
| Odpowiedź mówi, że **nie może zweryfikować** numeru lub nazwy, które są wydrukowane w dokumencie | Dokument został zaindeksowany niekompletnie albo pytanie przeszukiwało wszystkie bazy wiedzy zamiast tej, która zawiera dokument. | Wybierz bazę wiedzy przyciskiem **@**, następnie użyj **Rebuild Document** i zapytaj ponownie. Zobacz [Bazy wiedzy: co jest odczytywane i jak pytać](knowledge-bases-and-search.md). |
| Odpowiedź nie ma klikalnego odwołania do źródła | W rzadkich pojedynczych przypadkach wartość była poprawna, ale brakowało odwołania. | Zapytaj ponownie lub dodaj „Podaj źródło.” Zawsze sprawdzaj wartość w dokumencie. |
| Numer strony w długim dokumencie jest przesunięty o jeden | W jednym przebiegu testowym odpowiedź podała stronę 8; fragment był na stronie 7. | Zawsze otwieraj podgląd i potwierdzaj stronę tam. |
| Pytanie o zdjęcie pozostaje bez odpowiedzi albo galeria jest pusta („No caption”) | Zdjęcia przesłane osobno są odczytywane przez rozpoznawanie tekstu: pytaj o **tekst** na zdjęciu, a nie o to, co przedstawia obraz. Galeria pokazuje tylko obrazy osadzone w dokumentach, a opisy są obecnie puste. | Pytaj o wartości zapisane na zdjęciu, na przykład numery, klasy lub ilości. Aby galeria działała, przetwarzanie obrazów bazy wiedzy musi być włączone. |
| Excel jako źródło się otwiera, ale wiersz nie jest podświetlony | Podgląd nie potrafi przejść do wiersza w tabelach. | Plik się otwiera; wyszukaj tam podaną wartość. |
| Odpowiedź trwa dłużej | W naszych testach odpowiedzi trwały średnio 6 do 9 sekund, pojedyncze do 25 sekund; najdłużej trwały pytania o sprzeczności. | Poczekaj, nie wysyłaj pytania ponownie. |

## Szablon branżowy i uprawnienia

| Objaw | Przyczyna (krótko) | Działanie |
| --- | --- | --- |
| Brakuje karty **Organisation** z sekcją **Szablony branżowe** w Ustawieniach | Nie jesteś administratorem. Kartę widzą tylko administratorzy. | Poproś administratora o włączenie szablonu. |
| Szablon jest włączony, ale asystentów brakuje w Chat | Jesteś zalogowany do innej organizacji albo szablon został wyłączony przyciskiem **Switch off**. Szablony obowiązują dla organizacji; po wyłączeniu asystenci znikają, dokumenty zostają. | Sprawdź organizację w prawym górnym rogu i upewnij się, że karta w sekcji **Szablony branżowe** pokazuje „On”. |
| Przesyłanie, edycja, usuwanie i pobieranie nie są oferowane | Twoja rola to Viewer. | Poproś administratora o zmianę roli na Contributor. |

## Obsługa

| Objaw | Przyczyna (krótko) | Działanie |
| --- | --- | --- |
| Nie można przenieść folderu; komunikat pojawia się po chińsku | Folder docelowy leży wewnątrz przenoszonego folderu. Komunikat nie jest jeszcze przetłumaczony. | Wybierz folder docelowy poza przenoszonym folderem. Inne komunikaty, na przykład przy anulowaniu przetwarzania, również częściowo nie są jeszcze przetłumaczone. |
| Przy zapisie metadanych pojawia się błąd | Możliwych jest najwyżej 20 pól na dokument. | Usuń pola, których nie potrzebujesz. |
| Przy edycji sekcji pojawia się „Chunk was modified by another user” | Druga osoba zmieniła tę samą sekcję. | Załaduj stronę ponownie i wprowadź zmianę jeszcze raz. |
| Diagram Mermaid w dokumencie Markdown pojawia się jako jedna linia tekstu | Diagramy w Markdown nie są rysowane. | Zapisz informację także jako tekst lub tabelę. |
| Kopii bazy wiedzy nie da się odróżnić od oryginału | Kopia ma taką samą nazwę. | Zmień nazwę kopii. |

## Uwagi zapobiegawcze

Te przypadki nie wystąpiły w naszych testach:

* **Dokument długo pozostaje w stanie „In queue”.** Przy dużych importach dokumenty czekają w kolejce. Poczekaj kilka minut; jeśli pojawi się **May be stuck**, postępuj jak powyżej.
* **Liczby z tabel PDF wyglądają nieprawidłowo.** Sprawdź wartość w podglądzie (zobacz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md#tabele-w-pdf)).
* **Odpowiedź jest w złym języku.** We wszystkich testach odpowiedź zgadzała się z językiem pytania, nawet dla dokumentów w innym języku. Nie jest to gwarantowane. W razie potrzeby podaj w pytaniu, w jakim języku chcesz otrzymać odpowiedź.
* **Brakuje pozycji menu Company Brain.** Moduł musi być włączony dla Twojej organizacji. Skontaktuj się z administratorem.
