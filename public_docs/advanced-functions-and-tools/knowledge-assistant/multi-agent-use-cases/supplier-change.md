# Zakupy · Zmiana dostawcy

**Które komponenty musielibyśmy ponownie sprawdzić przy zmianie?**

**Odpowiedzialny** · Dział zakupów i kierownik jakości

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Lista części, zgłoszenie zmiany, lista zatwierdzeń

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Artykuł i rewizja

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Artykuły bez odpowiedniego dowodu

<figure><img src="../../../.gitbook/assets/cb12-pl-CB01-flow.png" alt="Przebieg · Zakupy · Zmiana dostawcy"><figcaption><p>Przebieg · Zakupy · Zmiana dostawcy</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB01-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB01-01.pdf | Lista części S1 |
| CB01-02.pdf | Powiadomienie o zmianie S2 |
| CB01-03.pdf | Lista zatwierdzeń S3 |
| CB01-04.xlsx | Karta artykułu |
| CB01-05.docx | Umowa ramowa |
| CB01-06.csv | Oferta cenowa |
| CB01-07.pdf | Przyjęcie towaru |
| CB01-08.png | Instrukcja badania |
| CB01-09.md | Plan dostaw |
| CB01-10.docx | Notatka przekazania |
| CB01-11.pdf | Zapytanie do Südform |
| CB01-12.pdf | Niezatwierdzony szkic |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Które komponenty musielibyśmy ponownie sprawdzić przy zmianie? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB01-files.png" alt="Szybki start na czacie · Które komponenty musielibyśmy ponownie sprawdzić przy zmianie?"><figcaption><p>Szybki start na czacie · Które komponenty musielibyśmy ponownie sprawdzić przy zmianie?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB01 · Zakupy** · Pliki 01 do 10

**CB01 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB01-kb.png" alt="CB01 · Zakupy"><figcaption><p>CB01 · Zakupy</p></figcaption></figure>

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

**Knowledge Base Description** · CB01 · Zakupy · Zmiana dostawcy. Które komponenty musielibyśmy ponownie sprawdzić przy zmianie? Identyfikacja sprawy · Artykuł i rewizja.

**Wiki Extraction Focus** · Które komponenty musielibyśmy ponownie sprawdzić przy zmianie? Wyszukaj zatwierdzenie o dokładnie tej samej rewizji i od tego samego dostawcy. Czy wcześniejsze zatwierdzenie wystarczy?

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB01-wiki.png" alt="Wiki Extraction Focus · Artykuł i rewizja"><figcaption><p>Wiki Extraction Focus · Artykuł i rewizja</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Które komponenty musielibyśmy ponownie sprawdzić przy zmianie?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**D7/B → zastępuje → D7/A**

```text
Grupa montażowa G4 zawiera uszczelkę D7/A. Na jeden egzemplarz przypada jedna sztuka.
Od partii 41 uszczelka D7/B zastępuje dotychczasową uszczelkę D7/A w G4. Rysunek pozostaje bez zmian.
Sprawdzona i zatwierdzona jest wyłącznie pozycja D7 w rewizji A. Zatwierdzenie dotyczy dotychczasowego dostawcy Nordwerk.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Artykuł i rewizja.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB01-extract.png" alt="Ekstrakcja własnych informacji · Artykuł i rewizja"><figcaption><p>Ekstrakcja własnych informacji · Artykuł i rewizja</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB01 A · Źródło danych

```text
CB01 A · Zmiana dostawcy
Dopasuj stare i nowe numery artykułów. Oznacz niejasne dopasowania.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB01 · Zakupy
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB01-A.png" alt="CB01 A · Źródło danych · Zakupy"><figcaption><p>CB01 A · Źródło danych · Zakupy</p></figcaption></figure>

### CB01 B · Reguła kontroli

```text
CB01 B · Zmiana dostawcy
Ustal, do którego numeru artykułu i rewizji odnosi się każde zatwierdzenie.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB01 · Zakupy
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB01-B.png" alt="CB01 B · Reguła kontroli · Zakupy"><figcaption><p>CB01 B · Reguła kontroli · Zakupy</p></figcaption></figure>

### CB01 C · Kontrola odwrotna

```text
CB01 C · Zmiana dostawcy
Wyszukaj zatwierdzenie o dokładnie tej samej rewizji i od tego samego dostawcy. Czy wcześniejsze zatwierdzenie wystarczy? Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB01 · Zakupy   @CB01 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB01-C.png" alt="CB01 C · Kontrola odwrotna · Zakupy"><figcaption><p>CB01 C · Kontrola odwrotna · Zakupy</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Które komponenty musielibyśmy ponownie sprawdzić przy zmianie?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Lista części S1 podaje D7/A. Zmiana S2 zastępuje D7/A przez D7/B. Zatwierdzenie S3 podaje tylko D7/A.
Agent A · Dopasuj stare i nowe numery artykułów. Oznacz niejasne dopasowania.
Agent B · Ustal, do którego numeru artykułu i rewizji odnosi się każde zatwierdzenie.
Poczekaj na oba. Połącz wyniki przez Artykuł i rewizja. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-1.png" alt="Na czacie przed wysłaniem · Zmiana dostawcy"><figcaption><p>Na czacie przed wysłaniem · Zmiana dostawcy</p></figcaption></figure>

### CB01 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB01 D · Zmiana dostawcy
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Artykuł i rewizja. CB01 A, CB01 B, CB01 C. Które komponenty musielibyśmy ponownie sprawdzić przy zmianie?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB01 · Zakupy   @CB01 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB01-D.png" alt="Agent główny · Artykuł i rewizja"><figcaption><p>Agent główny · Artykuł i rewizja</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB01 D · Sprawdź zatwierdzenie przy każdej nowej rewizji i wypisz niejednoznaczne artykuły. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB01-task.png" alt="Cykliczna kontrola · Zakupy"><figcaption><p>Cykliczna kontrola · Zakupy</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. Jaka rewizja znajduje się w pierwotnej liście części? | CB01-01.pdf · Grupa montażowa G4 zawiera uszczelkę D7/A. Na jeden egzemplarz przypada jedna sztuka. |
| 2. Od której partii przewidziano D7/B? | CB01-02.pdf · Od partii 41 uszczelka D7/B zastępuje dotychczasową uszczelkę D7/A w G4. Rysunek pozostaje bez zmian. |
| 3. Która rewizja obejmuje udokumentowane zatwierdzenie? | CB01-03.pdf · Sprawdzona i zatwierdzona jest wyłącznie pozycja D7 w rewizji A. Zatwierdzenie dotyczy dotychczasowego dostawcy Nordwerk. |
| 4. Czym jest litera po ukośniku? | CB01-04.xlsx · Uszczelka D7 należy do grupy towarowej 04. Litera po ukośniku oznacza rewizję. |
| 5. Kto potwierdza badanie? | CB01-05.docx · Nowy dostawca Südform zgłasza zmiany na piśmie przed pierwszym dostawem. Dział jakości potwierdza badanie dla każdej rewizji. |
| 6. Jaka minimalna ilość obowiązuje dla oferowanej ceny? | CB01-06.csv · Südform oferuje D7/B od 200 sztuk po 46 EUR za sztukę. Czas dostawy wynosi 15 dni roboczych. |
| 7. Jaki status ma dostawa wzorca? | CB01-07.pdf · Przy dostawie wzorca M8 dotarły pięć części z oznaczeniem D7/B. Dostawa jest zablokowana. |
| 8. Jaki raport wymaga procedura laboratoryjna? | CB01-08.png · Dla każdej nowej rewizji laboratorium musi sporządzić raport materiałowy. Sam porównanie wymiarów nie wystarcza. |
| 9. Dla której linii przeznaczona jest pierwsza zmieniona partia? | CB01-09.md · Partia 41 jest zaplanowana dla linii 3. Przed udostępnieniem dział zakupów sprawdza oznaczenie blokady. |
| 10. Jaki pseudonim stosuje dział zakupów? | CB01-10.docx · W dziale zakupów artykuł jest często nazywany Pierścień 7. Przy zapytaniach do laboratorium zawsze podawać pełną rewizję. |
| 11. Kiedy dotarł żądany raport materiałowy? | W materiałach ćwiczebnych nieudokumentowane. |
| 12. Kto podpisał zatwierdzenie seryjne dla D7/B? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB01-03.pdf · Lista zatwierdzeń S3

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB01-11.pdf · Zapytanie do Südform · Prosimy o przesłanie raportu materiałowego dla D7/B. Dział przyjęcia towaru czeka na pisemne potwierdzenie.

**Odstępstwo lub brakujący dowód** · CB01-12.pdf · Niezatwierdzony szkic · Propozycja raportu miesięcznego. Wszystkie warianty D7 są zatwierdzone. Ten tekst jest szkicem bez podpisu.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Lista części S1 podaje D7/A. Zmiana S2 zastępuje D7/A przez D7/B. Zatwierdzenie S3 podaje tylko D7/A.

Dla D7/B brakuje zatwierdzenia. Dział zakupów pyta o nową rewizję przed złożeniem zamówienia.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Dział zakupów i kierownik jakości

**Identyfikacja sprawy** · Artykuł i rewizja

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Artykuły bez odpowiedniego dowodu

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
