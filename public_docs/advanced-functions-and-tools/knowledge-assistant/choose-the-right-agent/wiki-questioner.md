# Pytania do wiki · Zrozumienie przebiegu procesu

Nowa koleżanka przejmuje dział zakupów. Nie zna jeszcze nazw plików i chce zrozumieć, kto przygotowuje zmianę, a kto ją potwierdza.

## Jak przygotować ćwiczenie

[Pobierz pakiet ćwiczeniowy (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/P7-V57-pl.zip)

Plik ZIP zawiera sześć fikcyjnych plików PDF i jeden plik CSV. Rozpakuj go. Na pierwszą próbę wystarczy K57.pdf. Do porównania wszystkich pięciu agentów potrzebna jest własna baza wiedzy ćwiczebnej.

**Pliki** · W57.pdf

1. Otwórz w Company Brain bazy wiedzy. Utwórz bazę wiedzy opartą na dokumentach i nazwij ją P7 Demo · V57. Użyj obszaru testowego z ograniczonym dostępem.
2. Przed przesłaniem otwórz ustawienia zaawansowane. Włącz wyszukiwanie RAG dla fragmentów tekstu, a do ćwiczenia wiki dodatkowo automatyczne tworzenie stron wiki. Dla relacji najpierw postępuj zgodnie z instrukcją grafu wiedzy.

<figure><img src="../../../.gitbook/assets/cb-select-pl-index.png" alt="Baza wiedzy i wyszukiwanie"><figcaption><p>Baza wiedzy i wyszukiwanie</p></figcaption></figure>

Zapisz bazę wiedzy. Dodaj siedem rozpakowanych plików jako dokumenty i uruchom przetwarzanie. Sprawdź listę plików. Przeszukiwalny tekst nie oznacza jeszcze, że wiki i graf są gotowe.

## Wypróbuj w czacie

1. Otwórz nowy czat. Kliknij pod polem wprowadzania bieżącego agenta i wybierz nazwę z tabeli. Wpisz @V57 i wybierz bazę wiedzy na liście wyników. Pojedyncze dopasowanie pliku ogranicza pytanie do tego pliku.
2. Przed wysłaniem sprawdź nazwę nad polem wprowadzania. Usuń obce źródła za pomocą krzyżyka. Dodatkowo ogranicz dostęp przez uprawnienia.
3. Otwórz zakładkę Wiki w bazie wiedzy. Poczekaj na wygenerowane strony. Rozpocznij na czacie od pytania procesowego. Podążaj za linkiem tematycznym aż do instrukcji stanowiskowej W57.

**Pytania do wiki** ↔ Wiki-Fragen

Jeśli widzisz tylko pojedyncze pliki, sprawdź, czy jesteś we właściwej organizacji i czy posiadasz uprawnienia do odczytu bazy wiedzy. Wybierz spośród wyników kolekcję z ikoną folderu.

```text
Jak wygląda zmiana dostawcy dla P7? Wskaż odpowiedzialne osoby i podaj odnośniki do stron wiki. Odpowiedz po polsku w maksymalnie trzech krótkich zdaniach ze źródłami.
```

<figure><img src="../../../.gitbook/assets/cb-select-pl-in3.png" alt="Pytanie wyjściowe · Pytania do wiki"><figcaption><p>Pytanie wyjściowe · Pytania do wiki</p></figcaption></figure>

## Odpowiedź z testu

Zrzut ekranu pokazuje test z niemieckimi oryginałami plików ćwiczeniowych. W pakiecie do pobrania znajdziesz polskie wersje. Identyfikatory plików i liczby są takie same. Sformułowania i położenie cytowanych fragmentów mogą się różnić.

<figure><img src="../../../.gitbook/assets/cb-select-pl-out3.png" alt="Pytania do wiki · W57.pdf"><figcaption><p>Pytania do wiki · W57.pdf</p></figcaption></figure>

Otwórz podane źródło i porównaj odpowiedź z rozwiązaniem kontrolnym. Brak linku do źródła? Otwórz plik bezpośrednio w bazie wiedzy. Sama odpowiedź nie pokazuje jeszcze, jakiego narzędzia agent faktycznie użył.

### Rozwiązanie kontrolne

Dział zakupów rejestruje wypowiedzenie i ustala zakłady. Dział kontroli jakości weryfikuje Z17 i Z18. Brakuje-li daty, występuje o nią na piśmie. Dopiero po weryfikacji kierownik zakładu potwierdza zmianę.

### Gdy czegoś brakuje

Sprawdź bez W57, czy odpowiedzialność za potwierdzenie pozostaje otwarta. Brakuje-li stron Wiki, sprawdź indeksowanie, automatyczne tworzenie i status przetwarzania. Dla dokładnego cytatu przeczytaj W57 w oryginale.

## Dziesięć pytań do skopiowania

Pierwsze pytanie odpowiada testowi. Kolejne dziewięć pytań to ćwiczenia do Twojej własnej bazy wiedzy. Wskazania źródeł w nagraniach odnoszą się do danych przykładowych.

1. Jak wygląda zmiana dostawcy dla P7? Wskaż odpowiedzialne osoby i podaj odnośniki do stron wiki.
2. Jakie kroki podejmuje dział zakupów po otrzymaniu wypowiedzenia?
3. Jakie dowody weryfikuje dział kontroli jakości?
4. Kto potwierdza zmianę dostawcy?
5. Jak zespół postępuje przy braku daty?
6. Dlaczego szkic nie wystarcza do zmiany dostawcy?
7. Gdzie znajdę oryginalną instrukcję stanowiskową dotyczącą przekazania?
8. Jakie artykuły powinna najpierw przeczytać nowa koleżanka?
9. Co zastępstwo powinno wiedzieć o P7 i P8?
10. Które punkty wdrożenia pozostają w wiki jeszcze otwarte?

## Kiedy powinieneś zmienić

Wykorzystaj wyszukiwanie dokumentów dla dokładnego brzmienia. Jeśli chcesz wiedzieć, która linia produkcyjna w zakładzie jest dotknięta, sprawdź relacje w grafie wiedzy.

[Standard](standard.md) · [Thorough](thorough.md) · [Analityk danych DocBits](docbits-data-analyst.md) · [Ekspert grafu wiedzy](knowledge-graph-expert.md)

## Praca zespołowa

Do powtarzalnych kontroli możesz skonfigurować własnego agenta z wymaganymi uprawnieniami dostępu do odczytu. Najpierw przetestuj zadanie na czacie. Późniejszą automatyzację ogranicz do wewnętrznego szkicu i sprawdzaj przebieg przed każdym regularnym użyciem.

### Polecenie dla własnego agenta

```text
Utwórz z udostępnionych stron Wiki listę kontrolną dla zastępstwa. Podaj zadanie, odpowiedzialną rolę i źródło oryginalne. Oznacz brakujące dowody i przestarzałe instrukcje.
```

[Współpraca wielu agentów](../multi-agent.md) · [Konfigurowanie własnych agentów](../agents.md) · [Automatyzacje](../automations.md) · [Baza wiedzy i wyszukiwanie](../knowledge-bases-and-search.md)

[Powrót do wyboru](../choose-the-right-agent.md)
