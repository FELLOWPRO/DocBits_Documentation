# Kancelaria prawna · Przygotowanie ugody

**Jakie kwoty rzeczywiście zaoferowano?**

**Odpowiedzialny** · Prawnik prowadzący sprawę

Używaj dla kancelarii wyłącznie fikcyjnej sprawy L7. Trzymaj obie kolekcje wewnętrznie i ogranicz dostęp do właściwego zespołu. Oddzielaj przed każdą zewnętrzną odpowiedzią notatki wewnętrzne i granice negocjacyjne od korespondencji.

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Pismo prawnika, projekt i notatka wewnętrzna dotyczące tej samej sprawy

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Sygnatura akt i status dokumentu

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Szkice błędnie zaklasyfikowane jako oferta

<figure><img src="../../../.gitbook/assets/cb12-pl-CB05-flow.png" alt="Przebieg · Kancelaria prawna · Przygotowanie ugody"><figcaption><p>Przebieg · Kancelaria prawna · Przygotowanie ugody</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB05-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB05-01.pdf | Pismo L1 |
| CB05-02.pdf | Szkic L2 |
| CB05-03.pdf | Notatka wewnętrzna L3 |
| CB05-04.xlsx | Rejestr akt |
| CB05-05.docx | Zlecenie |
| CB05-06.csv | Zestawienie roszczeń |
| CB05-07.pdf | Korespondencja przychodząca |
| CB05-08.png | Wykaz dokumentów |
| CB05-09.md | Protokół z posiedzenia |
| CB05-10.docx | Notatka przekazaniowa |
| CB05-11.pdf | Nieaktualne zestawienie |
| CB05-12.pdf | Otwarte zapytanie |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Jakie kwoty rzeczywiście zaoferowano? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB05-files.png" alt="Szybki start na czacie · Jakie kwoty rzeczywiście zaoferowano?"><figcaption><p>Szybki start na czacie · Jakie kwoty rzeczywiście zaoferowano?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB05 · Kancelaria prawna** · Pliki 01 do 10

**CB05 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB05-kb.png" alt="CB05 · Kancelaria prawna"><figcaption><p>CB05 · Kancelaria prawna</p></figcaption></figure>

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

**Knowledge Base Description** · CB05 · Kancelaria prawna · Przygotowanie ugody. Jakie kwoty rzeczywiście zaoferowano? Identyfikacja sprawy · Sygnatura akt i status dokumentu.

**Wiki Extraction Focus** · Jakie kwoty rzeczywiście zaoferowano? Pracuj wyłącznie na wewnętrznej tecce ćwiczebnej L7. Sprawdź nadawcę, wysyłkę i zastrzeżenie. Nigdy nie ujawniaj kwot wewnętrznych w piśmie zewnętrznym.

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB05-wiki.png" alt="Wiki Extraction Focus · Sygnatura akt i status dokumentu"><figcaption><p>Wiki Extraction Focus · Sygnatura akt i status dokumentu</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Jakie kwoty rzeczywiście zaoferowano?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**L1 → należy do → L7**

```text
Akta L7 z 12 maja. Strona przeciwna oferuje 8200 EUR. Oferta jest uzależniona od zgody zarządu strony przeciwniej.
Akta L7. Szkic odpowiedzi na kwotę 9000 EUR. Plik znajduje się w folderze szkiców. Nie wysłano go.
Akta L7. Wewnętrzna granica negocjacyjna wynosi 9500 EUR. Wyłącznie dla właściwej kancelarii. Bez przekazywania stronie przeciwej.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Sygnatura akt i status dokumentu.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB05-extract.png" alt="Ekstrakcja własnych informacji · Sygnatura akt i status dokumentu"><figcaption><p>Ekstrakcja własnych informacji · Sygnatura akt i status dokumentu</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB05 A · Źródło danych

```text
CB05 A · Przygotowanie ugody
Wypisz tylko stwierdzenia strony przeciwnej z kwotą, zastrzeżeniem, datą i lokalizacją.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB05 · Kancelaria prawna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB05-A.png" alt="CB05 A · Źródło danych · Kancelaria prawna"><figcaption><p>CB05 A · Źródło danych · Kancelaria prawna</p></figcaption></figure>

### CB05 B · Reguła kontroli

```text
CB05 B · Przygotowanie ugody
Przypisz każdą kwotę do źródła. Oddziel wewnętrzny zakres, szkic i otrzymane pismo.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB05 · Kancelaria prawna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB05-B.png" alt="CB05 B · Reguła kontroli · Kancelaria prawna"><figcaption><p>CB05 B · Reguła kontroli · Kancelaria prawna</p></figcaption></figure>

### CB05 C · Kontrola odwrotna

```text
CB05 C · Przygotowanie ugody
Pracuj wyłącznie na wewnętrznej tecce ćwiczebnej L7. Sprawdź nadawcę, wysyłkę i zastrzeżenie. Nigdy nie ujawniaj kwot wewnętrznych w piśmie zewnętrznym. Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB05 · Kancelaria prawna   @CB05 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB05-C.png" alt="CB05 C · Kontrola odwrotna · Kancelaria prawna"><figcaption><p>CB05 C · Kontrola odwrotna · Kancelaria prawna</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Jakie kwoty rzeczywiście zaoferowano?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Akta L7 z 12 maja. Pismo L1 oferuje 8200 EUR pod zastrzeżeniem zgody. Szkic L2 podaje 9000 EUR. Notatka wewnętrzna L3 podaje 9500 EUR.
Agent A · Wypisz tylko stwierdzenia strony przeciwnej z kwotą, zastrzeżeniem, datą i lokalizacją.
Agent B · Przypisz każdą kwotę do źródła. Oddziel wewnętrzny zakres, szkic i otrzymane pismo.
Poczekaj na oba. Połącz wyniki przez Sygnatura akt i status dokumentu. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-5.png" alt="Na czacie przed wysłaniem · Przygotowanie ugody"><figcaption><p>Na czacie przed wysłaniem · Przygotowanie ugody</p></figcaption></figure>

### CB05 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB05 D · Przygotowanie ugody
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Sygnatura akt i status dokumentu. CB05 A, CB05 B, CB05 C. Jakie kwoty rzeczywiście zaoferowano?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB05 · Kancelaria prawna   @CB05 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB05-D.png" alt="Agent główny · Sygnatura akt i status dokumentu"><figcaption><p>Agent główny · Sygnatura akt i status dokumentu</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB05 D · Porównaj wewnętrznie nowe pisma w L7 z projektami. Zapytaj o brakujące zgody. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB05-task.png" alt="Cykliczna kontrola · Kancelaria prawna"><figcaption><p>Cykliczna kontrola · Kancelaria prawna</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. Jaka kwota figuruje w otrzymanym piśmie? | CB05-01.pdf · Akta L7 z 12 maja. Strona przeciwna oferuje 8200 EUR. Oferta jest uzależniona od zgody zarządu strony przeciwniej. |
| 2. Jaka kwota występuje wyłącznie w szkicu odpowiedzi? | CB05-02.pdf · Akta L7. Szkic odpowiedzi na kwotę 9000 EUR. Plik znajduje się w folderze szkiców. Nie wysłano go. |
| 3. Jaka liczba jest przeznaczona wyłącznie na potrzeby wewnętrzne? | CB05-03.pdf · Akta L7. Wewnętrzna granica negocjacyjna wynosi 9500 EUR. Wyłącznie dla właściwej kancelarii. Bez przekazywania stronie przeciwej. |
| 4. Który zespół prowadzi sprawę L7? | CB05-04.xlsx · Sprawa L7 dotyczy rozliczenia usługi planistycznej. Właściwy jest zespół Zachód. |
| 5. Czego obejmuje przygotowanie? | CB05-05.docx · Kancelaria ma uporządkować korespondencję i przygotować pytania. Przyjęcie oferty będzie omówione osobno. |
| 6. Jaka jest pierwotna kwota roszczenia? | CB05-06.csv · Zleceniodawca żądał 12000 EUR za usługę planistyczną. Roszczenie należy ująć oddzielnie od propozycji ugodowych. |
| 7. Kiedy otrzymano L1? | CB05-07.pdf · 12 maja otrzymano pismo L1. Nie zawiera ono osobnego potwierdzenia zgody. |
| 8. W jakim obszarze znajduje się L3? | CB05-08.png · L1 znajduje się w sekcji dokumentów przychodzących. L2 w szkicach. L3 w chronionym obszarze obsługi sprawy. |
| 9. Które zapytanie jest priorytetowe? | CB05-09.md · Na najbliższym terminie wyjaśnić zastrzeżenie z L1. Obsługa akt ma sprawdzić wpływu potwierdzenia. |
| 10. Jaki zasób służy do porównania? | CB05-10.docx · Kwoty w folderze szkiców są często mylone z ofertami. Zawsze porównać z korespondencją przychodzącą. |
| 11. W którym dniu wysłano L2? | CB05-02.pdf · Akta L7. Szkic odpowiedzi na kwotę 9000 EUR. Plik znajduje się w folderze szkiców. Nie wysłano go. W materiałach ćwiczebnych nieudokumentowane. |
| 12. Kto potwierdził zgodę strony przeciwniej? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB05-01.pdf · Pismo L1

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB05-11.pdf · Nieaktualne zestawienie · Stare zestawienie podaje 9000 EUR jako otrzymaną ofertę. To przypisanie zostało przejęte z nazwy pliku i nie zostało zweryfikowane.

**Odstępstwo lub brakujący dowód** · CB05-12.pdf · Otwarte zapytanie · Czy istnieje zgoda zarządu strony przeciwniej? W aktach nie odłożono odpowiedzi.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Akta L7 z 12 maja. Pismo L1 oferuje 8200 EUR pod zastrzeżeniem zgody. Szkic L2 podaje 9000 EUR. Notatka wewnętrzna L3 podaje 9500 EUR.

Tylko kwota 8200 EUR pochodzi z pisma drugiej strony. Kancelaria sprawdza warunek i nie ujawnia w odpowiedzi wewnętrznego limitu.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Prawnik prowadzący sprawę

**Identyfikacja sprawy** · Sygnatura akt i status dokumentu

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Szkice błędnie zaklasyfikowane jako oferta

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
