# Standard · Znalezienie daty

Rozmawiasz telefonicznie z zakładem produkcyjnym i potrzebujesz daty zakończenia dostaw dla P7. Wystarczy jedno precyzyjne pytanie o pojedynczą wartość.

## Jak przygotować ćwiczenie

[Pobierz pakiet ćwiczeniowy (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/P7-V57-pl.zip)

Plik ZIP zawiera sześć fikcyjnych plików PDF i jeden plik CSV. Rozpakuj go. Na pierwszą próbę wystarczy K57.pdf. Do porównania wszystkich pięciu agentów potrzebna jest własna baza wiedzy ćwiczebnej.

**Pliki** · K57.pdf

1. Otwórz w Company Brain bazy wiedzy. Utwórz bazę wiedzy opartą na dokumentach i nazwij ją P7 Demo · V57. Użyj obszaru testowego z ograniczonym dostępem.
2. Przed przesłaniem otwórz ustawienia zaawansowane. Włącz wyszukiwanie RAG dla fragmentów tekstu, a do ćwiczenia wiki dodatkowo automatyczne tworzenie stron wiki. Dla relacji najpierw postępuj zgodnie z instrukcją grafu wiedzy.

Zapisz bazę wiedzy. Dodaj siedem rozpakowanych plików jako dokumenty i uruchom przetwarzanie. Sprawdź listę plików. Przeszukiwalny tekst nie oznacza jeszcze, że wiki i graf są gotowe.

## Wypróbuj w czacie

1. Otwórz nowy czat. Kliknij pod polem wprowadzania bieżącego agenta i wybierz nazwę z tabeli. Wpisz @V57 i wybierz bazę wiedzy na liście wyników. Pojedyncze dopasowanie pliku ogranicza pytanie do tego pliku.
2. Przed wysłaniem sprawdź nazwę nad polem wprowadzania. Usuń obce źródła za pomocą krzyżyka. Dodatkowo ogranicz dostęp przez uprawnienia.
3. Otwórz K57.pdf za pomocą spinacza lub wybierz bazę wiedzy do ćwiczeń. Zadaj pytanie z identyfikatorem pisma. Otwórz odsyłacz źródła obok daty.

Jeśli widzisz tylko pojedyncze pliki, sprawdź, czy jesteś we właściwej organizacji i czy posiadasz uprawnienia do odczytu bazy wiedzy. Wybierz spośród wyników kolekcję z ikoną folderu.

```text
Na jaką datę kończy się dostawa P7 zgodnie z K57? Podaj źródło. Odpowiedz po polsku w maksymalnie trzech krótkich zdaniach ze źródłami.
```

<figure><img src="../../../.gitbook/assets/cb-select-pl-in1.png" alt="Pytanie wyjściowe · Standard"><figcaption><p>Pytanie wyjściowe · Standard</p></figcaption></figure>

## Odpowiedź z testu

Zrzut ekranu pokazuje test z niemieckimi oryginałami plików ćwiczeniowych. W pakiecie do pobrania znajdziesz polskie wersje. Identyfikatory plików i liczby są takie same. Sformułowania i położenie cytowanych fragmentów mogą się różnić.

<figure><img src="../../../.gitbook/assets/cb-select-pl-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

Otwórz podane źródło i porównaj odpowiedź z rozwiązaniem kontrolnym. Brak linku do źródła? Otwórz plik bezpośrednio w bazie wiedzy. Sama odpowiedź nie pokazuje jeszcze, jakiego narzędzia agent faktycznie użył.

### Rozwiązanie kontrolne

K57 potwierdza zakończenie dostaw dla P7 na 30.09.2027. 15.06.2027 to data wpływu pisma. To źródło nie mówi nic o P8.

### Gdy czegoś brakuje

Pomiń K57 i zapytaj o datę wpływu pisma. W umowie znajduje się tylko zasada dotycząca dokumentowania. Nie myl okresu obowiązywania umowy z datą wpływu wypowiedzenia.

## Dziesięć pytań do skopiowania

Pierwsze pytanie odpowiada testowi. Kolejne dziewięć pytań to ćwiczenia do Twojej własnej bazy wiedzy. Wskazania źródeł w nagraniach odnoszą się do danych przykładowych.

1. Na jaką datę kończy się dostawa P7 zgodnie z K57? Podaj źródło.
2. Kiedy wpłynął dokument K57?
3. Kto wysłał wypowiedzenie?
4. Jaka pompa jest wymieniona w K57?
5. Czy zgodnie z K57 potwierdzono już zastępczego dostawcę?
6. Kiedy kończy się okres obowiązywania w oryginalnej umowie V57?
7. Jaki jest okres wypowiedzenia w V57?
8. Jakie produkty wymienia V57?
9. Kto zgodnie z V57 dokumentuje wpływy?
10. Jak nazywa się certyfikat kontroli dla P7 zgodnie z W57?

## Kiedy powinieneś zmienić

Gdy w grę wchodzą dwie daty, porównaj oryginalną umowę z aneksem za pomocą drugiego agenta.

[Thorough](thorough.md) · [Pytania do wiki](wiki-questioner.md) · [Analityk danych DocBits](docbits-data-analyst.md) · [Ekspert grafu wiedzy](knowledge-graph-expert.md)

## Praca zespołowa

Do powtarzalnych kontroli możesz skonfigurować własnego agenta z wymaganymi uprawnieniami dostępu do odczytu. Najpierw przetestuj zadanie na czacie. Późniejszą automatyzację ogranicz do wewnętrznego szkicu i sprawdzaj przebieg przed każdym regularnym użyciem.

### Polecenie dla własnego agenta

```text
Dla każdego nowego wypowiedzenia zapisz datę wpływu, dotknięty produkt, datę zakończenia dostaw i miejsce źródła. Oznacz nieznane dane i przekaż działowi zakupów do weryfikacji.
```

[Współpraca wielu agentów](../multi-agent.md) · [Konfigurowanie własnych agentów](../agents.md) · [Automatyzacje](../automations.md) · [Baza wiedzy i wyszukiwanie](../knowledge-bases-and-search.md)

[Powrót do wyboru](../choose-the-right-agent.md)
