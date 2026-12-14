# Wybór odpowiedniego agenta

## Który agent odpowiada na moje pytanie?

Dostawca Demo Nord przerywa dostawy P7. Dział zakupów musi dziś wyjaśnić trzy rzeczy. Kiedy kończy się dostawa? Jaka jest wartość zamówienia? Które zakłady potrzebują zamiennika? Wybierz agenta według pytania, na które chcesz teraz odpowiedzieć.

Te pięć wpisów to agenci zintegrowani. Wybór modelu językowego jest osobnym ustawieniem. Własnych agentów możesz skonfigurować oddzielnie dla stałych zadań i źródeł danych.

<figure><img src="../../.gitbook/assets/cb-select-pl-choice.png" alt="Który agent odpowiada na moje pytanie?"><figcaption><p>Który agent odpowiada na moje pytanie?</p></figcaption></figure>

| Twoje pytanie | Agent w czacie | Co sprawdzasz |
| --- | --- | --- |
| Znalezienie daty | [Standard](choose-the-right-agent/standard.md) | Data wpływu i zakończenie dostaw |
| Porównanie kilku dokumentów | [Thorough](choose-the-right-agent/thorough.md) | Zasada i wyjątek |
| Zrozumienie przebiegu procesu | [Pytania do wiki](choose-the-right-agent/wiki-questioner.md) | Odpowiedzialności i kroki weryfikacji |
| Obliczenia na tabelach | [Analityk danych DocBits](choose-the-right-agent/docbits-data-analyst.md) | Kwota i wykluczone wiersze |
| Śledzenie zależności | [Ekspert grafu wiedzy](choose-the-right-agent/knowledge-graph-expert.md) | Powiązanie i oryginalny dowód |

<figure><img src="../../.gitbook/assets/cb-select-pl-menu.png" alt="Wpis na liście wyboru"><figcaption><p>Wpis na liście wyboru</p></figcaption></figure>

W starszych wersjach pierwsze dwa wpisy mogą nadal nazywać się Quick Answer i Smart Reasoning. Kolejność i widoczni agenci zależą od włączonych funkcji.

Na zrzutach ekranu niektóre nazwy są po niemiecku. Poniżej znajdziesz ich odpowiedniki. **Pytania do wiki** ↔ Wiki-Fragen · **Analityk danych DocBits** ↔ DocBits Datenanalyst · **Ekspert grafu wiedzy** ↔ Wissensgraph-Experte

## Jak przygotować ćwiczenie

[Pobierz pakiet ćwiczeniowy (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/P7-V57-pl.zip)

Plik ZIP zawiera sześć fikcyjnych plików PDF i jeden plik CSV. Rozpakuj go. Na pierwszą próbę wystarczy K57.pdf. Do porównania wszystkich pięciu agentów potrzebna jest własna baza wiedzy ćwiczebnej.

### Szybki start z jednym plikiem

Do szybkiego pytania możesz przesłać K57.pdf bezpośrednio na nowy czat. Do ćwiczeń wiki i graficznego sam załącznik nie wystarczy.

### Pliki

1. Otwórz w Company Brain bazy wiedzy. Utwórz bazę wiedzy opartą na dokumentach i nazwij ją P7 Demo · V57. Użyj obszaru testowego z ograniczonym dostępem.
2. Przed przesłaniem otwórz ustawienia zaawansowane. Włącz wyszukiwanie RAG dla fragmentów tekstu, a do ćwiczenia wiki dodatkowo automatyczne tworzenie stron wiki. Dla relacji najpierw postępuj zgodnie z instrukcją grafu wiedzy.
3. Zapisz bazę wiedzy. Dodaj siedem rozpakowanych plików jako dokumenty i uruchom przetwarzanie. Sprawdź listę plików. Przeszukiwalny tekst nie oznacza jeszcze, że wiki i graf są gotowe.

[Włącz graf wiedzy](choose-the-right-agent/knowledge-graph-expert.md)

<figure><img src="../../.gitbook/assets/cb-select-pl-index.png" alt="Baza wiedzy i wyszukiwanie"><figcaption><p>Baza wiedzy i wyszukiwanie</p></figcaption></figure>

Otwórz nowy czat. Kliknij pod polem wprowadzania bieżącego agenta i wybierz nazwę z tabeli. Wpisz @V57 i wybierz bazę wiedzy na liście wyników. Pojedyncze dopasowanie pliku ogranicza pytanie do tego pliku.

Przed wysłaniem sprawdź nazwę nad polem wprowadzania. Usuń obce źródła za pomocą krzyżyka. Dodatkowo ogranicz dostęp przez uprawnienia.

Jeśli widzisz tylko pojedyncze pliki, sprawdź, czy jesteś we właściwej organizacji i czy posiadasz uprawnienia do odczytu bazy wiedzy. Wybierz spośród wyników kolekcję z ikoną folderu.

## Jeden przypadek, pięć perspektyw

Zrzut ekranu pokazuje test z niemieckimi oryginałami plików ćwiczeniowych. W pakiecie do pobrania znajdziesz polskie wersje. Identyfikatory plików i liczby są takie same. Sformułowania i położenie cytowanych fragmentów mogą się różnić.

### 1 · [Standard](choose-the-right-agent/standard.md)

Na jaką datę kończy się dostawa P7 zgodnie z K57? Podaj źródło.

<figure><img src="../../.gitbook/assets/cb-select-pl-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

K57 potwierdza zakończenie dostaw dla P7 na 30.09.2027. 15.06.2027 to data wpływu pisma. To źródło nie mówi nic o P8.

### 2 · [Thorough](choose-the-right-agent/thorough.md)

Porównaj V57, N57 i K57. Kiedy kończy się dostawa P7 i P8? Udokumentuj obie daty.

<figure><img src="../../.gitbook/assets/cb-select-pl-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

V57 podaje 31.12.2027. N57 przesuwa zakończenie tylko dla P7 na 30.09.2027. K57 potwierdza ten termin. P8 pozostaje na 31.12.2027. Dział zakupów potrzebuje dla P7 wcześniej zastępczego dostawcy.

### 3 · [Pytania do wiki](choose-the-right-agent/wiki-questioner.md)

Jak wygląda zmiana dostawcy dla P7? Wskaż odpowiedzialne osoby i podaj odnośniki do stron wiki.

<figure><img src="../../.gitbook/assets/cb-select-pl-out3.png" alt="Pytania do wiki · W57.pdf"><figcaption><p>Pytania do wiki · W57.pdf</p></figcaption></figure>

Dział zakupów rejestruje wypowiedzenie i ustala zakłady. Dział kontroli jakości weryfikuje Z17 i Z18. Brakuje-li daty, występuje o nią na piśmie. Dopiero po weryfikacji kierownik zakładu potwierdza zmianę.

### 4 · [Analityk danych DocBits](choose-the-right-agent/docbits-data-analyst.md)

W B57.csv wybierz tylko potwierdzone zamówienia na P7. Pomiń pozostałe produkty i anulowane zamówienia. Podaj numery wybranych zamówień i oblicz dla nich wartość netto według zakładów oraz łącznie (ilość × cena jednostkowa).

<figure><img src="../../.gitbook/assets/cb-select-pl-out4.png" alt="Analityk danych DocBits · B57.csv · B57.pdf"><figcaption><p>Analityk danych DocBits · B57.csv · B57.pdf</p></figcaption></figure>

Dla P7 B01 i B02 w zakładzie Północ dają razem 1900 EUR. B03 w zakładzie Południe daje 1200 EUR. Potwierdzona wartość netto wynosi 3100 EUR. B04 jest anulowane, a B05 należy do P8. Kwota jest wartością zamówienia, nie prognozą dodatkowych kosztów.

### 5 · [Ekspert grafu wiedzy](choose-the-right-agent/knowledge-graph-expert.md)

Które zakłady i linie są powiązane z Demo Nord za pośrednictwem P7? Pokaż relacje ze źródłami.

<figure><img src="../../.gitbook/assets/cb-select-pl-out5.png" alt="Ekspert grafu wiedzy · R57.pdf"><figcaption><p>Ekspert grafu wiedzy · R57.pdf</p></figcaption></figure>

Demo Nord dostarcza P7. Zakład Północ używa P7 w L1, a zakład Południe w L2. Zakład Zachód używa P8 w L3. Sam fakt, że dostawca jest ten sam, nie oznacza, że zmiana dotyczy linii L3.

## Pięć wyników do przekazania

Zbierz pięć sprawdzonych wyników w tabeli ze źródłem, ustaleniem, otwartym pytaniem i osobą odpowiedzialną. Zmiana na liście wyboru nie przekazuje zadania automatycznie. Przy delegowaniu sprawdź wywołania narzędzi i zakończenie każdego zadania. Brak funkcji? Przenieś wyniki ręcznie.

```text
Podsumuj wyłącznie sprawdzone ustalenia dotyczące zmiany dostawcy. Oddziel terminy końcowe, potwierdzoną wartość zamówienia, dotknięte linie, brakujące dowody i odpowiedzialności. Przy każdym stwierdzeniu podaj źródło. Oznacz luki. Nie inicjuj zamówienia, zatwierdzenia ani wiadomości.
```

### Test dwóch zadań cząstkowych na tym samym czacie

Wybierz dla tego ćwiczenia drugiego agenta na liście. Uruchom nowy czat. Zlecenie zawiera już zweryfikowane dane. W ten sposób testujesz delegowanie. Do wyszukiwania w dokumentach źródłowych użyj pojedynczych ćwiczeń.

```text
Uruchom dwa subagenty równolegle za pomocą spawn_agent. Używaj wyłącznie tych zweryfikowanych danych ćwiczebnych. A sprawdza terminy z V57 i N57. B sprawdza zakres z R57 i B57. V57 kończy się 31.12.2027, N57 przesuwa P7 na 30.09.2027. R57 wymienia P7 w L1 i L2, P8 w L3. Potwierdzona wartość P7 zgodnie z B57 to 3100 EUR. Poczekaj na oba i podsumuj wyniki dla działu zakupów w maksymalnie trzech zdaniach. Bez wysyłki, bez zatwierdzenia. Jeśli nie uda się przekazać zadań, wyraźnie to zaznacz. Odpowiedz po polsku w maksymalnie trzech krótkich zdaniach ze źródłami.
```

Otwórz wywołania narzędzi i wyszukaj dwa zakończone zadania. Dwa akapity w odpowiedzi nie wystarczą jako dowód. Role A i B obowiązują dla tego zlecenia. Pięć wpisów w menu nie zostanie przez to automatycznie wykonanych łącznie.

<figure><img src="../../.gitbook/assets/cb-select-pl-joint.png" alt="Sprawdzenie wywołań narzędzi"><figcaption><p>Sprawdzenie wywołań narzędzi</p></figcaption></figure>

[Współpraca wielu agentów](multi-agent.md) · [Konfigurowanie własnych agentów](agents.md) · [Automatyzacje](automations.md) · [Baza wiedzy i wyszukiwanie](knowledge-bases-and-search.md)

## Wypróbuj samodzielnie

Na pierwszą próbę wybierz przypadek ze znanym wynikiem. Następnie zastąp pliki ćwiczebne zatwierdzonymi własnymi dokumentami. Najpierw sprawdź przypadek z kompletnymi dokumentami, a następnie przypadek z luką.

[Współpraca wielu agentów · 12](multi-agent-use-cases.md)

## Asystenci szablonów branżowych

**Custom Agents** na liście to asystenci Twoich szablonów branżowych (zobacz [Szablony branżowe](industry-templates/README.md)). Są przygotowani na dokumenty jednej branży: każdy ma stałe instrukcje i pracuje z bazami wiedzy swojego szablonu. Wszyscy działają w kilku krokach i korzystają z wyszukiwania, czytania dokumentów i wyświetlania listy dokumentów; niektórzy potrafią też zadać Ci pytanie.

Gdy wybierzesz jednego z nich, jego bazy wiedzy pojawią się jako znaczniki nad polem wprowadzania. Do pytań o dokumenty Twojej branży wybierz odpowiedniego asystenta zamiast wbudowanego agenta.

## Wybór baz wiedzy

Wbudowani agenci są skonfigurowani tak, aby przeszukiwać wszystkie bazy wiedzy, które możesz czytać. Znaczniki nad polem wprowadzania pokazują, które bazy wiedzy są używane; możesz usunąć jedną, klikając jej **×**, aby zawęzić wyszukiwanie. Mniej, ale lepiej dopasowanych baz wiedzy daje dokładniejsze odpowiedzi.

## Wiki i graf wiedzy: czego się spodziewać

Dwaj wyspecjalizowani agenci pomagają tylko w bazach wiedzy z odpowiednim indeksem. Osiem z dziewięciu szablonów branżowych korzysta ze standardowego wyszukiwania dokumentów („RAG Search”) i nie ma ani Wiki, ani grafu wiedzy. Szablon **Legal and contracts** buduje graf wiedzy w swojej bazie wiedzy **Contracts and amendments** (zobacz [Legal and contracts](industry-templates/legal-and-contracts.md)). Opcja Wiki i ustawienie grafu wiedzy są dostępne w ustawieniach bazy wiedzy, a obaj agenci pojawiają się na liście agentów. Wiki i graf wiedzy przetestowaliśmy na osobnych demonstracyjnych bazach wiedzy, nie od początku do końca na szablonach branżowych.
## Co jest włączone w Twoim środowisku?

W Ustawienia, Organizacja, Funkcje zobaczysz status każdej funkcji. Dotyczy Twojej organizacji i może się różnić od naszego środowiska testowego.

* **Tak** (włączona): organizacja pozwala na funkcję. Na przykład dodane przez Ciebie modele można stosować tylko wtedy, gdy funkcja własnych modeli (**Own models**) jest ustawiona na **Tak**.
* **Nie** (wyłączona): funkcja jest oferowana, ale wyłączona. Sprawdź warunki; potem administrator może ją włączyć.
* **Jeszcze niedostępne:** funkcja nie jest obecnie oferowana w Twoim środowisku i nie możesz jej włączyć.

W naszym środowisku testowym (sprawdzonym 14 grudnia 2026) były włączone własne modele i usługi MCP. Wyszukiwanie internetowe, zewnętrzne źródła danych, środowisko kodu i kanały miały status Jeszcze niedostępne. To przykład, nie obietnica: nie zobowiązujemy się do tych funkcji ani do konkretnego kanału lub połączenia w Twoim środowisku. Rozstrzyga to, co widać w Ustawienia, Organizacja, Funkcje. Sam przełącznik na ekranie nie dowodzi działającego połączenia.

[Administracja](administration.md) · [Jak zlecić zadanie kilku agentom](multi-agent.md)

Zobacz też: [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md#zadawanie-pytania-i-otwieranie-zrodla) oraz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md).
