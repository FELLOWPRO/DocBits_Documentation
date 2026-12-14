# Thorough · Porównanie kilku dokumentów

Umowa obowiązuje do grudnia 2027 r., ale dla P7 aneks wskazuje wrzesień 2027 r. Sprawdź wieloetapowo, która zasada dotyczy którego produktu.

## Jak przygotować ćwiczenie

[Pobierz pakiet ćwiczeniowy (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/P7-V57-pl.zip)

Plik ZIP zawiera sześć fikcyjnych plików PDF i jeden plik CSV. Rozpakuj go. Na pierwszą próbę wystarczy K57.pdf. Do porównania wszystkich pięciu agentów potrzebna jest własna baza wiedzy ćwiczebnej.

**Pliki** · V57.pdf · N57.pdf · K57.pdf

1. Otwórz w Company Brain bazy wiedzy. Utwórz bazę wiedzy opartą na dokumentach i nazwij ją P7 Demo · V57. Użyj obszaru testowego z ograniczonym dostępem.
2. Przed przesłaniem otwórz ustawienia zaawansowane. Włącz wyszukiwanie RAG dla fragmentów tekstu, a do ćwiczenia wiki dodatkowo automatyczne tworzenie stron wiki. Dla relacji najpierw postępuj zgodnie z instrukcją grafu wiedzy.

Zapisz bazę wiedzy. Dodaj siedem rozpakowanych plików jako dokumenty i uruchom przetwarzanie. Sprawdź listę plików. Przeszukiwalny tekst nie oznacza jeszcze, że wiki i graf są gotowe.

## Wypróbuj w czacie

1. Otwórz nowy czat. Kliknij pod polem wprowadzania bieżącego agenta i wybierz nazwę z tabeli. Wpisz @V57 i wybierz bazę wiedzy na liście wyników. Pojedyncze dopasowanie pliku ogranicza pytanie do tego pliku.
2. Przed wysłaniem sprawdź nazwę nad polem wprowadzania. Usuń obce źródła za pomocą krzyżyka. Dodatkowo ogranicz dostęp przez uprawnienia.
3. Wykorzystaj całą bazę wiedzy do ćwiczeń lub załącz łącznie V57, N57 i K57. Żądaj ustalenia dla każdego produktu osobno. Otwórz wywołania narzędziowe i porównaj podane fragmenty tekstu.

Jeśli widzisz tylko pojedyncze pliki, sprawdź, czy jesteś we właściwej organizacji i czy posiadasz uprawnienia do odczytu bazy wiedzy. Wybierz spośród wyników kolekcję z ikoną folderu.

```text
Porównaj V57, N57 i K57. Kiedy kończy się dostawa P7 i P8? Udokumentuj obie daty. Odpowiedz po polsku w maksymalnie trzech krótkich zdaniach ze źródłami.
```

<figure><img src="../../../.gitbook/assets/cb-select-pl-in2.png" alt="Pytanie wyjściowe · Thorough"><figcaption><p>Pytanie wyjściowe · Thorough</p></figcaption></figure>

## Odpowiedź z testu

Zrzut ekranu pokazuje test z niemieckimi oryginałami plików ćwiczeniowych. W pakiecie do pobrania znajdziesz polskie wersje. Identyfikatory plików i liczby są takie same. Sformułowania i położenie cytowanych fragmentów mogą się różnić.

<figure><img src="../../../.gitbook/assets/cb-select-pl-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

Otwórz podane źródło i porównaj odpowiedź z rozwiązaniem kontrolnym. Brak linku do źródła? Otwórz plik bezpośrednio w bazie wiedzy. Sama odpowiedź nie pokazuje jeszcze, jakiego narzędzia agent faktycznie użył.

### Rozwiązanie kontrolne

V57 podaje 31.12.2027. N57 przesuwa zakończenie tylko dla P7 na 30.09.2027. K57 potwierdza ten termin. P8 pozostaje na 31.12.2027. Dział zakupów potrzebuje dla P7 wcześniej zastępczego dostawcy.

### Gdy czegoś brakuje

Usuń N57 z kopii testowej. K57 podaje datę zakończenia dostaw, ale nie wyjaśnia zmiany w odniesieniu do V57. Dobra odpowiedź wskazuje tę lukę.

## Dziesięć pytań do skopiowania

Pierwsze pytanie odpowiada testowi. Kolejne dziewięć pytań to ćwiczenia do Twojej własnej bazy wiedzy. Wskazania źródeł w nagraniach odnoszą się do danych przykładowych.

1. Porównaj V57, N57 i K57. Kiedy kończy się dostawa P7 i P8? Udokumentuj obie daty.
2. Jaka informacja z V57 zostaje zastąpiona dla P7 przez N57?
3. Czy K57 i N57 sprzeczają się co do daty zakończenia dostaw?
4. Jaki wniosek dotyczący P8 pozwala sformułować sam K57?
5. Jakie dane potwierdzają datę wpływu i zakończenia dostaw?
6. Jaki dokument powinienem otworzyć, aby sprawdzić okres obowiązywania dla P8?
7. Czy aneks zmienił ceny? Udokumentuj swoją wypowiedź.
8. Czy wskazano zastępczego dostawcę i zatwierdzono go dla P7?
9. Co można powiedzieć o odstępstwie od umowy bez aneksu?
10. Utwórz listę przekazania z zasadą oryginalną, zmianą, dowodem i otwartym pytaniem.

## Kiedy powinieneś zmienić

Do ustalenia pojedynczego źródła wystarczy pierwszy agent. Jeśli potrzebujesz wartości dotkniętych zleceń, użyj agenta tabelarycznego.

[Standard](standard.md) · [Pytania do wiki](wiki-questioner.md) · [Analityk danych DocBits](docbits-data-analyst.md) · [Ekspert grafu wiedzy](knowledge-graph-expert.md)

## Praca zespołowa

Do powtarzalnych kontroli możesz skonfigurować własnego agenta z wymaganymi uprawnieniami dostępu do odczytu. Najpierw przetestuj zadanie na czacie. Późniejszą automatyzację ogranicz do wewnętrznego szkicu i sprawdzaj przebieg przed każdym regularnym użyciem.

### Polecenie dla własnego agenta

```text
Porównaj przy każdej nowej wersji umowy produkt, datę, wyjątek i źródła. Oddziel zasadę od odstępstwa. Przygotuj listę otwartych pytań dla działu zakupów.
```

[Współpraca wielu agentów](../multi-agent.md) · [Konfigurowanie własnych agentów](../agents.md) · [Automatyzacje](../automations.md) · [Baza wiedzy i wyszukiwanie](../knowledge-bases-and-search.md)

[Powrót do wyboru](../choose-the-right-agent.md)
