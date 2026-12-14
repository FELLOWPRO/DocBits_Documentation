# Ekspert grafu wiedzy · Śledzenie zależności

Demo Nord dostarcza P7 i P8. We wrześniu kończą się tylko dostawy P7. Dla których linii produkcyjnych trzeba do tego czasu znaleźć zamiennik?

## Jak przygotować ćwiczenie

[Pobierz pakiet ćwiczeniowy (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/P7-V57-pl.zip)

Plik ZIP zawiera sześć fikcyjnych plików PDF i jeden plik CSV. Rozpakuj go. Na pierwszą próbę wystarczy K57.pdf. Do porównania wszystkich pięciu agentów potrzebna jest własna baza wiedzy ćwiczebnej.

**Pliki** · R57.pdf

1. Otwórz w Company Brain bazy wiedzy. Utwórz bazę wiedzy opartą na dokumentach i nazwij ją P7 Demo · V57. Użyj obszaru testowego z ograniczonym dostępem.
2. Przed przesłaniem otwórz ustawienia zaawansowane. Włącz wyszukiwanie RAG dla fragmentów tekstu, a do ćwiczenia wiki dodatkowo automatyczne tworzenie stron wiki. Dla relacji najpierw postępuj zgodnie z instrukcją grafu wiedzy.

## Włącz graf wiedzy

Wpis nie istnieje na czacie? Najpierw sprawdź organizację, a następnie pojedynczą bazę wiedzy. Potrzebujesz odpowiednich uprawnień administracyjnych. Jeśli nie widzisz obszaru organizacji, skontaktuj się z administracją.

### 1. Włącz organizację

W Company Brain otwórz ustawienia i przejdź do sekcji Organizacja. Wśród funkcji znajdź graf wiedzy. Upewnij się, że wybrano właściwą organizację. Zmiana obejmie całą organizację.

Jeśli widzisz angielskie etykiety, w ustawieniach organizacji znajdź **Knowledge graph**, a w bazie wiedzy **Advanced**.

<figure><img src="../../../.gitbook/assets/cb-select-pl-setting.png" alt="Włącz organizację"><figcaption><p>Włącz organizację</p></figcaption></figure>

Włącz przełącznik i poczekaj na potwierdzenie. Według interfejsu zmiana może trwać do 30 sekund. Następnie otwórz Company Brain ponownie i sprawdź wybór agenta. Już otwarte okno dialogowe może nadal pokazywać stary stan.

Jeśli nadal nie widać agenta, otwórz bazy wiedzy, poczekaj na załadowanie listy i rozpocznij tam nowy czat. Sprawdź menu ponownie.

### 2. Włącz ekstrakcję w bazie wiedzy

Otwórz ustawienia ćwiczeniowej bazy wiedzy. Rozwiń opcje zaawansowane, wybierz „Wykres wiedzy” i włącz wyodrębnianie encji i relacji. W tym przykładzie encjami są dostawca, pompa, zakład i linia.

<figure><img src="../../../.gitbook/assets/cb-select-pl-graph.png" alt="Włącz ekstrakcję w bazie wiedzy"><figcaption><p>Włącz ekstrakcję w bazie wiedzy</p></figcaption></figure>

### 3. Wybierz typy relacji

Wprowadź trzy typy relacji poniżej pojedynczo. Po każdym terminie kliknij podpowiedź. Sprawdź, czy trzy osobne wpisy pozostają z małym krzyżykiem. Sam wprowadzony tekst może zniknąć po opuszczeniu pola.

`dostarcza` · `używa` · `prowadzi`

Trzy pojęcia poniżej opisują relacje w przykładzie. Do własnych plików używaj tam obowiązujących oznaczeń. Automatyczne wyszukiwanie nowych typów relacji nie jest wymagane w tym ćwiczeniu.

<figure><img src="../../../.gitbook/assets/cb-select-pl-tags.png" alt="Wybierz typy relacji"><figcaption><p>Wybierz typy relacji</p></figcaption></figure>

### 4. Przetestuj tekst przykładowy

Skopiuj następujący akapit z R57 do pola tekstu przykładowego. Uruchom ekstrakcję. Sprawdź listę relacji od lewej do prawej. Jeśli pojawi się tylko ogólne komunikat o błędzie, najpierw sprawdź wybrane typy relacji.

```text
Demo Nord dostarcza P7. Zakład Północ używa P7 na linii L1. Zakład Południe używa P7 na linii L2. Zakład Zachód używa wyłącznie P8 na linii L3. Zmiana dotyczy linii, na których stosowane jest P7. Brak informacji o poddostawcach.
```

Podczas testu widoczne były cztery relacje. Jedna z nich łączy Demo Nord z P7. Linie były podane w tekście. Sprawdź, czy graf zawiera również powiązanie z zakładu do linii. Luka w grafie nie dowodzi awarii.

Zapisz ustawienia i dodaj pliki. W przypadku już istniejących dokumentów sprawdź, czy utworzono relacje. W razie potrzeby przetestuj ponowne przetwarzanie na osobnej kopii ćwiczebnej.

W wiki widok grafu pokazuje odwołania między stronami. Do pytania merytorycznego potrzebne są relacje wyekstrahowane z dokumentów. Pytaj o źródła, jeśli powiązanie występuje tylko w podsumowaniu.

Zapisz bazę wiedzy. Dodaj siedem rozpakowanych plików jako dokumenty i uruchom przetwarzanie. Sprawdź listę plików. Przeszukiwalny tekst nie oznacza jeszcze, że wiki i graf są gotowe.

## Wypróbuj w czacie

1. Otwórz nowy czat. Kliknij pod polem wprowadzania bieżącego agenta i wybierz nazwę z tabeli. Wpisz @V57 i wybierz bazę wiedzy na liście wyników. Pojedyncze dopasowanie pliku ogranicza pytanie do tego pliku.
2. Przed wysłaniem sprawdź nazwę nad polem wprowadzania. Usuń obce źródła za pomocą krzyżyka. Dodatkowo ogranicz dostęp przez uprawnienia.
3. Skonfiguruj ekstrakcję tak, jak opisano poniżej. Zapytaj o ścieżkę od dostawcy przez produkt do zakładu i linii. Otwórz R57 i sprawdź każde powiązanie osobno.

**Ekspert grafu wiedzy** ↔ Wissensgraph-Experte

Jeśli widzisz tylko pojedyncze pliki, sprawdź, czy jesteś we właściwej organizacji i czy posiadasz uprawnienia do odczytu bazy wiedzy. Wybierz spośród wyników kolekcję z ikoną folderu.

```text
Które zakłady i linie są powiązane z Demo Nord za pośrednictwem P7? Pokaż relacje ze źródłami. Odpowiedz po polsku w maksymalnie trzech krótkich zdaniach ze źródłami.
```

<figure><img src="../../../.gitbook/assets/cb-select-pl-in5.png" alt="Pytanie wyjściowe · Ekspert grafu wiedzy"><figcaption><p>Pytanie wyjściowe · Ekspert grafu wiedzy</p></figcaption></figure>

## Odpowiedź z testu

Zrzut ekranu pokazuje test z niemieckimi oryginałami plików ćwiczeniowych. W pakiecie do pobrania znajdziesz polskie wersje. Identyfikatory plików i liczby są takie same. Sformułowania i położenie cytowanych fragmentów mogą się różnić.

<figure><img src="../../../.gitbook/assets/cb-select-pl-out5.png" alt="Ekspert grafu wiedzy · R57.pdf"><figcaption><p>Ekspert grafu wiedzy · R57.pdf</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/cb-select-pl-proof.png" alt="Sprawdzenie wywołań narzędzi"><figcaption><p>Sprawdzenie wywołań narzędzi</p></figcaption></figure>

Otwórz podane źródło i porównaj odpowiedź z rozwiązaniem kontrolnym. Brak linku do źródła? Otwórz plik bezpośrednio w bazie wiedzy. Sama odpowiedź nie pokazuje jeszcze, jakiego narzędzia agent faktycznie użył.

### Rozwiązanie kontrolne

Demo Nord dostarcza P7. Zakład Północ używa P7 w L1, a zakład Południe w L2. Zakład Zachód używa P8 w L3. Sam fakt, że dostawca jest ten sam, nie oznacza, że zmiana dotyczy linii L3.

### Gdy czegoś brakuje

Bez R57 brakuje danych o liniach. Wyszukiwanie tekstowe może dostarczyć odpowiedź, mimo że w grafie brakuje krawędzi. Sprawdź wywołania narzędziowe i listę relacji, zanim uznasz powiązanie za wyekstrahowane.

## Dziesięć pytań do skopiowania

Pierwsze pytanie odpowiada testowi. Kolejne dziewięć pytań to ćwiczenia do Twojej własnej bazy wiedzy. Wskazania źródeł w nagraniach odnoszą się do danych przykładowych.

1. Które zakłady i linie są powiązane z Demo Nord za pośrednictwem P7? Pokaż relacje ze źródłami.
2. Jakie produkty dostarcza Demo Nord zgodnie ze źródłami?
3. Która linia w zakładzie Północ używa P7?
4. Jaka pompa jest stosowana w L2?
5. Dlaczego L3 nie należy do zmiany dotyczącej P7?
6. Które zakłady zależą od tego samego typu pompy?
7. Jakie dowody są powiązane z P7?
8. Jaka relacja istnieje między Demo Nord a zakładem Zachód?
9. Dla jakich relacji brakuje dowodu na poddostawcę?
10. Do jakich linii dział zakupów powinien się zwrócić w razie awarii P7?

## Kiedy powinieneś zmienić

Do obliczenia wartości zlecenia użyj agenta tabelarycznego. Do zasad lub odpowiedzialności otwórz Wiki.

[Standard](standard.md) · [Thorough](thorough.md) · [Pytania do wiki](wiki-questioner.md) · [Analityk danych DocBits](docbits-data-analyst.md)

## Praca zespołowa

Do powtarzalnych kontroli możesz skonfigurować własnego agenta z wymaganymi uprawnieniami dostępu do odczytu. Najpierw przetestuj zadanie na czacie. Późniejszą automatyzację ogranicz do wewnętrznego szkicu i sprawdzaj przebieg przed każdym regularnym użyciem.

### Polecenie dla własnego agenta

```text
Ustal dla każdego zgłoszenia dostawcy dotknięte produkty, zakłady i linie. Podaj źródło dla każdego powiązania. Oznacz powiązania pośrednie i brakujące dowody dla kierownika zakładu.
```

[Współpraca wielu agentów](../multi-agent.md) · [Konfigurowanie własnych agentów](../agents.md) · [Automatyzacje](../automations.md) · [Baza wiedzy i wyszukiwanie](../knowledge-bases-and-search.md)

[Powrót do wyboru](../choose-the-right-agent.md)
