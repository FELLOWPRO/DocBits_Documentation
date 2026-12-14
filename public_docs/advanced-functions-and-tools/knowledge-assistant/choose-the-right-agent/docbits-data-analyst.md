# Analityk danych DocBits · Obliczenia na tabelach

Dział zakupów potrzebuje kwoty dla dotkniętych zamówień. Wiersze dla P8 i anulowane zlecenia zniekształciłyby sumę.

## Jak przygotować ćwiczenie

[Pobierz pakiet ćwiczeniowy (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/P7-V57-pl.zip)

Plik ZIP zawiera sześć fikcyjnych plików PDF i jeden plik CSV. Rozpakuj go. Na pierwszą próbę wystarczy K57.pdf. Do porównania wszystkich pięciu agentów potrzebna jest własna baza wiedzy ćwiczebnej.

**Pliki** · B57.csv · B57.pdf

1. Otwórz w Company Brain bazy wiedzy. Utwórz bazę wiedzy opartą na dokumentach i nazwij ją P7 Demo · V57. Użyj obszaru testowego z ograniczonym dostępem.
2. Przed przesłaniem otwórz ustawienia zaawansowane. Włącz wyszukiwanie RAG dla fragmentów tekstu, a do ćwiczenia wiki dodatkowo automatyczne tworzenie stron wiki. Dla relacji najpierw postępuj zgodnie z instrukcją grafu wiedzy.

Zapisz bazę wiedzy. Dodaj siedem rozpakowanych plików jako dokumenty i uruchom przetwarzanie. Sprawdź listę plików. Przeszukiwalny tekst nie oznacza jeszcze, że wiki i graf są gotowe.

## Wypróbuj w czacie

1. Otwórz nowy czat. Kliknij pod polem wprowadzania bieżącego agenta i wybierz nazwę z tabeli. Wpisz @V57 i wybierz bazę wiedzy na liście wyników. Pojedyncze dopasowanie pliku ogranicza pytanie do tego pliku.
2. Przed wysłaniem sprawdź nazwę nad polem wprowadzania. Usuń obce źródła za pomocą krzyżyka. Dodatkowo ogranicz dostęp przez uprawnienia.
3. Wybierz bazę wiedzy z B57.csv. Przeczytaj regułę obliczeniową w B57.pdf. Zapytaj o produkt, status, ilość i cenę jednostkową. Podaj użyte wiersze i porównaj sumę z tabelą oryginalną.

**Analityk danych DocBits** ↔ DocBits Datenanalyst

Jeśli widzisz tylko pojedyncze pliki, sprawdź, czy jesteś we właściwej organizacji i czy posiadasz uprawnienia do odczytu bazy wiedzy. Wybierz spośród wyników kolekcję z ikoną folderu.

```text
W B57.csv wybierz tylko potwierdzone zamówienia na P7. Pomiń pozostałe produkty i anulowane zamówienia. Podaj numery wybranych zamówień i oblicz dla nich wartość netto według zakładów oraz łącznie (ilość × cena jednostkowa). Odpowiedz po polsku w maksymalnie trzech krótkich zdaniach ze źródłami.
```

<figure><img src="../../../.gitbook/assets/cb-select-pl-in4.png" alt="Pytanie wyjściowe · Analityk danych DocBits"><figcaption><p>Pytanie wyjściowe · Analityk danych DocBits</p></figcaption></figure>

## Odpowiedź z testu

Zrzut ekranu pokazuje test z niemieckimi oryginałami plików ćwiczeniowych. W pakiecie do pobrania znajdziesz polskie wersje. Identyfikatory plików i liczby są takie same. Sformułowania i położenie cytowanych fragmentów mogą się różnić.

<figure><img src="../../../.gitbook/assets/cb-select-pl-out4.png" alt="Analityk danych DocBits · B57.csv · B57.pdf"><figcaption><p>Analityk danych DocBits · B57.csv · B57.pdf</p></figcaption></figure>

Otwórz podane źródło i porównaj odpowiedź z rozwiązaniem kontrolnym. Brak linku do źródła? Otwórz plik bezpośrednio w bazie wiedzy. Sama odpowiedź nie pokazuje jeszcze, jakiego narzędzia agent faktycznie użył.

### Rozwiązanie kontrolne

Dla P7 B01 i B02 w zakładzie Północ dają razem 1900 EUR. B03 w zakładzie Południe daje 1200 EUR. Potwierdzona wartość netto wynosi 3100 EUR. B04 jest anulowane, a B05 należy do P8. Kwota jest wartością zamówienia, nie prognozą dodatkowych kosztów.

Plik CSV nie podaje waluty. Dokument B57.pdf potwierdza, że ceny jednostkowe są w euro.

Do wartości netto dotyczącej sprawy wliczają się wyłącznie potwierdzone zamówienia na P7. Kolumna Ilość zawiera sztuki. Cena jednostkowa jest podana w EUR. Wiersze anulowane nie są wliczane.

| Zamówienie | Zakład | Produkt | Status | Ilość | Cena jednostkowa (EUR) |
| --- | --- | --- | --- | --- | --- |
| B01 | Północ | P7 | Potwierdzone | 10 | 120 |
| B02 | Północ | P7 | Potwierdzone | 5 | 140 |
| B03 | Południe | P7 | Potwierdzone | 8 | 150 |
| B04 | Północ | P7 | Anulowane | 3 | 120 |
| B05 | Zachód | P8 | Potwierdzone | 2 | 200 |

**B01 + B02 + B03** · 10 × 120 + 5 × 140 + 8 × 150 = **3100 EUR**

### Gdy czegoś brakuje

Widzisz zakład Zachód lub sumę 3500? Sprawdź wiersz B05. Zamówienie o wartości 400 dotyczy P8. Poproś o numery uwzględnionych wierszy i sprawdź produkt oraz status w każdym z nich. Jeśli tabela nie zostanie znaleziona, sprawdź import pliku CSV lub Excel oraz nazwy kolumn. B57.pdf samo w sobie nie zawiera kwot. W razie rozbieżności sprawdź status, produkt i format liczb.

## Dziesięć pytań do skopiowania

Pierwsze pytanie odpowiada testowi. Kolejne dziewięć pytań to ćwiczenia do Twojej własnej bazy wiedzy. Wskazania źródeł w nagraniach odnoszą się do danych przykładowych.

1. W B57.csv wybierz tylko potwierdzone zamówienia na P7. Pomiń pozostałe produkty i anulowane zamówienia. Podaj numery wybranych zamówień i oblicz dla nich wartość netto według zakładów oraz łącznie (ilość × cena jednostkowa).
2. Ile potwierdzonych zamówień na P7 zawiera tabela?
3. Ile sztuk P7 jest potwierdzonych dla każdego zakładu?
4. Jaka jest wartość anulowanego zamówienia?
5. Które wiersze wykorzystałeś do obliczenia potwierdzonej wartości P7?
6. Jaka jest potwierdzona wartość netto P8?
7. Jaka jest różnica między potwierdzonymi wartościami P7 i P8?
8. Jaki udział w potwierdzonej wartości P7 przypada na zakład Południe?
9. Jaki byłby wynik dla P7, gdyby błędnie uwzględnić anulowane zamówienie?
10. Czy sumy zakładów zgadzają się z łączną wartością wszystkich potwierdzonych zamówień?

## Kiedy powinieneś zmienić

Jeśli chcesz wiedzieć, czy zamówienie jest objęte aneksem, przejdź do porównania umów. Do powiązania zamówienia z linią potrzebny jest dodatkowy dowód użycia.

[Standard](standard.md) · [Thorough](thorough.md) · [Pytania do wiki](wiki-questioner.md) · [Ekspert grafu wiedzy](knowledge-graph-expert.md)

## Praca zespołowa

Do powtarzalnych kontroli możesz skonfigurować własnego agenta z wymaganymi uprawnieniami dostępu do odczytu. Najpierw przetestuj zadanie na czacie. Późniejszą automatyzację ogranicz do wewnętrznego szkicu i sprawdzaj przebieg przed każdym regularnym użyciem.

### Polecenie dla własnego agenta

```text
Oblicz dla każdej nowej listy zamówień potwierdzone wartości netto według produktu i zakładu. Podaj filtry, użyte wiersze i sumę kontrolną. Niekompletne wiersze przekaż do weryfikacji.
```

[Współpraca wielu agentów](../multi-agent.md) · [Konfigurowanie własnych agentów](../agents.md) · [Automatyzacje](../automations.md) · [Baza wiedzy i wyszukiwanie](../knowledge-bases-and-search.md)

[Powrót do wyboru](../choose-the-right-agent.md)
