# Polityka prywatności rozszerzenia DocBits Company Brain do przeglądarki Chrome

Obowiązuje od 17 grudnia 2026 r. · Wersja 1.2.1

DocBits Company Brain umożliwia przeszukiwanie bazy wiedzy organizacji, zadawanie pytań oraz zapisywanie fragmentów stron internetowych i notatek w panelu bocznym przeglądarki Chrome. **Samo otwarcie panelu nie powoduje przesłania oglądanej strony do DocBits.** To Ty decydujesz, co chcesz przechwycić. Przed zapisaniem sprawdź podgląd i wybrany obszar roboczy.

## Co się dzieje podczas korzystania z rozszerzenia

- **Logowanie.** Wybierz Sandbox (Test), Prod (EU) lub Prod (US). Logowanie odbywa się w witrynie DocBits. Rozszerzenie nie otrzymuje Twojego hasła. Chrome zwraca kod autoryzacyjny, który rozszerzenie wymienia na token dostępu za pomocą protokołu OAuth z mechanizmem PKCE. Aby wyświetlić dostępne treści, DocBits przetwarza dane profilu Twojego konta, informacje o przynależności do organizacji, uprawnienia oraz nazwy i identyfikatory obszarów roboczych i baz wiedzy.
- **Wyszukiwanie i czat.** Gdy wysyłasz zapytanie, rozszerzenie przekazuje je do DocBits wraz z informacją o wybranym obszarze roboczym i bazie wiedzy. W przypadku pytań przesyła również identyfikator rozmowy i tryb odpowiedzi. DocBits może wykorzystać wcześniejsze wiadomości i odpowiednie fragmenty materiałów, aby przygotować odpowiedź ze wskazaniem źródeł. Rozmowy mogą być przechowywane na serwerze.
- **Fragmenty stron internetowych.** Gdy zlecasz przechwycenie treści, rozszerzenie tymczasowo odczytuje tytuł i adres URL aktywnej karty oraz, zależnie od Twojego wyboru, zaznaczony tekst, obszar strony lub tekst artykułu. Z przechwyconych adresów URL usuwa parametry zapytania i fragmenty identyfikowane znakiem #. Tytuły, ścieżki i tekst nadal mogą zawierać dane osobowe. Podczas zapisywania do DocBits trafiają tekst widoczny w podglądzie, tytuł i ewentualny wyświetlany link do źródła albo wybrany adres URL. Przy imporcie z adresu URL serwer DocBits wysyła żądanie pobrania strony do witryny docelowej. Jej operator otrzymuje żądaną ścieżkę i adres sieciowy serwera.
- **Notatki.** Gdy zapisujesz notatkę, jej tytuł i tekst w formacie Markdown trafiają do wybranej bazy wiedzy. Osoby mające dostęp do tej bazy mogą wyszukiwać i czytać zapisane notatki oraz fragmenty stron.
- **Skróty klawiaturowe.** Chrome przekazuje rozszerzeniu wywołane polecenie otwarcia panelu, rozpoczęcia pytania lub przygotowania fragmentu strony. Rozszerzenie nie śledzi historii przeglądania ani nie rejestruje klawiszy naciskanych na stronach internetowych.

## Gdzie odbywa się przetwarzanie

Opcjonalny filtr AI w przeglądarce Chrome wybiera akapity z podglądu na Twoim urządzeniu. Nie wysyła tego tekstu do zdalnej usługi AI. DocBits obsługuje wyszukiwanie, indeksowanie i czat na swoich serwerach. W zależności od konfiguracji organizacji dostawcy usług hostingu, indeksowania i AI, z którymi zawarto umowy, mogą przetwarzać treści niezbędne do realizacji tych funkcji, w tym pytania, fragmenty tekstu i kontekst rozmowy.

Rozszerzenie łączy się przez HTTPS z usługami uwierzytelniania i API DocBits w wybranym środowisku. Na potrzeby świadczenia i zabezpieczenia usługi otrzymują one dane połączenia, takie jak adres IP i czas żądania. DocBits korzysta z infrastruktury DigitalOcean we Frankfurcie dla środowiska produkcyjnego w UE oraz w San Francisco dla środowiska produkcyjnego w USA. Korzystaj wyłącznie z regionu zatwierdzonego przez organizację, a w środowisku Sandbox używaj danych przykładowych. Zapytaj administratora o dostawców, miejsca przetwarzania oraz zabezpieczenia przewidziane w umowie organizacji w przypadku przekazywania danych poza Europejski Obszar Gospodarczy.

## Przechowywanie i usuwanie danych

Chrome przechowuje lokalnie wybrane środowisko i publiczny identyfikator klienta OAuth do czasu wyczyszczenia danych rozszerzenia lub jego usunięcia. W przypadku oczekujących skrótów w tymczasowej pamięci sesji przechowywane są polecenie, identyfikatory karty i okna oraz czas wywołania. Rozszerzenie przechowuje w pamięci tokeny dostępu i niezapisane wersje robocze. Zamknięcie panelu kończy sesję lokalną. Wylogowanie powoduje również wysłanie żądania unieważnienia tokenu.

Wylogowanie lub usunięcie rozszerzenia nie usuwa z serwera rozmów, notatek, fragmentów stron ani indeksów wyszukiwania. Organizacja określa okres ich przechowywania zgodnie z umową z DocBits i z uwzględnieniem obowiązków prawnych. Aby usunąć zapisane treści lub rozmowy, skontaktuj się z administratorem obszaru roboczego. Kopie zapasowe wygasają zgodnie z obowiązującym harmonogramem. Informacje o hostingu, dziennikach i kopiach zapasowych znajdziesz na stronie [Przechowywanie, retencja i usuwanie danych](data-storage-and-retention.md).

## Ograniczone wykorzystanie

FELLOWPRO AG wykorzystuje i przekazuje dane użytkowników, w tym informacje otrzymane za pośrednictwem interfejsów API Google, zgodnie z [zasadami Chrome Web Store dotyczącymi danych użytkowników i zawartymi w nich wymogami ograniczonego wykorzystania](https://developer.chrome.com/docs/webstore/program-policies/limited-use). Wykorzystujemy dane wyłącznie do udostępniania, zabezpieczania i ulepszania opisanych tu funkcji. Nie sprzedajemy ich ani nie wykorzystujemy do celów reklamowych, oceny zdolności kredytowej lub udzielania pożyczek. Udostępniamy je tylko w zakresie dozwolonym przez te zasady. Pracownicy i usługodawcy mogą czytać treści wyłącznie za Twoją zgodą udzieloną w konkretnym celu, ze względów bezpieczeństwa lub z przyczyn prawnych albo w postaci zagregowanej i zanonimizowanej na potrzeby dozwolonych działań wewnętrznych.

## Odpowiedzialność, prawa i kontakt

Dostawcą rozszerzenia jest FELLOWPRO AG, Anzinger Straße 21a, 85586 Poing, Niemcy. Organizacja określa cel i podstawę prawną przetwarzania treści w swoim obszarze roboczym. Gdy FELLOWPRO przetwarza te treści w imieniu organizacji, działamy jako podmiot przetwarzający na podstawie właściwej umowy powierzenia przetwarzania danych. W zakresie naszych własnych działań związanych z obsługą kont i bezpieczeństwem powołujemy się, w stosownych przypadkach, na wykonanie zawartej z Tobą umowy oraz na nasz prawnie uzasadniony interes polegający na zapobieganiu nadużyciom i zabezpieczaniu dostępu (art. 6 ust. 1 lit. b i f RODO).

W zależności od obowiązujących przepisów możesz żądać dostępu do danych, ich sprostowania, usunięcia, ograniczenia przetwarzania lub przeniesienia danych. Możesz również wnieść sprzeciw wobec przetwarzania, wycofać zgodę ze skutkiem na przyszłość i złożyć skargę do organu ochrony danych. W sprawach związanych z danymi w obszarze roboczym skontaktuj się ze swoją organizacją. Jeśli potrzebujesz pomocy, skontaktuj się z [FELLOWPRO Compliance](mailto:compliance@fellowpro.com) lub naszym [inspektorem ochrony danych](mailto:info@datenbeschuetzerin.de). Nie wysyłaj haseł ani tokenów dostępu.
