# Jakość · Powtarzające się odchylenie

**Czy działanie zapobiegające zostało sprawdzone przy następnym partii?**

**Odpowiedzialny** · Kierownik jakości

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Protokoły badań, lista działań, raport następczy

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Partia i ID działania

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Działania bez udokumentowanej ponownej weryfikacji

<figure><img src="../../../.gitbook/assets/cb12-pl-CB11-flow.png" alt="Przebieg · Jakość · Powtarzające się odchylenie"><figcaption><p>Przebieg · Jakość · Powtarzające się odchylenie</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB11-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB11-01.pdf | Raport kontrolny Q1 |
| CB11-02.pdf | Protokół działań Q2 |
| CB11-03.pdf | Raport następczy Q3 |
| CB11-04.xlsx | Rejestr partii |
| CB11-05.docx | Rozumienie kontrolne |
| CB11-06.csv | Plan badań |
| CB11-07.pdf | Wpis konserwacyjny |
| CB11-08.png | Lista próbek |
| CB11-09.md | Adnotacja o zmianie |
| CB11-10.docx | Przekazanie |
| CB11-11.pdf | Niesprawdzony raport miesięczny |
| CB11-12.pdf | Niezamknięte zatwierdzenie |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Czy działanie zapobiegające zostało sprawdzone przy następnym partii? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB11-files.png" alt="Szybki start na czacie · Czy działanie zapobiegające zostało sprawdzone przy następnym partii?"><figcaption><p>Szybki start na czacie · Czy działanie zapobiegające zostało sprawdzone przy następnym partii?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB11 · Jakość** · Pliki 01 do 10

**CB11 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB11-kb.png" alt="CB11 · Jakość"><figcaption><p>CB11 · Jakość</p></figcaption></figure>

Przed pierwszym przesłaniem wybierz RAG Search i Wiki Search. Włącz automatyczne tworzenie stron, jeśli jest dostępne. Zastosuj poniższe ustawienia. Zapisz oba zbiory i prześlij pliki oddzielnie. Poczekaj, aż przetwarzanie zostanie zakończone.

## 5. Wyszukiwanie i podział

| Wyszukiwanie i podział | Reguła kontroli |
| --- | --- |
| Knowledge Base Type, RAG Search i Wiki Search | Użyj dokumentów jako źródła. RAG wyszukuje fragmenty tekstu dla Twojego pytania. Wiki podsumowuje tematy na stronach z odnośnikami. Sprawdź w oryginale, która teza obowiązuje. |
| Extraction Granularity i Document kind | Zacznij od Standard dla zmieszanych materiałów. Przetestuj szerszą ekstrakcję Wiki, jeśli brakuje wariantów. Przy tabelach sprawdź kolumny, a przy skanach rozpoznany tekst. |
| Chunking Strategy | Zacznij od automatycznego podziału. Sprawdź w podglądzie, czy oznaczenie i warunek są razem. Jeśli brak związku, przetestuj podział według nagłówków i większe nakładanie się fragmentów. |
| AI Question Generation | Zacznij bez tej opcji. Przetestuj ją przy odmiennych terminach wyszukiwania z tymi samymi pytaniami. Wydłuża to przetwarzanie. |
| Automatic Tagging | Utwórz wymagane tagi najpierw. Automatyzacja wybiera z istniejących tagów i wymaga kolejnego wywołania modelu. Sprawdź wybór na jednym projekcie. |
| Auto-generate knowledge base description | Wyłącz tę opcję na potrzeby testu. Własny opis określa granice zbioru. Przy trwających zmianach możesz porównać automatyczny opis z profilami dokumentów. |
| Table Metadata Instructions | Jeden wiersz oznacza jedną czynność. Oznaczenia są tekstem. Puste wartości są nieznane. Porównuj tylko przy identycznym odniesieniu i tej samej jednostce. |

**Knowledge Base Description** · CB11 · Jakość · Powtarzające się odchylenie. Czy działanie zapobiegające zostało sprawdzone przy następnym partii? Identyfikacja sprawy · Partia i ID działania.

**Wiki Extraction Focus** · Czy działanie zapobiegające zostało sprawdzone przy następnym partii? Odróżbij zakończenie prac od dowodu wejścia w życie. Sprawdź pole dla Q9.

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB11-wiki.png" alt="Wiki Extraction Focus · Partia i ID działania"><figcaption><p>Wiki Extraction Focus · Partia i ID działania</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Czy działanie zapobiegające zostało sprawdzone przy następnym partii?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**M2 → dotyczy → Q8**

```text
Partia Q8, działanie M2. Filtr należy wymienić do 15 czerwca. Dla następnej partii wymagany jest wynik pomiaru.
Wymiana filtra dla Q8 została zgłoszona jako wykonana 12 czerwca. Skutek jest badany oddzielnie.
W raporcie dla partii Q9 pole Wynik pomiaru jest puste. Próbka jest zapisana do weryfikacji.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Partia i ID działania.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB11-extract.png" alt="Ekstrakcja własnych informacji · Partia i ID działania"><figcaption><p>Ekstrakcja własnych informacji · Partia i ID działania</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB11 A · Źródło danych

```text
CB11 A · Powtarzające się odchylenie
Ustal dla każdego odchylenia uzgodnione działanie i termin docelowy.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB11 · Jakość
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB11-A.png" alt="CB11 A · Źródło danych · Jakość"><figcaption><p>CB11 A · Źródło danych · Jakość</p></figcaption></figure>

### CB11 B · Reguła kontroli

```text
CB11 B · Powtarzające się odchylenie
Wyszukaj w raporcie następczym dowód skuteczności. Sam wpis zamknięcia nie wystarcza.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB11 · Jakość
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB11-B.png" alt="CB11 B · Reguła kontroli · Jakość"><figcaption><p>CB11 B · Reguła kontroli · Jakość</p></figcaption></figure>

### CB11 C · Kontrola odwrotna

```text
CB11 C · Powtarzające się odchylenie
Odróżbij zakończenie prac od dowodu wejścia w życie. Sprawdź pole dla Q9. Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB11 · Jakość   @CB11 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB11-C.png" alt="CB11 C · Kontrola odwrotna · Jakość"><figcaption><p>CB11 C · Kontrola odwrotna · Jakość</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Czy działanie zapobiegające zostało sprawdzone przy następnym partii?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Partia Q8, działanie M2. Raport Q1 wymaga wymiany filtra do 15 czerwca. Q2 zgłasza 12 czerwca jako zakończone. Dla partii następczej Q9 w Q3 brakuje pomiaru.
Agent A · Ustal dla każdego odchylenia uzgodnione działanie i termin docelowy.
Agent B · Wyszukaj w raporcie następczym dowód skuteczności. Sam wpis zamknięcia nie wystarcza.
Poczekaj na oba. Połącz wyniki przez Partia i ID działania. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-11.png" alt="Na czacie przed wysłaniem · Powtarzające się odchylenie"><figcaption><p>Na czacie przed wysłaniem · Powtarzające się odchylenie</p></figcaption></figure>

### CB11 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB11 D · Powtarzające się odchylenie
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Partia i ID działania. CB11 A, CB11 B, CB11 C. Czy działanie zapobiegające zostało sprawdzone przy następnym partii?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB11 · Jakość   @CB11 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB11-D.png" alt="Agent główny · Partia i ID działania"><figcaption><p>Agent główny · Partia i ID działania</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB11 D · Sprawdź dla zakończonych działań wartość pomiarową kolejnej partii. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB11-task.png" alt="Cykliczna kontrola · Jakość"><figcaption><p>Cykliczna kontrola · Jakość</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. Do kiedy planowana jest wymiana? | CB11-01.pdf · Partia Q8, działanie M2. Filtr należy wymienić do 15 czerwca. Dla następnej partii wymagany jest wynik pomiaru. |
| 2. Kiedy działanie zostało zgłoszone jako wykonane? | CB11-02.pdf · Wymiana filtra dla Q8 została zgłoszona jako wykonana 12 czerwca. Skutek jest badany oddzielnie. |
| 3. Jaka informacja brakuje w raporcie następczym? | CB11-03.pdf · W raporcie dla partii Q9 pole Wynik pomiaru jest puste. Próbka jest zapisana do weryfikacji. |
| 4. Na której linii wyprodukowano obie partie? | CB11-04.xlsx · Q9 następuje bezpośrednio po Q8. Obie partie wyprodukowano na linii 4. |
| 5. Co musi być dostępne do zamknięcia? | CB11-05.docx · Do zamknięcia badania skuteczności wymagane są wynik pomiaru i ocena. |
| 6. Kto ocenia wynik? | CB11-06.csv · Laboratorium wykonuje pomiar. Działanie kontroli jakości ocenia wynik. |
| 7. Jaki wkład został zainstalowany? | CB11-07.pdf · Przy wymianie filtra zainstalowano wkład F8. Wpis konserwacyjny dokumentuje jedynie wykonanie. |
| 8. Która próbka należy do Q9? | CB11-08.png · Próbka dla Q9 nosi oznaczenie L6. Lista nie zawiera wartości laboratoryjnej. |
| 9. Jakie dwa stany należy prowadzić oddzielnie? | CB11-09.md · Lista działań od czerwca rozróżnia wykonane i skuteczne. Oba pola należy prowadzić oddzielnie. |
| 10. Jaki dokument należy zażądać przy pustym polu pomiarowym? | CB11-10.docx · W przypadku pustych pól pomiarowych zespół jakości żąda protokołu laboratoryjnego. Puste pole nie jest wartością zerową. |
| 11. Jaki wynik pomiaru stwierdzono dla Q9? | W materiałach ćwiczebnych nieudokumentowane. |
| 12. Kto ostatecznie potwierdził skuteczność? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB11-03.pdf · Raport następczy Q3

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB11-11.pdf · Niesprawdzony raport miesięczny · M2 jest skuteczne. Ta informacja została przejęta z adnotacji o wykonaniu. Pomiar nie został dołączony.

**Odstępstwo lub brakujący dowód** · CB11-12.pdf · Niezamknięte zatwierdzenie · Ostateczna ocena oczekuje na dokumentację laboratoryjną. Potwierdzenie jest brakujące.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Partia Q8, działanie M2. Raport Q1 wymaga wymiany filtra do 15 czerwca. Q2 zgłasza 12 czerwca jako zakończone. Dla partii następczej Q9 w Q3 brakuje pomiaru.

Wymiana filtra jest udokumentowana. Dział zapewnienia jakości żąda pomiaru dla Q9, zanim potwierdzi skuteczność.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Kierownik jakości

**Identyfikacja sprawy** · Partia i ID działania

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Działania bez udokumentowanej ponownej weryfikacji

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
