# Co potrafi, a czego nie

Company Brain to **narzędzie badawcze ze źródłami**. Znajduje to, co jest w Twoich dokumentach, i pokazuje, gdzie. Nie zastępuje sprawdzenia w źródle ani decyzji specjalisty, prawnika czy działu zapewnienia jakości. Zwłaszcza w chemii, naukach przyrodniczych i przy towarach niebezpiecznych: **przed każdą decyzją otwórz źródło i samodzielnie przeczytaj fragment.**

W naszych testach użyliśmy wymyślonych, krótkich i czytelnych dokumentów demonstracyjnych (30 na branżę w ośmiu branżach; dziesięć umów testowych dla szablonu Legal and contracts). Większość z nich uruchomiono na osobnej instalacji testowej w listopadzie 2026 r. W bieżącym środowisku deweloperskim dodatkowo sprawdziliśmy ekrany, jedno przykładowe pytanie z podglądem źródła, szablony branżowe i listę dokumentów. Usuwania dokumentów, ról, rozdzielenia organizacji i przetwarzania przesłanych plików tam nie testowaliśmy ponownie. To, jak asystent radzi sobie z Twoimi dokumentami, pokaże dopiero pilotaż z własnymi dokumentami.

Użyte poniżej oznaczenia:

* **Proven in test (potwierdzone w teście):** zaobserwowano tak w naszych testach (listopad 2026 r.).
* **Known limitation (znane ograniczenie):** obowiązuje dziś; podajemy je jawnie.

## Odpowiedzi

| Stwierdzenie | Oznaczenie |
| --- | --- |
| Odpowiedzi pochodzą z przesłanych dokumentów i wskazują dokument. Kliknięcie otwiera miejsce, w którym znaleziono odpowiedź. W testach asystent wskazywał źródło dla pytań, na które dało się odpowiedzieć, z dwoma pojedynczymi wyjątkami, które się nie powtórzyły. | Proven in test |
| Na około 650 pytań testowych 654 z 656 odpowiedzi było poprawnych przez interfejs programistyczny, a 143 ze 144 w przeglądarce. Błędy to numer strony przesunięty o jeden, odpowiedź bez odwołania do źródła i słabe pytanie o różnicę. To wynik dla krótkich dokumentów demonstracyjnych, a nie obietnica dla Twoich dokumentów. | Proven in test |
| Model językowy może się mylić. W przypadku liczb dotyczących pieniędzy, bezpieczeństwa lub terminów otwórz źródło. | Known limitation |
| Jeśli brakuje szczegółu, asystent mówi „nie ma w dokumentach” (88 z 88 takich pytań testowych bez zmyślonej wartości). Oznacza to: nie ma w przesłanych dokumentach, a nie: nie istnieje. W takim przypadku mogą pojawić się odwołania do źródeł; są to sprawdzone dokumenty, a nie dowód. | Proven in test |
| W przypadku sprzeczności między dwiema wersjami asystent wskazuje nowszą i odsyła do starszej; dla dwóch różnych wartości podaje obie wraz ze źródłami. | Proven in test |
| Pytania o ważność: jeśli przeterminowany dokument sam zawiera adnotację „valid”, odpowiedź bywa asekuracyjna. Po dodaniu „Odpowiedz tak lub nie i podaj datę ważności.” była jednoznaczna w sprawdzonych przypadkach. | Proven in test |
| Pytania obliczeniowe obejmujące kilka dokumentów (różnica dwóch wartości) zostały w teście rozwiązane poprawnie. Pytanie o różnicę dotyczące numeru sekcji, który nie jest ilością, nie. | Proven in test |
| Sumy, listy i filtry obejmujące wiele dokumentów („wszystkie otwarte faktury powyżej 10 000 EUR”) pochodzą z pulpitu DocBits i wyodrębnionych pól, a nie z Company Brain. | Known limitation |
| Company Brain nie podejmuje decyzji i nie udziela porad prawnych. Zatwierdzanie, płacenie i ocena pozostają po stronie Twoich specjalistów. To nie jest archiwum; oryginały pozostają w Twoim archiwum lub systemie zarządzania dokumentami. | Known limitation |
| Company Brain nie jest systemem zwalidowanym. W zastosowaniach GxP, na przykład w naukach przyrodniczych, używaj go wyłącznie jako pomocy w wyszukiwaniu, a nie jako zwalidowanej podstawy decyzji. | Known limitation |

## Dokumenty i formaty

| Stwierdzenie | Oznaczenie |
| --- | --- |
| PDF, zeskanowany PDF, Word, Excel, Markdown, tekst i zdjęcia (jako tekst) zostały odczytane i otrzymały odpowiedź ze źródłem. Podgląd źródła działa dla tych formatów; w Excelu wiersz nie jest podświetlony, a w obrazach tekst nie jest potwierdzony. | Proven in test |
| Pliki e-mail (.eml) i pliki XML są odrzucane przy przesyłaniu. Import z adresu internetowego jest wyłączony. | Known limitation |
| Czas przetwarzania wynosił od 8 do 23 sekund na dokument dla małych plików (od 2 do 137 KB). Nie mierzyliśmy czasów dla dużych plików. | Proven in test |
| Ekran podaje maksymalny rozmiar 50 MB na plik. Nie testowaliśmy plików o takim rozmiarze ani wielu dużych plików jednocześnie. | Known limitation |
| Wolumen: testowaliśmy na 30 dokumentach na zestaw baz wiedzy. Nie testowaliśmy baz wiedzy z setkami lub tysiącami dokumentów. | Known limitation |
| Długie umowy pełne klauzul, korespondencja, pismo odręczne, pieczątki i kopie słabej jakości nie były testowane; tutaj sprawdzaj ze źródłem. | Known limitation |
| Automatyczny krótki opis dokumentów Excel i CSV czasami się nie udaje. Treść jest mimo to odczytywana i odpowiada na pytania. | Known limitation |

## Tabele w PDF

| Stwierdzenie | Oznaczenie |
| --- | --- |
| Tabele w PDF są odczytywane **wiersz po wierszu**. W naszych testach pytania o pojedynczy wpis, największą i najmniejszą wartość oraz liczbę wierszy tabeli przeglądowej były poprawne. Scalone komórki, kilka tabel na jednej stronie i tabele rozciągające się na kilka stron nie były testowane; tam sprawdzaj wartości w podglądzie. | Known limitation |

## Skany

| Stwierdzenie | Oznaczenie |
| --- | --- |
| Zeskanowane pliki PDF są odczytywane przez rozpoznawanie tekstu i potem można je przeszukiwać. Dotyczy to drukowanych, czytelnych skanów całych stron. | Proven in test |
| Bez dostępnego rozpoznawania tekstu skan pozostaje bez tekstu; dokument kończy wtedy z komunikatem o błędzie, zamiast się zawiesić. Obraz zajmujący tylko część strony nie jest traktowany jako skan. | Proven in test |
| Pismo odręczne, pieczątki i kopie słabej jakości sprawdzaj ze źródłem. | Known limitation |

## Numery stron

| Stwierdzenie | Oznaczenie |
| --- | --- |
| Dla długich dokumentów (około 30 stron) numer strony był poprawny dla wszystkich dziesięciu pytań w powtórnym przebiegu; w pierwszym przebiegu jeden był przesunięty o jedną stronę. Numer strony nie jest gwarantowany: potwierdź stronę w podglądzie. | Known limitation |

## Obrazy i galeria

| Stwierdzenie | Oznaczenie |
| --- | --- |
| Galeria pokazuje tylko obrazy **osadzone w dokumentach** (na przykład w PDF lub Word), i tylko jeśli przetwarzanie obrazów jest włączone. Zdjęcia i skany przesłane osobno się tam nie pojawiają. | Known limitation |
| Opisy obrazów w galerii są obecnie puste („No caption”); wyszukiwanie tekstu opisu w galerii nic nie zwraca. | Known limitation |
| Zdjęcia przesłane osobno są odczytywane przez rozpoznawanie tekstu. Pytania o tekst zapisany na zdjęciu były poprawne w 24 z 24 przebiegów. Asystent nie ocenia zawartości obrazu (na przykład „Czy paleta jest uszkodzona?”). | Proven in test |
| We wcześniejszych wersjach testowych przesyłanie zdjęcia na ekranie było blokowane, dopóki nie włączono przetwarzania obrazów. Nie sprawdzaliśmy tego ponownie w bieżącej wersji. Zdjęcia można odczytać jako tekst. | Known limitation |

## Organizacje, uprawnienia i dane

| Stwierdzenie | Oznaczenie |
| --- | --- |
| Każda organizacja ma własny obszar. Druga organizacja nie uzyskała dostępu do bazy wiedzy, dokumentów, pobierania i asystentów pierwszej. | Proven in test |
| Role: osoba, która może tylko czytać (Viewer), nie może przesyłać, zmieniać, usuwać ani pobierać. Członkowie mają domyślnie uprawnienia Contributor. | Proven in test |
| Usunięte dokumenty nie pojawiają się już w odpowiedziach; miejsce jest zwalniane. | Proven in test |
| **Sub-organizacje są rozdzielone.** Baza wiedzy należy do sub-organizacji, które mają do niej dostęp, a każdy dokument należy dokładnie do jednej sub-organizacji. Użytkownik pracujący w sub-organizacji widzi dane tej sub-organizacji oraz dane ogólne organizacji, a nie dane innej sub-organizacji; każda sub-organizacja czyta i zmienia tylko własne dokumenty. Widok **CROSS** pokazuje wszystkie sub-organizacje. Jest tylko do odczytu, a czaty pozostają prywatne; aby utworzyć bazę wiedzy lub przesłać dokumenty, najpierw wybierasz sub-organizację. Wynika to z programu i jego zautomatyzowanych kontroli izolacji. Nie testowaliśmy tego od początku do końca w środowisku produkcyjnym, więc sprawdź to w pilotażu, zanim zapiszesz poufne dokumenty. | Known limitation |
| Dla każdej organizacji obowiązuje limit miejsca na dane; po jego przekroczeniu przesyłanie jest odrzucane. | Proven in test |

Pytania o miejsce przetwarzania, używany model językowy i umowy o powierzenie przetwarzania danych są rozstrzygane dla Twojego środowiska, wiążąco, w Twojej ofercie. Ta dokumentacja nie zawiera na ten temat żadnych stwierdzeń.

## Język

| Stwierdzenie | Oznaczenie |
| --- | --- |
| Przetestowano niemiecki, angielski i francuski. We wszystkich testach język odpowiedzi zgadzał się z językiem pytania, nawet gdy dokument był napisany w innym języku. To **nie jest gwarantowane**; w razie potrzeby podaj w pytaniu żądany język. Innych języków nie testowaliśmy. | Proven in test |
| Ekrany zależą od języka użytkownika DocBits. Sprawdziliśmy angielski i niemiecki. We wcześniejszych wersjach testowych niektóre komunikaty pojawiały się po chińsku. | Known limitation |

## Obsługa i funkcje

| Stwierdzenie | Oznaczenie |
| --- | --- |
| Zapisywanie rozmiaru sekcji w ustawieniach bazy wiedzy nie działało w naszych testach niezawodnie; nie sprawdzaliśmy tego ponownie w bieżącej wersji. | Known limitation |
| Diagramy Mermaid w dokumentach Markdown nie są rysowane. | Known limitation |
| Na ekranie nie można przenosić dokumentów między bazami wiedzy; między folderami w jednej bazie wiedzy można. | Known limitation |
| Kopia bazy wiedzy ma taką samą nazwę jak oryginał. | Known limitation |
| Dokumenty DocBits (faktury, dokumenty dostawy, umowy) jako źródło wiedzy bez ponownego przesyłania (**From DocBits**): przekazanie zweryfikowano przez interfejs dla programistów, a panel wyboru istnieje. Nie dodawaliśmy dokumentów przez panel. Każdy, kto może otworzyć bazę wiedzy, może czytać dodaną treść. | Known limitation |
| Przegląd tygodniowy (Automations) jest domyślnie wyłączony, dostarcza wynik do historii asystenta i nie wysyła e-maili. W testach uruchomił się po ręcznym starcie w ośmiu z dziewięciu branż. | Proven in test |
| Narzędzia wymagające logowania do usługi zewnętrznej nie mogą być obecnie zalogowane w Company Brain. | Known limitation |
| Graf wiedzy jest częścią szablonu branżowego Legal and contracts. Przetestowano go na osobnych demonstracyjnych bazach wiedzy; dziesięć umów testowych szablonu ma oczekiwane wyniki, ale pełny przebieg odbiorczy jeszcze się nie odbył. | Known limitation |

## Czasy odpowiedzi

| Stwierdzenie | Oznaczenie |
| --- | --- |
| Czas odpowiedzi wynosił średnio od 6 do 9 sekund, pojedyncze odpowiedzi do 25 sekund (kilka testów działało jednocześnie). Najdłużej trwały pytania o sprzeczności (od 11 do 15 sekund). Żadna odpowiedź nie trwała dłużej niż 60 sekund. | Proven in test |
## Co jest włączone w Twoim środowisku?

W Ustawienia, Organizacja, Funkcje zobaczysz status każdej funkcji. Dotyczy Twojej organizacji i może się różnić od naszego środowiska testowego.

* **Tak** (włączona): organizacja pozwala na funkcję. Na przykład dodane przez Ciebie modele można stosować tylko wtedy, gdy funkcja własnych modeli (**Own models**) jest ustawiona na **Tak**.
* **Nie** (wyłączona): funkcja jest oferowana, ale wyłączona. Sprawdź warunki; potem administrator może ją włączyć.
* **Jeszcze niedostępne:** funkcja nie jest obecnie oferowana w Twoim środowisku i nie możesz jej włączyć.

W naszym środowisku testowym (sprawdzonym 14 grudnia 2026) były włączone własne modele i usługi MCP. Wyszukiwanie internetowe, zewnętrzne źródła danych, środowisko kodu i kanały miały status Jeszcze niedostępne. To przykład, nie obietnica: nie zobowiązujemy się do tych funkcji ani do konkretnego kanału lub połączenia w Twoim środowisku. Rozstrzyga to, co widać w Ustawienia, Organizacja, Funkcje. Sam przełącznik na ekranie nie dowodzi działającego połączenia.

[Administracja](administration.md) · [Jak zlecić zadanie kilku agentom](multi-agent.md)

## Nie testowano (brak możliwości wypowiedzi)

* Obciążenie z kilku organizacji jednocześnie, bardzo duże importy, równoległe przesyłanie plików powyżej 20 MB.
* Pobieranie więcej niż 200 dokumentów lub bardzo dużych wolumenów.
* Zachowanie, gdy usługa podsumowania lub osadzania zawiedzie podczas zmiany tekstu.

Zobacz też: [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md) oraz [Rozwiązywanie problemów](troubleshooting.md).
