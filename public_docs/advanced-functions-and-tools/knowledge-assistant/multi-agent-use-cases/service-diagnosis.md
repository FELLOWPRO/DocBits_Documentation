# Serwis · Reklamacja

**Czy nowy błąd ma tę samą przyczynę co poprzedni?**

**Odpowiedzialny** · Kierownik serwisu

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Zgłoszenia awarii, informacje o wersjach, raporty z wdrożeń

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Seria konstrukcyjna i wersja

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Sprawy z udokumentowanym rozwiązaniem przy pierwszym kontakcie

<figure><img src="../../../.gitbook/assets/cb12-pl-CB04-flow.png" alt="Przebieg · Serwis · Reklamacja"><figcaption><p>Przebieg · Serwis · Reklamacja</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB04-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB04-01.pdf | Zgłoszenie usterki F1 |
| CB04-02.pdf | Raport z interwencji F2 |
| CB04-03.pdf | Plan kontroli F3 |
| CB04-04.xlsx | Rejestr urządzeń |
| CB04-05.docx | Rozumienie serwisowe |
| CB04-06.csv | Informacja o wersji |
| CB04-07.pdf | Historia wsparcia |
| CB04-08.png | Karta diagnostyczna |
| CB04-09.md | Notatka konserwacyjna |
| CB04-10.docx | Przekazanie |
| CB04-11.pdf | Niezweryfikowana notatka |
| CB04-12.pdf | Otwarte zapytanie |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Czy nowy błąd ma tę samą przyczynę co poprzedni? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB04-files.png" alt="Szybki start na czacie · Czy nowy błąd ma tę samą przyczynę co poprzedni?"><figcaption><p>Szybki start na czacie · Czy nowy błąd ma tę samą przyczynę co poprzedni?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB04 · Serwis** · Pliki 01 do 10

**CB04 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB04-kb.png" alt="CB04 · Serwis"><figcaption><p>CB04 · Serwis</p></figcaption></figure>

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

**Knowledge Base Description** · CB04 · Serwis · Reklamacja. Czy nowy błąd ma tę samą przyczynę co poprzedni? Identyfikacja sprawy · Seria konstrukcyjna i wersja.

**Wiki Extraction Focus** · Czy nowy błąd ma tę samą przyczynę co poprzedni? Sprawdź przypuszczenie o uszkodzeniu kabla wobec odpowiedniej wersji. Określ brakujący test.

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB04-wiki.png" alt="Wiki Extraction Focus · Seria konstrukcyjna i wersja"><figcaption><p>Wiki Extraction Focus · Seria konstrukcyjna i wersja</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Czy nowy błąd ma tę samą przyczynę co poprzedni?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**M4 → zgłasza → E7**

```text
Urządzenie M4 zgłasza po uruchomieniu błąd E7. Zainstalowana jest wersja 3.2. Ponowny uruchomienie nie usunęło komunikatu.
Na poprzednim urządzeniu M4 z wersją 3.1 błąd E7 wystąpił po uszkodzeniu kabla. Po wymianie komunikat nie pojawił się ponownie.
Dla M4 z wersją 3.2 przewidziano osobny test. Stanowisko kontrolne jest zarezerwowane. Protokół nie został jeszcze sporządzony.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Seria konstrukcyjna i wersja.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB04-extract.png" alt="Ekstrakcja własnych informacji · Seria konstrukcyjna i wersja"><figcaption><p>Ekstrakcja własnych informacji · Seria konstrukcyjna i wersja</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB04 A · Źródło danych

```text
CB04 A · Reklamacja
Porównaj objawy, serię konstrukcyjną i stan oprogramowania. Traktuj podobieństwa jako wskazówki.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB04 · Serwis
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB04-A.png" alt="CB04 A · Źródło danych · Serwis"><figcaption><p>CB04 A · Źródło danych · Serwis</p></figcaption></figure>

### CB04 B · Reguła kontroli

```text
CB04 B · Reklamacja
Sprawdź, jakie działania udokumentowano przy dokładnie tym stanie i czy błąd powrócił.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB04 · Serwis
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB04-B.png" alt="CB04 B · Reguła kontroli · Serwis"><figcaption><p>CB04 B · Reguła kontroli · Serwis</p></figcaption></figure>

### CB04 C · Kontrola odwrotna

```text
CB04 C · Reklamacja
Sprawdź przypuszczenie o uszkodzeniu kabla wobec odpowiedniej wersji. Określ brakujący test. Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB04 · Serwis   @CB04 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB04-C.png" alt="CB04 C · Kontrola odwrotna · Serwis"><figcaption><p>CB04 C · Kontrola odwrotna · Serwis</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Czy nowy błąd ma tę samą przyczynę co poprzedni?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Zgłoszenie F1 raportuje E7 przy modelu M4 z wersją 3.2. Raport F2 opisuje E7 przy M4 z wersją 3.1 po uszkodzeniu kabla. Test dla 3.2 brakuje.
Agent A · Porównaj objawy, serię konstrukcyjną i stan oprogramowania. Traktuj podobieństwa jako wskazówki.
Agent B · Sprawdź, jakie działania udokumentowano przy dokładnie tym stanie i czy błąd powrócił.
Poczekaj na oba. Połącz wyniki przez Seria konstrukcyjna i wersja. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-4.png" alt="Na czacie przed wysłaniem · Reklamacja"><figcaption><p>Na czacie przed wysłaniem · Reklamacja</p></figcaption></figure>

### CB04 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB04 D · Reklamacja
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Seria konstrukcyjna i wersja. CB04 A, CB04 B, CB04 C. Czy nowy błąd ma tę samą przyczynę co poprzedni?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB04 · Serwis   @CB04 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB04-D.png" alt="Agent główny · Seria konstrukcyjna i wersja"><figcaption><p>Agent główny · Seria konstrukcyjna i wersja</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB04 D · Przypisz nowe zgłoszenia E7 do wersji. Wylistuj niezweryfikowane przyczyny osobno. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB04-task.png" alt="Cykliczna kontrola · Serwis"><figcaption><p>Cykliczna kontrola · Serwis</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. W której wersji występuje nowy błąd? | CB04-01.pdf · Urządzenie M4 zgłasza po uruchomieniu błąd E7. Zainstalowana jest wersja 3.2. Ponowny uruchomienie nie usunęło komunikatu. |
| 2. Jaka przyczyna została stwierdzona na poprzednim urządzeniu? | CB04-02.pdf · Na poprzednim urządzeniu M4 z wersją 3.1 błąd E7 wystąpił po uszkodzeniu kabla. Po wymianie komunikat nie pojawił się ponownie. |
| 3. Jaki dowód dla nowej wersji jest oczekiwany? | CB04-03.pdf · Dla M4 z wersją 3.2 przewidziano osobny test. Stanowisko kontrolne jest zarezerwowane. Protokół nie został jeszcze sporządzony. |
| 4. Jaki numer seryjny ma bieżące urządzenie? | CB04-04.xlsx · M4 w lokalizacji Wschód nosi numer seryjny 430. Poprzednie urządzenie miało numer 419. |
| 5. Jakie dane otrzymuje zarządzenie techniczne? | CB04-05.docx · W przypadku powtarzających się ustęp zarządzenie techniczne otrzymuje numery spraw i stany wersji obu urządzeń. |
| 6. Co zmieniło się podczas uruchomienia? | CB04-06.csv · Od wersji 3.2 autotest uruchamiany jest wcześniej podczas startu. Opis E7 pozostaje bez zmian. |
| 7. Ile razy komunikat pojawił się w ciągu jednej zmiany? | CB04-07.pdf · Klientka zgłosiła usterkę o 10. Komunikat pojawił się trzykrotnie w ciągu jednej zmiany. |
| 8. Czego brakuje poza znanym stanem wersji? | CB04-08.png · Do analizy potrzebne są protokół uruchomienia i stan wersji. Stan wersji został już zarejestrowany. |
| 9. Jaka część została wymieniona w kwietniu? | CB04-09.md · Urządzenie 430 otrzymało w kwietniu nowy panel sterowania. Wymiana kabla nie jest odnotowana. |
| 10. O co serwis pyta najpierw przy E7? | CB04-10.docx · Przy E7 zawsze najpierw pytać o numer wersji. Identyczne kody błędów miały w przeszłości różne przyczyny. |
| 11. Jaka przyczyna została potwierdzona na bieżącym urządzeniu? | W materiałach ćwiczebnych nieudokumentowane. |
| 12. W którym dniu bieżąca usterka została ostatecznie usunięta? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB04-02.pdf · Raport z interwencji F2

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB04-11.pdf · Niezweryfikowana notatka · Przypuszczenie z dyżuru. Prawdopodobnie ponownie uszkodzenie kabla. Urządzenie nie zostało jeszcze zbadane.

**Odstępstwo lub brakujący dowód** · CB04-12.pdf · Otwarte zapytanie · Proszę dodać kolejny wynik kontroli do zgłoszenia. Następnie można podjąć decyzję o dalszym postępowaniu.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Zgłoszenie F1 raportuje E7 przy modelu M4 z wersją 3.2. Raport F2 opisuje E7 przy M4 z wersją 3.1 po uszkodzeniu kabla. Test dla 3.2 brakuje.

Kod błędu się zgadza. Dla nowszej wersji przyczyna jest nieustalona. Serwis żąda protokołu badania.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Kierownik serwisu

**Identyfikacja sprawy** · Seria konstrukcyjna i wersja

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Sprawy z udokumentowanym rozwiązaniem przy pierwszym kontakcie

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
