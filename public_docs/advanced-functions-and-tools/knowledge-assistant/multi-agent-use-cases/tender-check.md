# Handel · Przetarg

**Którą pozycję nie możemy jeszcze zaoferować wiążąco?**

**Odpowiedzialny** · Kierownik handlowca

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Zestawienie usług, karty produktowe, aneksy

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Pozycja i jednostka

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Otwarte wymagania przed złożeniem oferty

<figure><img src="../../../.gitbook/assets/cb12-pl-CB03-flow.png" alt="Przebieg · Handel · Przetarg"><figcaption><p>Przebieg · Handel · Przetarg</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB03-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB03-01.pdf | Specyfikacja roboty budowlanej T1 |
| CB03-02.pdf | Karta produktu T2 |
| CB03-03.pdf | Aneks T3 |
| CB03-04.xlsx | Wykaz pozycji |
| CB03-05.docx | Warunki udziału |
| CB03-06.csv | Kalkulacja |
| CB03-07.pdf | Zapytanie do działu technicznego |
| CB03-08.png | Lista kontrolna |
| CB03-09.md | Harmonogram |
| CB03-10.docx | Notatka ze spotkania |
| CB03-11.pdf | Szkic oferty |
| CB03-12.pdf | Otwarte pytanie offerenta |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Którą pozycję nie możemy jeszcze zaoferować wiążąco? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB03-files.png" alt="Szybki start na czacie · Którą pozycję nie możemy jeszcze zaoferować wiążąco?"><figcaption><p>Szybki start na czacie · Którą pozycję nie możemy jeszcze zaoferować wiążąco?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB03 · Handel** · Pliki 01 do 10

**CB03 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB03-kb.png" alt="CB03 · Handel"><figcaption><p>CB03 · Handel</p></figcaption></figure>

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

**Knowledge Base Description** · CB03 · Handel · Przetarg. Którą pozycję nie możemy jeszcze zaoferować wiążąco? Identyfikacja sprawy · Pozycja i jednostka.

**Wiki Extraction Focus** · Którą pozycję nie możemy jeszcze zaoferować wiążąco? Oblicz odstęp od wymagania. Wykaż, która zmiana dotyczy granicy wydajności.

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB03-wiki.png" alt="Wiki Extraction Focus · Pozycja i jednostka"><figcaption><p>Wiki Extraction Focus · Pozycja i jednostka</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Którą pozycję nie możemy jeszcze zaoferować wiążąco?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**V5 → osiąga → 55 l/min**

```text
Pozycja 14 wymaga co najmniej 60 litrów na minutę. Wartość musi być udokumentowana dla oferowanego typu urządzenia.
Model V5 osiąga 55 litrów na minutę w wymaganym punkcie pracy. Wyższe wartości nie są udokumentowane pomiarem.
Kolor urządzeń zmienia się z szarego na niebieski. Wszystkie pozostałe wymagania z T1 pozostają bez zmian.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Pozycja i jednostka.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB03-extract.png" alt="Ekstrakcja własnych informacji · Pozycja i jednostka"><figcaption><p>Ekstrakcja własnych informacji · Pozycja i jednostka</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB03 A · Źródło danych

```text
CB03 A · Przetarg
Wyodrębnij wszystkie wymagania obowiązkowe z numerem pozycji i jednostką.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB03 · Handel
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB03-A.png" alt="CB03 A · Źródło danych · Handel"><figcaption><p>CB03 A · Źródło danych · Handel</p></figcaption></figure>

### CB03 B · Reguła kontroli

```text
CB03 B · Przetarg
Wyszukaj w zatwierdzonych kartach produktowych udokumentowaną wartość i jednostkę.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB03 · Handel
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB03-B.png" alt="CB03 B · Reguła kontroli · Handel"><figcaption><p>CB03 B · Reguła kontroli · Handel</p></figcaption></figure>

### CB03 C · Kontrola odwrotna

```text
CB03 C · Przetarg
Oblicz odstęp od wymagania. Wykaż, która zmiana dotyczy granicy wydajności. Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB03 · Handel   @CB03 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB03-C.png" alt="CB03 C · Kontrola odwrotna · Handel"><figcaption><p>CB03 C · Kontrola odwrotna · Handel</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Którą pozycję nie możemy jeszcze zaoferować wiążąco?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Pozycja 14 wymaga zgodnie z T1 co najmniej 60 litrów na minutę. Karta produktowa T2 potwierdza 55 litrów na minutę. Aneks T3 zmienia tylko kolor.
Agent A · Wyodrębnij wszystkie wymagania obowiązkowe z numerem pozycji i jednostką.
Agent B · Wyszukaj w zatwierdzonych kartach produktowych udokumentowaną wartość i jednostkę.
Poczekaj na oba. Połącz wyniki przez Pozycja i jednostka. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-3.png" alt="Na czacie przed wysłaniem · Przetarg"><figcaption><p>Na czacie przed wysłaniem · Przetarg</p></figcaption></figure>

### CB03 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB03 D · Przetarg
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Pozycja i jednostka. CB03 A, CB03 B, CB03 C. Którą pozycję nie możemy jeszcze zaoferować wiążąco?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB03 · Handel   @CB03 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB03-D.png" alt="Agent główny · Pozycja i jednostka"><figcaption><p>Agent główny · Pozycja i jednostka</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB03 D · Porównaj nowe aneksy z pozycją 14. Zgłoś luki w karcie technicznej. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB03-task.png" alt="Cykliczna kontrola · Handel"><figcaption><p>Cykliczna kontrola · Handel</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. Jaka minimalna wydajność jest wymagana w pozycji 14? | CB03-01.pdf · Pozycja 14 wymaga co najmniej 60 litrów na minutę. Wartość musi być udokumentowana dla oferowanego typu urządzenia. |
| 2. Jaka wydajność jest udokumentowana dla V5? | CB03-02.pdf · Model V5 osiąga 55 litrów na minutę w wymaganym punkcie pracy. Wyższe wartości nie są udokumentowane pomiarem. |
| 3. Co zmienia aneks? | CB03-03.pdf · Kolor urządzeń zmienia się z szarego na niebieski. Wszystkie pozostałe wymagania z T1 pozostają bez zmian. |
| 4. Ile urządzeń obejmuje pozycja 14? | CB03-04.xlsx · Pozycja 14 obejmuje trzy pompy z osobnym przyłączem. Wydajność należy wykazać dla każdego urządzenia. |
| 5. Gdzie należy wymienić odstępstwa? | CB03-05.docx · Odstępstwa należy wymienić pojedynczo w piśmie przewodnim. Oferta musi zawierać kartę produktu. |
| 6. Jaka usługa jest wyłączona z ceny? | CB03-06.csv · Dla V5 skalkulowano 1200 EUR za urządzenie. Montaż nie jest wliczony. |
| 7. Czego żąda dział sprzedaży przed złożeniem oferty? | CB03-07.pdf · Czy można zaproponować drugą serię? Dział sprzedaży potrzebuje przed złożeniem oferty raportu z pomiaru. |
| 8. Kto sprawdza wydajność przepływu? | CB03-08.png · Dział techniczny sprawdza wydajność przepływu. Dział sprzedaży kontroluje kompletność oferty. |
| 9. Kiedy zaplanowano przegląd wewnętrzny? | CB03-09.md · Przegląd wewnętrzny 7 czerwca. Złożenie dokumentów 10 czerwca. |
| 10. Jaka alternatywa jest omawiana? | CB03-10.docx · Omówiono alternatywne urządzenie V6. Jego przydatność nie została jeszcze zbadana. |
| 11. Jaka jest potwierdzona wartość pomiarowa dla V6? | W materiałach ćwiczebnych nieudokumentowane. |
| 12. Kiedy zamawiający zatwierdził odstępstwo? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB03-02.pdf · Karta produktu T2

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB03-11.pdf · Szkic oferty · V5 spełnia wszystkie wymagania. Twierdzenie opiera się na szacunku i nie zostało jeszcze sprawdzone przez dział techniczny.

**Odstępstwo lub brakujący dowód** · CB03-12.pdf · Otwarte pytanie offerenta · Czy można zaproponować odmienny punkt pracy? Odpowiedź jest oczekująca.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Pozycja 14 wymaga zgodnie z T1 co najmniej 60 litrów na minutę. Karta produktowa T2 potwierdza 55 litrów na minutę. Aneks T3 zmienia tylko kolor.

Dla pozycji 14 brakuje 5 litrów na minutę. Dział handlu ustala alternatywę, zanim zobowiąże się do wydajności.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Kierownik handlowca

**Identyfikacja sprawy** · Pozycja i jednostka

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Otwarte wymagania przed złożeniem oferty

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
