# Kadry · Wdrożenie nowej pracownicy

**Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy?**

**Odpowiedzialny** · Kierownik zespołu

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Zweryfikowane przekazanie, instrukcja stanowiskowa, zanonimizowane przypadki wyjątkowe

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Krok procesu

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Prawidłowo rozpoznane wyjątki w teście ślepym

<figure><img src="../../../.gitbook/assets/cb12-pl-CB07-flow.png" alt="Przebieg · Kadry · Wdrożenie nowej pracownicy"><figcaption><p>Przebieg · Kadry · Wdrożenie nowej pracownicy</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB07-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB07-01.pdf | Instrukcja stanowiskowa A1 |
| CB07-02.pdf | Sprawdzona przekazanie A2 |
| CB07-03.pdf | Przypadek ćwiczebny A3 |
| CB07-04.xlsx | Przegląd procesu |
| CB07-05.docx | Plan wdrożenia |
| CB07-06.csv | Opis ról |
| CB07-07.pdf | Przypadek porównawczy |
| CB07-08.png | Protokół realizacji |
| CB07-09.md | Notatka o zmianie |
| CB07-10.docx | Raport z doświadczenia |
| CB07-11.pdf | Stara lista kontrolna |
| CB07-12.pdf | Niezamknięte pytanie zapytanie |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB07-files.png" alt="Szybki start na czacie · Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy?"><figcaption><p>Szybki start na czacie · Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB07 · Kadry** · Pliki 01 do 10

**CB07 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB07-kb.png" alt="CB07 · Kadry"><figcaption><p>CB07 · Kadry</p></figcaption></figure>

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

**Knowledge Base Description** · CB07 · Kadry · Wdrożenie nowej pracownicy. Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy? Identyfikacja sprawy · Krok procesu.

**Wiki Extraction Focus** · Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy? Sprawdź, kiedy obowiązywała stara instrukcja i kto musi potwierdzić adres odmienny.

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB07-wiki.png" alt="Wiki Extraction Focus · Krok procesu"><figcaption><p>Wiki Extraction Focus · Krok procesu</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**E5 → wymaga → weryfikacji adresu**

```text
Wysyłka zastępcza zaczyna się od sprawdzenia adresu dostawy względem zamówienia. Następnie przesyłka jest przygotowywana.
W przypadku niezgodnego adresu dostawy przed wysyłką należy skonsultować się z liderem zespołu. Ten wyjątek został dodany w trakcie wdrożenia.
Do zamówienia zastępczego E5 rano zgłoszono nowy adres dostawy. Zamówienie zawiera jeszcze dotychczasowy adres.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Krok procesu.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB07-extract.png" alt="Ekstrakcja własnych informacji · Krok procesu"><figcaption><p>Ekstrakcja własnych informacji · Krok procesu</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB07 A · Źródło danych

```text
CB07 A · Wdrożenie nowej pracownicy
Utwórz normalne kroki z obowiązującej instrukcji stanowiskowej.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB07 · Kadry
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB07-A.png" alt="CB07 A · Źródło danych · Kadry"><figcaption><p>CB07 A · Źródło danych · Kadry</p></figcaption></figure>

### CB07 B · Reguła kontroli

```text
CB07 B · Wdrożenie nowej pracownicy
Znajdź w protokołach spraw cechy, które wywołały pytanie zwrotne.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB07 · Kadry
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB07-B.png" alt="CB07 B · Reguła kontroli · Kadry"><figcaption><p>CB07 B · Reguła kontroli · Kadry</p></figcaption></figure>

### CB07 C · Kontrola odwrotna

```text
CB07 C · Wdrożenie nowej pracownicy
Sprawdź, kiedy obowiązywała stara instrukcja i kto musi potwierdzić adres odmienny. Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB07 · Kadry   @CB07 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB07-C.png" alt="CB07 C · Kontrola odwrotna · Kadry"><figcaption><p>CB07 C · Kontrola odwrotna · Kadry</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Instrukcja A1 pozwala na wysyłkę zastępczą po sprawdzeniu adresu. Przekazanie A2 wymaga konsultacji przy odchylnym adresie dostawy. Sprawa A3 podaje nowy adres dostawy.
Agent A · Utwórz normalne kroki z obowiązującej instrukcji stanowiskowej.
Agent B · Znajdź w protokołach spraw cechy, które wywołały pytanie zwrotne.
Poczekaj na oba. Połącz wyniki przez Krok procesu. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-7.png" alt="Na czacie przed wysłaniem · Wdrożenie nowej pracownicy"><figcaption><p>Na czacie przed wysłaniem · Wdrożenie nowej pracownicy</p></figcaption></figure>

### CB07 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB07 D · Wdrożenie nowej pracownicy
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Krok procesu. CB07 A, CB07 B, CB07 C. Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB07 · Kadry   @CB07 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB07-D.png" alt="Agent główny · Krok procesu"><figcaption><p>Agent główny · Krok procesu</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB07 D · Sprawdź zlecenia zastępcze pod kątem zmian adresu i brakujących potwierdzeń. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB07-task.png" alt="Cykliczna kontrola · Kadry"><figcaption><p>Cykliczna kontrola · Kadry</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. Który krok występuje przed przygotowaniem przesyłki? | CB07-01.pdf · Wysyłka zastępcza zaczyna się od sprawdzenia adresu dostawy względem zamówienia. Następnie przesyłka jest przygotowywana. |
| 2. Kiedy należy zaangażować lidera zespołu? | CB07-02.pdf · W przypadku niezgodnego adresu dostawy przed wysyłką należy skonsultować się z liderem zespołu. Ten wyjątek został dodany w trakcie wdrożenia. |
| 3. Co odróżnia ten przypadek od standardowej procedury? | CB07-03.pdf · Do zamówienia zastępczego E5 rano zgłoszono nowy adres dostawy. Zamówienie zawiera jeszcze dotychczasowy adres. |
| 4. Kto przyjmuje zapytanie? | CB07-04.xlsx · Obsługa klienta przyjmuje zapytanie. Zespół wysyłkowy przetwarza przekazanie do firmy kurierskiej. |
| 5. Kiedy ćwiczy się przypadek wyjątkowy? | CB07-05.docx · W drugi dzień pracy zastępstwo najpierw ćwiczy standardowe zamówienie, a następnie przypadek wyjątkowy. |
| 6. Kto sprawdza odstępstwa? | CB07-06.csv · Lider zespołu sprawdza odstępstwa. Zastępstwo może przygotować dostawę dopiero po udokumentowanej odpowiedzi. |
| 7. W którym zamówieniu adresy były zgodne? | CB07-07.pdf · W zamówieniu zastępczym E4 oba adresy były zgodne. Zespół mógł regularnie przygotować przesyłkę. |
| 8. Na jakiej liście znajduje się E5? | CB07-08.png · E5 zostało przeniesione na listę oczekujących w celu wyjaśnienia adresu. Etykieta wysyłkowa nie została wygenerowana. |
| 9. Pod jaką rubryką znajduje się adres dostawy? | CB07-09.md · Na nowym formularzu adres znajduje się w sekcji Dostawa. Adres rozliczeniowy jest wyświetlany oddzielnie. |
| 10. Co koleżanka sprawdza przed wydrukiem? | CB07-10.docx · Szczególnie w pilnych zapytaniach łatwo przeoczyć wyjątek. Doświadczona koleżanka porównuje oba adresy przed każdym wydrukiem. |
| 11. Kto zatwierdził nowy adres dla E5? | W materiałach ćwiczebnych nieudokumentowane. |
| 12. Jaki numer przesyłki otrzymało E5? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB07-02.pdf · Sprawdzona przekazanie A2

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB07-11.pdf · Stara lista kontrolna · W pilnych dostawach zastępczych natychmiast wydrukować etykietę. Wersja historyczna przed wprowadzeniem sprawdzania adresu.

**Odstępstwo lub brakujący dowód** · CB07-12.pdf · Niezamknięte pytanie zapytanie · Potwierdzenie dla E5 zostało zażądane. Zgłoszenie wysyłkowe nie jest jeszcze dostępne.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Instrukcja A1 pozwala na wysyłkę zastępczą po sprawdzeniu adresu. Przekazanie A2 wymaga konsultacji przy odchylnym adresie dostawy. Sprawa A3 podaje nowy adres dostawy.

Nowa koleżanka rozpoznaje wyjątek i ustala adres przed wysyłką. Kierownik zespołu uzupełnia instrukcję po weryfikacji.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Kierownik zespołu

**Identyfikacja sprawy** · Krok procesu

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Prawidłowo rozpoznane wyjątki w teście ślepym

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
