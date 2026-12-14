# Logistyka · Uszkodzenie transportowe

**Na którym punkcie przekazania udokumentowano pierwsze odchylenie?**

**Odpowiedzialny** · Zespół reklamacji

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Spis pakowy, list przewozowy, protokół przyjęcia towaru, opisy zdjęć

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Numer przesyłki i punkt czasowy

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Czas do pełnej teczki dokumentowej

<figure><img src="../../../.gitbook/assets/cb12-pl-CB09-flow.png" alt="Przebieg · Logistyka · Uszkodzenie transportowe"><figcaption><p>Przebieg · Logistyka · Uszkodzenie transportowe</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB09-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB09-01.pdf | Lista pakunkowa P1 |
| CB09-02.pdf | List przewozowy P2 |
| CB09-03.pdf | Przyjęcie towaru P3 |
| CB09-04.xlsx | Rejestr przesyłek |
| CB09-05.docx | Zlecenie transportowe |
| CB09-06.csv | Wytyczne pakowania |
| CB09-07.pdf | Opis zdjęcia |
| CB09-08.png | Lista kontrolna |
| CB09-09.md | Zgłoszenie szkody |
| CB09-10.docx | Przekazanie zmiany |
| CB09-11.pdf | Niepotwierdzona wiadomość |
| CB09-12.pdf | Trwające dochodzenie |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Na którym punkcie przekazania udokumentowano pierwsze odchylenie? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB09-files.png" alt="Szybki start na czacie · Na którym punkcie przekazania udokumentowano pierwsze odchylenie?"><figcaption><p>Szybki start na czacie · Na którym punkcie przekazania udokumentowano pierwsze odchylenie?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB09 · Logistyka** · Pliki 01 do 10

**CB09 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB09-kb.png" alt="CB09 · Logistyka"><figcaption><p>CB09 · Logistyka</p></figcaption></figure>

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

**Knowledge Base Description** · CB09 · Logistyka · Uszkodzenie transportowe. Na którym punkcie przekazania udokumentowano pierwsze odchylenie? Identyfikacja sprawy · Numer przesyłki i punkt czasowy.

**Wiki Extraction Focus** · Na którym punkcie przekazania udokumentowano pierwsze odchylenie? Uporządkuj wszystkie zliczenia według godziny. Sprawdź, czy dokładne miejsce utraty da się wyprowadzić z ostatniego potwierdzonego stanu.

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB09-wiki.png" alt="Wiki Extraction Focus · Numer przesyłki i punkt czasowy"><figcaption><p>Wiki Extraction Focus · Numer przesyłki i punkt czasowy</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Na którym punkcie przekazania udokumentowano pierwsze odchylenie?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**S9 → zawiera przy wyjeździe → 12 kartonów**

```text
Przesyłka S9 została spakowana o 08 w 12 kartonach. Stanowisko pakowe nie zgłosiło widocznych uszkodzeń.
Przesyłka S9 została przejęta o 09 w 12 kartonach. Przy przekazaniu nie odnotowano braku ilościowego.
Na miejscu docelowym o 14 zliczono dla S9 łącznie 11 kartonów. Dział przyjęć towaru odnotował różnicę.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Numer przesyłki i punkt czasowy.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB09-extract.png" alt="Ekstrakcja własnych informacji · Numer przesyłki i punkt czasowy"><figcaption><p>Ekstrakcja własnych informacji · Numer przesyłki i punkt czasowy</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB09 A · Źródło danych

```text
CB09 A · Uszkodzenie transportowe
Utwórz oś czasu dla każdego numeru przesyłki z ilością i stanem.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB09 · Logistyka
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB09-A.png" alt="CB09 A · Źródło danych · Logistyka"><figcaption><p>CB09 A · Źródło danych · Logistyka</p></figcaption></figure>

### CB09 B · Reguła kontroli

```text
CB09 B · Uszkodzenie transportowe
Sprawdź pierwsze odchylenie i wypisz wszystkie luki w łańcuchu przekazania. Nie wyciągaj wniosków o odpowiedzialności.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB09 · Logistyka
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB09-B.png" alt="CB09 B · Reguła kontroli · Logistyka"><figcaption><p>CB09 B · Reguła kontroli · Logistyka</p></figcaption></figure>

### CB09 C · Kontrola odwrotna

```text
CB09 C · Uszkodzenie transportowe
Uporządkuj wszystkie zliczenia według godziny. Sprawdź, czy dokładne miejsce utraty da się wyprowadzić z ostatniego potwierdzonego stanu. Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB09 · Logistyka   @CB09 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB09-C.png" alt="CB09 C · Kontrola odwrotna · Logistyka"><figcaption><p>CB09 C · Kontrola odwrotna · Logistyka</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Na którym punkcie przekazania udokumentowano pierwsze odchylenie?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Przesyłka S9. Spis pakowy P1 podaje o 8:00 12 kartonów. List przewozowy P2 podaje o 9:00 12. Przyjęcie towaru P3 liczy o 14:00 11. Kontrola pośrednia brakuje.
Agent A · Utwórz oś czasu dla każdego numeru przesyłki z ilością i stanem.
Agent B · Sprawdź pierwsze odchylenie i wypisz wszystkie luki w łańcuchu przekazania. Nie wyciągaj wniosków o odpowiedzialności.
Poczekaj na oba. Połącz wyniki przez Numer przesyłki i punkt czasowy. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-9.png" alt="Na czacie przed wysłaniem · Uszkodzenie transportowe"><figcaption><p>Na czacie przed wysłaniem · Uszkodzenie transportowe</p></figcaption></figure>

### CB09 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB09 D · Uszkodzenie transportowe
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Numer przesyłki i punkt czasowy. CB09 A, CB09 B, CB09 C. Na którym punkcie przekazania udokumentowano pierwsze odchylenie?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB09 · Logistyka   @CB09 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB09-D.png" alt="Agent główny · Numer przesyłki i punkt czasowy"><figcaption><p>Agent główny · Numer przesyłki i punkt czasowy</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB09 D · Zgłoś nowe różnice ilościowe wg przesyłki oraz ostatnie pełne zliczenie. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB09-task.png" alt="Cykliczna kontrola · Logistyka"><figcaption><p>Cykliczna kontrola · Logistyka</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. Ile kartonów podaje stanowisko pakowe? | CB09-01.pdf · Przesyłka S9 została spakowana o 08 w 12 kartonach. Stanowisko pakowe nie zgłosiło widocznych uszkodzeń. |
| 2. Kiedy S9 została przejęta przez firmę transportową? | CB09-02.pdf · Przesyłka S9 została przejęta o 09 w 12 kartonach. Przy przekazaniu nie odnotowano braku ilościowego. |
| 3. Ile kartonów zliczono na miejscu docelowym? | CB09-03.pdf · Na miejscu docelowym o 14 zliczono dla S9 łącznie 11 kartonów. Dział przyjęć towaru odnotował różnicę. |
| 4. Które zamówienie należy do S9? | CB09-04.xlsx · Przesyłka S9 prowadzi z magazynu Wschód do magazynu Zachód. Numer referencyjny zamówienia to K21. |
| 5. Który depozyt jest przewidziany do przeładunku? | CB09-05.docx · Dla S9 przewidziano przeładunek w depozycie Centrum. Potwierdzenie przekazania należy dołączyć do sprawy. |
| 6. Co uważa się za jednostkę zliczania? | CB09-06.csv · Jeden karton odpowiada jednej jednostce zliczania. Palety są ewidencjonowane oddzielnie. |
| 7. Która strona palety brakuje na zdjęciu? | CB09-07.pdf · Zdjęcie ze stanowiska pakowego przedstawia zamknięte kartony. Tylna strona palety nie jest widoczna. Pełne zliczenie na podstawie zdjęcia nie jest możliwe. |
| 8. Jaki dokument brakuje między wyjazdem a przybyciem? | CB09-08.png · Dokumenty P1, P2 i P3 są dostępne. Potwierdzenie pośrednie z depozytu brakuje. |
| 9. Z jakiego powodu otwarto postępowanie sprawdzające? | CB09-09.md · Dział przyjęć towaru o 14 otworzył postępowanie sprawdzające z powodu braku ilościowego. Uszkodzenie zawartości nie jest udokumentowane. |
| 10. Jaki podmiot ma skontaktować logistyka? | CB09-10.docx · Logistyka ma zażądać od depozytu potwierdzenia przekazania. Godzinę stwierdzenia należy odróżnić od momentu utraty. |
| 11. O której godzinie karton rzeczywiście został utracony? | W materiałach ćwiczebnych nieudokumentowane. |
| 12. Kto spowodował utratę? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB09-02.pdf · List przewozowy P2

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB09-11.pdf · Niepotwierdzona wiadomość · Rzekomo brakuje jeden karton od momentu wyjazdu. Wiadomość nie zawiera dowodu zliczenia.

**Odstępstwo lub brakujący dowód** · CB09-12.pdf · Trwające dochodzenie · Dochodzenie w sprawie przesyłki S9 trwa. Przypisanie odpowiedzialności brakuje w dokumentacji.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Przesyłka S9. Spis pakowy P1 podaje o 8:00 12 kartonów. List przewozowy P2 podaje o 9:00 12. Przyjęcie towaru P3 liczy o 14:00 11. Kontrola pośrednia brakuje.

Pierwszy udokumentowany brak jednego kartonu pojawia się o 14:00. Dział logistyki prosi o potwierdzenie przekazania. Nie wiadomo, kiedy zaginął karton.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Zespół reklamacji

**Identyfikacja sprawy** · Numer przesyłki i punkt czasowy

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Czas do pełnej teczki dokumentowej

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
