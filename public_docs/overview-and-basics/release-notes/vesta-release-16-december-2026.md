# VESTA · Wydanie grudniowe V2612 (Planowane)

> **W środowisku testowym od 8 grudnia 2026 r. Wdrożenie produkcyjne zaplanowano na środę 16 grudnia 2026 r.**

Opis dotyczy środowiska testowego z 11 grudnia. Dostępność zależy od ostatecznej wersji, włączonych modułów i uprawnień użytkownika.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/v6/pl.mp4" %}

## Nowe funkcje

W wydaniu V2612 DocBits wprowadza dwie wersje OCR, **Nexus** i **Nexus Classic**.

### Company Brain

Zadawaj pytania dotyczące dokumentów organizacji i otwieraj wskazane fragmenty, aby sprawdzić odpowiedzi. Porównaj na przykład kartę produktu z certyfikatami dostawcy, aby ustalić, który certyfikat wygaśnie najwcześniej, a który nie ma daty ważności.

Administratorzy mogą włączyć Company Brain w sekcji **Ustawienia → Moduły → Integracja dokumentów**. Zespoły mogą porządkować dokumenty w bazach wiedzy, udostępniać źródła i korzystać z agentów przy powtarzających się pytaniach.

Po włączeniu grafu wiedzy można sprawdzić, które certyfikaty dotyczą danego artykułu i dostawcy. Zespół może zebrać te dokumenty w bazie wiedzy i wskazać je agentowi jako źródła do cyklicznych kontroli. Administrator wybiera modele i funkcje dostępne dla organizacji. Aplikacja webowa 11.55.6 zawiera interfejs Company Brain 0.10.23. Lista usług nie podaje osobnej wersji serwera Company Brain.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md) · [Konfiguracja bazy wiedzy](../../advanced-functions-and-tools/knowledge-assistant/set-up-a-knowledge-base.md) · [Czat ze źródłami](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md)

### Przyjmowanie zamówień

Funkcja przyjmowania zamówień (Order Intake) przygotowuje zamówienie sprzedaży do weryfikacji na podstawie wiadomości e-mail klienta lub wklejonego tekstu. DocBits porównuje każdą pozycję z kartoteką artykułów. Jeśli klient zamówi „dwa filtry” bez podania kodu, można porównać propozycje i wybrać właściwy filtr przed zatwierdzeniem. W przypadku zamówień e-mail można też poprosić klienta o wyjaśnienie.

Organizacja potrzebuje subskrypcji **AI Workforce**. Administrator nadaje uprawnienia i konfiguruje aktywny eksport dla **Sales Order (Order Intake)**. Zamówienia w PDF nie są obecnie obsługiwane.

W środowisku sandbox potwierdzono jeden udany eksport do **Infor M3**. Przetwarzanie wklejonego tekstu może się zatrzymać. Poprawka czeka na weryfikację w środowisku sandbox. Inne systemy ERP wymagają potwierdzenia.

[Przyjmowanie zamówień](../../end-user-and-partner-section/end-user-section/order-intake.md) · [Jak aktywować](../../end-user-and-partner-section/end-user-section/order-intake.md#jak-aktywowac) · [Sprawdzanie nowego zamówienia](../../end-user-and-partner-section/end-user-section/order-intake.md#sprawdzanie-nowego-zamowienia) · [Konfiguracja eksportu do ERP (administratorzy)](../../end-user-and-partner-section/end-user-section/order-intake.md#konfiguracja-eksportu-do-erp-administratorzy)

### Zastępstwo przy zatwierdzaniu

**Zapowiedź · Dostępność w V2612 wymaga potwierdzenia**

Wybierz osobę, która może zatwierdzać dokumenty przypisane do Ciebie podczas urlopu. W razie nagłej nieobecności kierownik może od razu ustawić zastępstwo. [Zastępstwo przy zatwierdzaniu](../../end-user-and-partner-section/end-user-section/approval-delegation.md)

### Od raportu Touchless Intelligence do dokumentów

Wybierz przyczynę interwencji ręcznej, okres i typ dokumentu, a następnie otwórz **Dokumenty**. Panel boczny zachowuje przyczynę, obszar, liczbę dokumentów i filtry. Wyszukaj dostawcę, aby sprawdzić, czy problem powtarza się w kilku dokumentach. Jeśli dostępna jest propozycja zmiany, widok szczegółowy pokazuje problem i podgląd rozwiązania. Zastosowanie zmodyfikowanej propozycji jest jeszcze testowane.

[Korzystanie z panelu](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-dashboard.md) · [Touchless Intelligence: Propozycje zmian i raporty](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-change-proposals.md)

### Przepływy pracy, zapytania i eksport

* **Odszukanie przepływu.** Wyszukaj dziennik według identyfikatora dokumentu i otwórz go w osobnym oknie, aby zachować widok pulpitu. Notatka na karcie przepływu dostarcza wskazówek do danego kroku. Zachowanie notatki po zapisie i ponownym otwarciu wymaga jeszcze sprawdzenia. [Dzienniki przepływów pracy](../../administration-and-setup/workflow/workflow-logs.md)
* **Ponowne uruchomienie przepływów.** Zaznacz jeden lub kilka dokumentów i wybierz aktywne przepływy do ponownego uruchomienia. Sprawdzono okno wyboru. Wykonanie, uprawnienia i zapis w dzienniku czekają na weryfikację.
* **Prośba o brakujące dane.** W trybie *Pending Input* odbiorca odpowiada na pytanie, a dokument pozostaje tylko do odczytu. Następnie wraca do zespołu. Ten przebieg sprawdzono w środowisku sandbox. Poczta, przypomnienia i upływ terminu wymagają weryfikacji. [Pending Input](../../end-user-and-partner-section/end-user-section/pending-input.md)
* **Ponowienie eksportu do jednego systemu.** Jeśli archiwum przyjęło dokument, a ERP go odrzucił, ponowienie powinno wysłać dokument wyłącznie do ERP. Zmiana znajduje się w wersjach kandydujących. Pełny test częściowego niepowodzenia jest jeszcze otwarty.

### Zamówienia zakupu i faktury elektroniczne

* **Pozycje zamówienia.** Plik PDF i dane zamówienia można przewijać niezależnie. Na wąskim ekranie PDF pojawia się nad danymi. Ustawienie typu dokumentu ogranicza wybór do pozycji, które można dopasować, z opcją wyświetlenia wszystkich. Sprawdzono wybór domyślny. Pozostaje pełny test z włączonym filtrem. [Pulpit nawigacyjny zamówienia zakupu](../../end-user-and-partner-section/end-user-section/purchase-order-dashboard.md)
* **Źródło wartości.** Historia pola nagłówka może wskazać, kiedy wartość pochodziła z ekstrakcji, reguły, skryptu lub danych podstawowych. Niektóre sekwencje są jeszcze sprawdzane. Skrypty mogą odczytać oryginalną treść e-faktury, także dane niewidoczne w podglądzie. Wybór tego pola w edytorach reguł wymaga dalszej weryfikacji.

## Partnerzy i konsultanci

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/partner/v3/pl.mp4" %}

**Ile czasu zostaje dla klientów?** Zapytaj Company Brain o fragment przesłanej instrukcji klienta. Czat DocBits pomaga sprawdzić ustawienia. Dzięki MCP porównasz pola docelowe i przygotujesz listę otwartych kwestii. Klient potwierdza odbiór w ERP i zatwierdza zmiany.

> Szacunek dla powtarzalnej konfiguracji z istniejącym połączeniem Infor, sprawdzonym profilem pól i gotowym szablonem. Nie przeprowadzono jeszcze badania czasu pracy.

| Ręcznie | Z czatem | Z MCP |
| ---: | ---: | ---: |
| 240 min | 175 min | 159 min |

W tym przykładzie porównanie pól ma zająć 32 minuty zamiast 60. Łączny wynik uwzględnia już tę oszczędność.

Dziesięć pełnych konfiguracji z MCP może dać miesięcznie 13,5 godziny oszczędności przed odliczeniem przygotowania i poprawek.

[**Moduł testów**](../../administration-and-setup/setup/testing/testing-module/start-a-test.md) · Zapisany test można powtarzać i oceniać w DocBits lub przez połączonego agenta MCP. Szacunki nie obejmują korzyści z ponownego użycia kroków. Młodsi konsultanci mogą pytać bez zapamiętywania menu i nazw pól.

Przykład z Infor wymaga włączonych funkcji i odpowiednich uprawnień. Aby uruchamiać testy przez MCP, administrator organizacji zezwala na zdalne uruchamianie w sekcji **Ustawienia → Testing → Dane wejściowe** i pozostawia kartę otwartą.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md) · [Asystent ustawień](../../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../../advanced-functions-and-tools/docbits-mcp/README.md)

## Ulepszenia

Edytor układu pozwala cofać, ponawiać i przeglądać zmiany przed zapisaniem. Dane wyeksportowane z pulpitu mają format liczb i dat programu Excel, co ułatwia obliczenia oraz sortowanie.

* **Układy i ustawienia.** Lista układów pozwala otworzyć istniejący układ bez tworzenia nowego. Asystent ustawień pokazuje, kto i kiedy wyłączył ustawienie, o ile historia zawiera te dane.
* **eDocs i konta pocztowe.** Formaty dokumentów są pogrupowane według kraju. Dostępny jest podgląd XML, JSON i PDF. Ekran edycji konta OAuth pozwala wymienić sekret klienta. Sprawdzono ekran, a import po wymianie wymaga testu.
* **Live Testing.** Szablon testowy JSON można zaimportować w przeglądarce z aktywną sesją lub uruchomić test przez MCP. Po usunięciu, cofnięciu lub zmianie kolejności nagranych kroków ich numeracja zgadza się z dziennikiem. [Szablony](../../administration-and-setup/setup/testing/testing-module/templates.md)

## Wydajność

Aplikacja pobiera dane subskrypcji raz na sesję, a saldo dopiero wtedy, gdy jest potrzebne. Przy zapisie dokumentu DocBits usuwa tylko odpowiednie wpisy z pamięci podręcznej i nie przetwarza dwukrotnie odczytanych wartości.

W teście z syntetycznym dokumentem o rozmiarze 10,02 MB czas przygotowania danych skrócił się **o 54,8%**. Łączna oszczędność czasu zależy od rozmiaru dokumentu, reguł i obciążenia systemu.

* **Start aplikacji.** W dwóch nowych sesjach sandbox wysłano po jednym żądaniu danych subskrypcji. Osiem zmierzonych żądań trwało od 50 do 118 ms, średnio 77,9 ms. Saldo jest pobierane osobno po otwarciu widoku zużycia.
* **Zapis dokumentu.** W opisanym teście czas przygotowania danych spadł z 84,6–93,7 ms do 36,9–41,0 ms. W 762 obserwowanych zapisach nie wystąpił błąd czyszczenia danych. Na czterech instancjach API potwierdzono usuwanie tylko właściwych wpisów z pamięci podręcznej.
* **Przetwarzanie równoległe.** API grupuje zapytania o aliasy danych podstawowych i reguły walidacji. Automatyczne skalowanie uwzględnia zaległe zadania o zwykłym priorytecie. Naprawa indeksu wyszukiwania przechodzi do kolejnych partii i pomija organizacje z wyłączonym wyszukiwaniem wektorowym. Wpływ na produkcję będzie można zmierzyć po wdrożeniu.

## Poprawione błędy

* Na fakturach CII dopłaty do ceny są uwzględniane w dopłatach do pozycji oraz w ich sumie w nagłówku.
* Ustawienie podziału według kodu kreskowego lub QR pozostaje zapisane po odświeżeniu strony. Podczas przewijania listy w filtrze osób przypisanych widok nie wraca na początek.
* Ponowny import dużego zamówienia zachowuje jego pozycje. Po osiągnięciu limitu zagnieżdżenia przepływu pracy wyświetlana jest przyczyna zatrzymania.

* **Ekstrakcja i dopasowanie.** Po przejściowym przekroczeniu czasu odczytu struktury ekstrakcji następuje ponowna próba. Tolerancja ilości przekazana jako tekst nie blokuje już eksportu. W środowisku przedprodukcyjnym dwukrotnie zaimportowano to samo zamówienie z 7 000 pozycji bez utraty pozycji.
* **Pulpit i dostawcy.** Bezpośredni odnośnik otwiera dziennik przepływu także wtedy, gdy dokumentu nie ma w widocznych wynikach. Okno dodawania dostawcy otwiera się również po usunięciu wcześniej skonfigurowanego pola. W zadaniach dzień i miesiąc są wyświetlane w lokalnej kolejności.
* **Raporty i eksport.** Wskaźnik diagnostyczny Touchless wykorzystuje pełne liczniki serwera. Komunikat wyjaśnia blokadę podwójnego eksportu w sprawdzonym przypadku. Eksport zbiorczy zwalnia blokadę przed upływem limitu czasu. We wcześniejszej wersji sandbox zaobserwowano 472 wykonania w ciągu ośmiu godzin bez przekroczenia limitu.

## Wydanie w liczbach

* **1 804 pull requesty powiązane z wydaniem** od 17 listopada do 11 grudnia do godz. 18:05 CET. Na historię 16 usług przypada 1 751, a na nowy pakiet Company Brain 53. Łącznie w 17 repozytoriach scalono 4 679 PR, w tym zmiany spoza porównywanych wersji.
* **Dodano 15 392 definicje testów i usunięto 2 528**, co daje wzrost netto o 12 864 w 16 repozytoriach. W 594 odrębnych raportach QA odnotowano 1 855 identyfikatorów przypadków testowych udokumentowanych po raz pierwszy oraz 9 097 kroków z wynikiem.
* **Co najmniej 486 712 wykonań testów automatycznych** przyniosło wynik w środowiskach sandbox w UE i USA. Odnotowano 480 502 wyniki pozytywne i 6 210 niepowodzeń. Dodatkowo pominięto 7 701 wykonań. Liczby obejmują powtórzenia na różnych wersjach. Dla 49 561 wykonań z wynikiem rewizja kodu lub drzewo plików odpowiadały wersji kandydującej.

Kontrole końcowe obejmują uprawnienia na drugim poziomie akceptacji, ponowienie częściowo udanego eksportu, przetwarzanie OCR oraz aktywację Company Brain i rozdzielenie dostępu do źródeł między organizacjami.

## Wersje produkcyjne i wersje w środowisku sandbox na 11 grudnia

Oba środowiska wskazują 15/15 załadowanych usług. Ideas podaje dodatkowo wersję bez wskaźnika stanu. W Auth Bridge drzewa źródłowe różnią się tylko oznaczeniami wersji i wdrożenia. Do wartości z tabeli należy doliczyć 53 PR pakietu Company Brain.

| Składnik | Produkcja | Wersja kandydująca w sandbox | PR w wydaniu |
|---|---|---|---:|
| API Service | 12.83.695.6 | 14.0.70 | 699 |
| Auth Bridge | 0.5.16.1 | 0.5.16 | 1 |
| Auth Service | 1.78.137 | 1.94.34 | 104 |
| Autoaccounting Service | 1.21.33 | 1.27.11 | 37 |
| Barcode Service | 1.18.42 | 1.23.16 | 29 |
| Docflow Service | 2.10.94 | 2.22.34 | 85 |
| Docnet Service | 1.56.43 | 1.62.19 | 32 |
| Email Service | 1.41.61 | 1.49.20 | 42 |
| Extraction Service | 1.55.133.3 | 1.71.32 | 63 |
| FTP Service | 1.32.65 | 1.41.9 | 34 |
| Fulltext Service | 1.42.88 | 1.52.33 | 90 |
| Ideas Service | 0.3.18 | 0.3.21 | 3 |
| OCR Service | 1.10.46 | 1.16.17 | 61 |
| Operator Service | 1.42.38 | 1.48.11 | 43 |
| Pomatch Service | 1.59.104 | 1.73.19 | 75 |
| Web App | 11.35.2.3 | 11.55.6 | 353 |

[Informacje o wydaniu](README.md) · [VESTA · Wydanie listopadowe V2611](vesta-hotfix-18-november-2026.md)
