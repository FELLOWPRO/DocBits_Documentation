# Utrzymanie ruchu · Zabezpieczenie wiedzy przed emeryturą

**Która z dwóch wyglądających identycznie pomp została przebudowana?**

**Odpowiedzialny** · Kierownik zmiany

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Protokół przekazania, książka serwisowa, lista części zamiennych

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Numer seryjny

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Pytania zastępcy do czasu prawidłowego wyboru części

### Zabezpieczenie wiedzy experiencej przed emeryturą

Poproś osobę doświadczoną o głośne omówienie trudnej sprawy. Pytaj o pseudonimy, wyjątki, ostrzegawcze sygnały i ostatnie wiarygodne źródło. Zapisz również, kiedy prosi o pomoc. Niech osoba specjalistyczna potwierdzi protokół.

Na sześć miesięcy przed zmianą rejestruj powtarzalne decyzje. Trzy miesiące wcześniej zastępstwo samodzielnie prowadzi sprawę. W ostatnim miesiącu zespół zamyka luki w wiedzy, sprawdza uprawnienia i wyznacza odpowiedzialną osobę dla każdej instrukcji.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB02-flow.png" alt="Przebieg · Utrzymanie ruchu · Zabezpieczenie wiedzy przed emeryturą"><figcaption><p>Przebieg · Utrzymanie ruchu · Zabezpieczenie wiedzy przed emeryturą</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB02-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB02-01.pdf | Protokół przekazania H1 |
| CB02-02.pdf | Książka serwisowa H2 |
| CB02-03.pdf | Katalog części zamiennych H3 |
| CB02-04.xlsx | Rejestr urządzeń |
| CB02-05.docx | Umowa serwisowa |
| CB02-06.csv | Instrukcja stanowiskowa |
| CB02-07.pdf | Stan magazynowy |
| CB02-08.png | Zgłoszenie awarii |
| CB02-09.md | Potwierdzenie zmiany |
| CB02-10.docx | Wywiad z ekspertem |
| CB02-11.pdf | Zapytanie zastępcy |
| CB02-12.pdf | Stara lista magazynowa |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Która z dwóch wyglądających identycznie pomp została przebudowana? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB02-files.png" alt="Szybki start na czacie · Która z dwóch wyglądających identycznie pomp została przebudowana?"><figcaption><p>Szybki start na czacie · Która z dwóch wyglądających identycznie pomp została przebudowana?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB02 · Utrzymanie ruchu** · Pliki 01 do 10

**CB02 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB02-kb.png" alt="CB02 · Utrzymanie ruchu"><figcaption><p>CB02 · Utrzymanie ruchu</p></figcaption></figure>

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

**Knowledge Base Description** · CB02 · Utrzymanie ruchu · Zabezpieczenie wiedzy przed emeryturą. Która z dwóch wyglądających identycznie pomp została przebudowana? Identyfikacja sprawy · Numer seryjny.

**Wiki Extraction Focus** · Która z dwóch wyglądających identycznie pomp została przebudowana? Sprawdź, czy historyczna lista magazynowa pasuje do przebudowanego gniazda. Oddziel zapotrzebowanie od faktycznego montażu.

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB02-wiki.png" alt="Wiki Extraction Focus · Numer seryjny"><figcaption><p>Wiki Extraction Focus · Numer seryjny</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Która z dwóch wyglądających identycznie pomp została przebudowana?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**P7-13 → wymaga po przebudowie → D8**

```text
W hali 2 stoją P7-12 i P7-13. Oba noszą w serwisie nazwę Niebieska Siódemka. Z obudowy różnica nie jest widoczna.
14 maja przebudowano gniazdo pompy P7-13. W P7-12 sprawdzono tylko poziom oleju.
Pompy z przebudowanym gniazdem wymagają uszczelki D8. Przy niezmienionym gniaździe przewidziano D7.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Numer seryjny.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB02-extract.png" alt="Ekstrakcja własnych informacji · Numer seryjny"><figcaption><p>Ekstrakcja własnych informacji · Numer seryjny</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB02 A · Źródło danych

```text
CB02 A · Zabezpieczenie wiedzy przed emeryturą
Wyszukaj pseudonimy i powiązane numery seryjne. Wskaż przypadki wątpliwe.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB02 · Utrzymanie ruchu
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB02-A.png" alt="CB02 A · Źródło danych · Utrzymanie ruchu"><figcaption><p>CB02 A · Źródło danych · Utrzymanie ruchu</p></figcaption></figure>

### CB02 B · Reguła kontroli

```text
CB02 B · Zabezpieczenie wiedzy przed emeryturą
Przypisz do każdego numeru seryjnego ostatnią udokumentowaną przebudowę i odpowiednią część zamienną.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB02 · Utrzymanie ruchu
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB02-B.png" alt="CB02 B · Reguła kontroli · Utrzymanie ruchu"><figcaption><p>CB02 B · Reguła kontroli · Utrzymanie ruchu</p></figcaption></figure>

### CB02 C · Kontrola odwrotna

```text
CB02 C · Zabezpieczenie wiedzy przed emeryturą
Sprawdź, czy historyczna lista magazynowa pasuje do przebudowanego gniazda. Oddziel zapotrzebowanie od faktycznego montażu. Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB02 · Utrzymanie ruchu   @CB02 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB02-C.png" alt="CB02 C · Kontrola odwrotna · Utrzymanie ruchu"><figcaption><p>CB02 C · Kontrola odwrotna · Utrzymanie ruchu</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Która z dwóch wyglądających identycznie pomp została przebudowana?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Przekazanie H1 podaje P7-12 i P7-13. Książka serwisowa H2 odnotowuje przebudowę P7-13. Według H3 tylko przebudowana pompa potrzebuje D8 zamiast D7.
Agent A · Wyszukaj pseudonimy i powiązane numery seryjne. Wskaż przypadki wątpliwe.
Agent B · Przypisz do każdego numeru seryjnego ostatnią udokumentowaną przebudowę i odpowiednią część zamienną.
Poczekaj na oba. Połącz wyniki przez Numer seryjny. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-2.png" alt="Na czacie przed wysłaniem · Zabezpieczenie wiedzy przed emeryturą"><figcaption><p>Na czacie przed wysłaniem · Zabezpieczenie wiedzy przed emeryturą</p></figcaption></figure>

### CB02 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB02 D · Zabezpieczenie wiedzy przed emeryturą
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Numer seryjny. CB02 A, CB02 B, CB02 C. Która z dwóch wyglądających identycznie pomp została przebudowana?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB02 · Utrzymanie ruchu   @CB02 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB02-D.png" alt="Agent główny · Numer seryjny"><figcaption><p>Agent główny · Numer seryjny</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB02 D · Sprawdź nowe przebudowy wobec listy magazynowej i protokołu przekazania. Wskaż braki dowodów montażu. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB02-task.png" alt="Cykliczna kontrola · Utrzymanie ruchu"><figcaption><p>Cykliczna kontrola · Utrzymanie ruchu</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. Które urządzenia noszą ten sam pseudonim? | CB02-01.pdf · W hali 2 stoją P7-12 i P7-13. Oba noszą w serwisie nazwę Niebieska Siódemka. Z obudowy różnica nie jest widoczna. |
| 2. Która pompa została przebudowana? | CB02-02.pdf · 14 maja przebudowano gniazdo pompy P7-13. W P7-12 sprawdzono tylko poziom oleju. |
| 3. Jaka uszczelka pasuje do zmienionego gniazda? | CB02-03.pdf · Pompy z przebudowanym gniazdem wymagają uszczelki D8. Przy niezmienionym gniaździe przewidziano D7. |
| 4. Gdzie stoi P7-13? | CB02-04.xlsx · P7-12 stoi przy stanowisku Zachód, a P7-13 przy stanowisku Wschód. Numer seryjny znajduje się na tabliczce typowej. |
| 5. Kto wybiera części? | CB02-05.docx · Dla pomp w hali 2 wybór części przejmuje zespół warsztatowy. Dział serwisu potwierdza termin. |
| 6. Kto pomaga przy nieczytelnej tabliczce typowej? | CB02-06.csv · Przed zamówieniem należy porównać numer seryjny i adnotację o przebudowie. Przy nieczytelnej tabliczce typowej odpowiedzialna jest brygada zmiany. |
| 7. Ile uszczelek D8 leży w przegródce? | CB02-07.pdf · W przegródce B6 leżą cztery uszczelki D7 i dwie uszczelki D8. Stan został policzony w poniedziałek. |
| 8. Na jakim stanowisku wystąpiła awaria? | CB02-08.png · Na stanowisku Wschód po zmianie zmiany zgłoszono wyciek. Analiza przyczyn jest oczekująca. |
| 9. Jaki numer sprawy ma przebudowa? | CB02-09.md · Przebudowa została udokumentowana pod numerem sprawy U9. Warsztat potwierdził wpis w książce serwisowej. |
| 10. Która lista nie zna jeszcze przebudowy? | CB02-10.docx · Przed emeryturą chcę odnotować wyjątek. Stara lista magazynowa zna tylko D7. Dlatego najpierw sprawdzam numer seryjny, a potem książkę serwisową. |
| 11. Kto zakończył wymianę? | W materiałach ćwiczebnych nieudokumentowane. |
| 12. Jak długo P7-13 pracował bez awarii po ostatniej wymianie? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB02-02.pdf · Książka serwisowa H2

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB02-11.pdf · Zapytanie zastępcy · Czy nowa uszczelka została już zamontowana? W ostatnim protokole przekazania brakuje w tej sprawie informacji zwrotnej.

**Odstępstwo lub brakujący dowód** · CB02-12.pdf · Stara lista magazynowa · Dla wszystkich niebieskich pomp przewidziano D7. Stan przed przebudową. Ta lista nie zawiera numerów seryjnych.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Przekazanie H1 podaje P7-12 i P7-13. Książka serwisowa H2 odnotowuje przebudowę P7-13. Według H3 tylko przebudowana pompa potrzebuje D8 zamiast D7.

P7-13 potrzebuje D8. Zastępca sprawdza numer seryjny na urządzeniu przed zamówieniem części.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Kierownik zmiany

**Identyfikacja sprawy** · Numer seryjny

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Pytania zastępcy do czasu prawidłowego wyboru części

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
