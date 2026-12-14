# IT · Zmiana wersji

**Którą instrukcję stanowiskową musimy przerobić po aktualizacji?**

**Odpowiedzialny** · Produkt owner

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Release Notes, instrukcje wewnętrzne, oczyszczone zgłoszenia wsparcia

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Wersja i ustawienie

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Przestarzałe kroki po aktualizacji

<figure><img src="../../../.gitbook/assets/cb12-pl-CB10-flow.png" alt="Przebieg · IT · Zmiana wersji"><figcaption><p>Przebieg · IT · Zmiana wersji</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB10-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB10-01.pdf | Informacja o wersji I1 |
| CB10-02.pdf | Instrukcja stanowiskowa I2 |
| CB10-03.pdf | Zgłoszenie do wsparcia I3 |
| CB10-04.xlsx | Rejestr aplikacji |
| CB10-05.docx | Zasada redakcyjna |
| CB10-06.csv | Plan odbioru |
| CB10-07.pdf | Lista zmian |
| CB10-08.png | Przegląd szkoleń |
| CB10-09.md | Spis obrazów |
| CB10-10.docx | Przekazanie |
| CB10-11.pdf | Nieaktualna notatka |
| CB10-12.pdf | Brak wyniku testu |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Którą instrukcję stanowiskową musimy przerobić po aktualizacji? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB10-files.png" alt="Szybki start na czacie · Którą instrukcję stanowiskową musimy przerobić po aktualizacji?"><figcaption><p>Szybki start na czacie · Którą instrukcję stanowiskową musimy przerobić po aktualizacji?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB10 · IT** · Pliki 01 do 10

**CB10 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB10-kb.png" alt="CB10 · IT"><figcaption><p>CB10 · IT</p></figcaption></figure>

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

**Knowledge Base Description** · CB10 · IT · Zmiana wersji. Którą instrukcję stanowiskową musimy przerobić po aktualizacji? Identyfikacja sprawy · Wersja i ustawienie.

**Wiki Extraction Focus** · Którą instrukcję stanowiskową musimy przerobić po aktualizacji? Ustal, czy zmienił się sam przebieg operacji, czy tylko jej nazwa. Znajdź właściwy fragment w instrukcji.

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB10-wiki.png" alt="Wiki Extraction Focus · Wersja i ustawienie"><figcaption><p>Wiki Extraction Focus · Wersja i ustawienie</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Którą instrukcję stanowiskową musimy przerobić po aktualizacji?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**R4 → zmienia nazwę „Wysyłka natychmiastowa” na → Wysyłka bezpośrednia**

```text
Wraz z R4 dotychczasowa opcja Wysyłka natychmiastowa nazywa się teraz Wysyłka bezpośrednia. Funkcja pozostaje w tym samym miejscu.
Krok 3 instrukcji dla R3 wymaga wyboru opcji Wysyłka natychmiastowa. Instrukcja została utworzona przed zmianą.
Po przejściu na R4 zastępca w kroku 3 nie znajduje już podanej opcji.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Wersja i ustawienie.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB10-extract.png" alt="Ekstrakcja własnych informacji · Wersja i ustawienie"><figcaption><p>Ekstrakcja własnych informacji · Wersja i ustawienie</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB10 A · Źródło danych

```text
CB10 A · Zmiana wersji
Wypisz zmienione ustawienia z dotychczasową i nową nazwą.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB10 · IT
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB10-A.png" alt="CB10 A · Źródło danych · IT"><figcaption><p>CB10 A · Źródło danych · IT</p></figcaption></figure>

### CB10 B · Reguła kontroli

```text
CB10 B · Zmiana wersji
Wyszukaj instrukcje i zgłoszenia ze starymi nazwami. Wskaż każdy dotknięty krok.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB10 · IT
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB10-B.png" alt="CB10 B · Reguła kontroli · IT"><figcaption><p>CB10 B · Reguła kontroli · IT</p></figcaption></figure>

### CB10 C · Kontrola odwrotna

```text
CB10 C · Zmiana wersji
Ustal, czy zmienił się sam przebieg operacji, czy tylko jej nazwa. Znajdź właściwy fragment w instrukcji. Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB10 · IT   @CB10 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB10-C.png" alt="CB10 C · Kontrola odwrotna · IT"><figcaption><p>CB10 C · Kontrola odwrotna · IT</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Którą instrukcję stanowiskową musimy przerobić po aktualizacji?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Wydanie R4 zmienia w uwadze I1 opcję Wysyłka natychmiastowa na Wysyłka bezpośrednia. Instrukcja I2 używa w kroku 3 Wysyłka natychmiastowa. Zgłoszenie I3 odsyła do kroku 3.
Agent A · Wypisz zmienione ustawienia z dotychczasową i nową nazwą.
Agent B · Wyszukaj instrukcje i zgłoszenia ze starymi nazwami. Wskaż każdy dotknięty krok.
Poczekaj na oba. Połącz wyniki przez Wersja i ustawienie. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-10.png" alt="Na czacie przed wysłaniem · Zmiana wersji"><figcaption><p>Na czacie przed wysłaniem · Zmiana wersji</p></figcaption></figure>

### CB10 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB10 D · Zmiana wersji
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Wersja i ustawienie. CB10 A, CB10 B, CB10 C. Którą instrukcję stanowiskową musimy przerobić po aktualizacji?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB10 · IT   @CB10 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB10-D.png" alt="Agent główny · Wersja i ustawienie"><figcaption><p>Agent główny · Wersja i ustawienie</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB10 D · Sprawdź przy nowych wydaniach terminologię w instrukcjach i zbierz dotknięte kroki. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB10-task.png" alt="Cykliczna kontrola · IT"><figcaption><p>Cykliczna kontrola · IT</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. Jak nazywa się opcja od wersji R4? | CB10-01.pdf · Wraz z R4 dotychczasowa opcja Wysyłka natychmiastowa nazywa się teraz Wysyłka bezpośrednia. Funkcja pozostaje w tym samym miejscu. |
| 2. Który krok zawiera starą nazwę? | CB10-02.pdf · Krok 3 instrukcji dla R3 wymaga wyboru opcji Wysyłka natychmiastowa. Instrukcja została utworzona przed zmianą. |
| 3. Na co wskazuje zgłoszenie? | CB10-03.pdf · Po przejściu na R4 zastępca w kroku 3 nie znajduje już podanej opcji. |
| 4. Kto prowadzi instrukcję? | CB10-04.xlsx · Okno dialogowe wysyłki jest przypisane do modułu Zlecenia. Za instrukcję odpowiada redakcja produktowa. |
| 5. Co należy sprawdzić oprócz przebiegu procesu? | CB10-05.docx · Po każdej zmianie nazwy redakcja sprawdza oprócz przebiegu procesu także podpisy pod obrazami i słowa kluczowe. |
| 6. Co osoba testująca ma znaleźć bez pomocy? | CB10-06.csv · Nowa osoba ma znaleźć opcję przy użyciu zaktualizowanej instrukcji bez pomocy. Obserwacja jest rejestrowana w karcie testowej. |
| 7. Co pozostaje bez zmian zgodnie z listą zmian? | CB10-07.pdf · Zmiana jest zarejestrowana w zadaniu U4. Skrót klawiszowy pozostaje bez zmian. |
| 8. Której instrukcji używa kurs wprowadzający? | CB10-08.png · Kurs wprowadzający odsyła do I2. Następne szkolenie zaczyna się w poniedziałek. |
| 9. Którą wersję pokazuje stary obraz? | CB10-09.md · Ilustracja w sekcji Wysyłka pokazuje nadal wersję R3. Redakcja zapisała wymianę na liście. |
| 10. Jaki link zespół sprawdza dodatkowo? | CB10-10.docx · Po wymianie instrukcji otworzyć również link w zgłoszeniu I3. Odpowiedź wsparcia odsyła do tej samej sekcji. |
| 11. Kto zatwierdził nową instrukcję? | W materiałach ćwiczebnych nieudokumentowane. |
| 12. Ile osób pomyślnie przetestowało nowy krok? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB10-01.pdf · Informacja o wersji I1

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB10-11.pdf · Nieaktualna notatka · W oknie dialogowym nie dokonano żadnej zmiany. Informacja pochodzi z wersji wstępnej bez ostatecznej weryfikacji.

**Odstępstwo lub brakujący dowód** · CB10-12.pdf · Brak wyniku testu · Zaktualizowana instrukcja została przekazana do weryfikacji. Nadal brakuje wyniku testu.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Wydanie R4 zmienia w uwadze I1 opcję Wysyłka natychmiastowa na Wysyłka bezpośrednia. Instrukcja I2 używa w kroku 3 Wysyłka natychmiastowa. Zgłoszenie I3 odsyła do kroku 3.

Redakcja aktualizuje krok 3 i sprawdza odesłanie w zgłoszeniu wsparcia. Prosi nową osobę o znalezienie opcji.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Produkt owner

**Identyfikacja sprawy** · Wersja i ustawienie

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Przestarzałe kroki po aktualizacji

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
