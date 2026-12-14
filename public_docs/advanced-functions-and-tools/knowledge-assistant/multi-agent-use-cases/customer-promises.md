# Obsługa klienta · Przedłużenie umowy

**Które zobowiązania z ostatniej rozmowy są wciąż otwarte?**

**Odpowiedzialny** · Opiekun klienta

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Protokół rozmowy, umowa, aneks, raport realizacji

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Identyfikacja klienta i usługa

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Zobowiązania z niejasnym statusem

<figure><img src="../../../.gitbook/assets/cb12-pl-CB12-flow.png" alt="Przebieg · Obsługa klienta · Przedłużenie umowy"><figcaption><p>Przebieg · Obsługa klienta · Przedłużenie umowy</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB12-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB12-01.pdf | Protokół rozmowy K1 |
| CB12-02.pdf | Aneks K2 |
| CB12-03.pdf | Potwierdzenie świadczenia K3 |
| CB12-04.xlsx | Rejestr klientów |
| CB12-05.docx | Umowa ramowa |
| CB12-06.csv | Opis usługi |
| CB12-07.pdf | Lista wysyłek |
| CB12-08.png | Przygotowanie do rozmowy |
| CB12-09.md | Zmiana wewnętrzna |
| CB12-10.docx | Notatka przekazania |
| CB12-11.pdf | Niesprawdzony projekt handlowy |
| CB12-12.pdf | Otwarte zapytanie |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Które zobowiązania z ostatniej rozmowy są wciąż otwarte? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB12-files.png" alt="Szybki start na czacie · Które zobowiązania z ostatniej rozmowy są wciąż otwarte?"><figcaption><p>Szybki start na czacie · Które zobowiązania z ostatniej rozmowy są wciąż otwarte?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB12 · Obsługa klienta** · Pliki 01 do 10

**CB12 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB12-kb.png" alt="CB12 · Obsługa klienta"><figcaption><p>CB12 · Obsługa klienta</p></figcaption></figure>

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

**Knowledge Base Description** · CB12 · Obsługa klienta · Przedłużenie umowy. Które zobowiązania z ostatniej rozmowy są wciąż otwarte? Identyfikacja sprawy · Identyfikacja klienta i usługa.

**Wiki Extraction Focus** · Które zobowiązania z ostatniej rozmowy są wciąż otwarte? Oddziel życzenie klienta, podpisaną obietnicę i faktyczną dostawę. Które raporty brakuja jako dowód?

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB12-wiki.png" alt="Wiki Extraction Focus · Identyfikacja klienta i usługa"><figcaption><p>Wiki Extraction Focus · Identyfikacja klienta i usługa</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Które zobowiązania z ostatniej rozmowy są wciąż otwarte?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**K4 → otrzymuje zgodnie z aneksem → raporty tygodniowe**

```text
Klient K4 życzy sobie wsparcia codziennego. Opiekun klienta przyjął zapytanie do weryfikacji.
Dla K4 potwierdzono na piśmie cotygodniowe raporty. Aneks nie zawiera żadnej obietnicy dotyczącej wsparcia codziennego.
Za ostatni miesiąc dostępny jest raport miesięczny. Pojedyncze raporty tygodniowe nie są dołączone.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Identyfikacja klienta i usługa.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB12-extract.png" alt="Ekstrakcja własnych informacji · Identyfikacja klienta i usługa"><figcaption><p>Ekstrakcja własnych informacji · Identyfikacja klienta i usługa</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB12 A · Źródło danych

```text
CB12 A · Przedłużenie umowy
Odróżnij życzenie klienta, ustne stwierdzenie i pisemnie potwierdzone zobowiązanie.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB12 · Obsługa klienta
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB12-A.png" alt="CB12 A · Źródło danych · Obsługa klienta"><figcaption><p>CB12 A · Źródło danych · Obsługa klienta</p></figcaption></figure>

### CB12 B · Reguła kontroli

```text
CB12 B · Przedłużenie umowy
Sprawdź, do których pisemnych zobowiązań istnieje dowód realizacji.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB12 · Obsługa klienta
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB12-B.png" alt="CB12 B · Reguła kontroli · Obsługa klienta"><figcaption><p>CB12 B · Reguła kontroli · Obsługa klienta</p></figcaption></figure>

### CB12 C · Kontrola odwrotna

```text
CB12 C · Przedłużenie umowy
Oddziel życzenie klienta, podpisaną obietnicę i faktyczną dostawę. Które raporty brakuja jako dowód? Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB12 · Obsługa klienta   @CB12 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB12-C.png" alt="CB12 C · Kontrola odwrotna · Obsługa klienta"><figcaption><p>CB12 C · Kontrola odwrotna · Obsługa klienta</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Które zobowiązania z ostatniej rozmowy są wciąż otwarte?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Klient K4. Protokół K1 wspomina o życzeniu wsparcia codziennego. Aneks K2 potwierdza raporty tygodniowe. Dowód realizacji K3 zawiera tylko raport miesięczny.
Agent A · Odróżnij życzenie klienta, ustne stwierdzenie i pisemnie potwierdzone zobowiązanie.
Agent B · Sprawdź, do których pisemnych zobowiązań istnieje dowód realizacji.
Poczekaj na oba. Połącz wyniki przez Identyfikacja klienta i usługa. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-12.png" alt="Na czacie przed wysłaniem · Przedłużenie umowy"><figcaption><p>Na czacie przed wysłaniem · Przedłużenie umowy</p></figcaption></figure>

### CB12 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB12 D · Przedłużenie umowy
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Identyfikacja klienta i usługa. CB12 A, CB12 B, CB12 C. Które zobowiązania z ostatniej rozmowy są wciąż otwarte?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB12 · Obsługa klienta   @CB12 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB12-D.png" alt="Agent główny · Identyfikacja klienta i usługa"><figcaption><p>Agent główny · Identyfikacja klienta i usługa</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB12 D · Porównaj dla każdego aneksu do umowy raporty należne z posiadanymi dowodami wykonania. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB12-task.png" alt="Cykliczna kontrola · Obsługa klienta"><figcaption><p>Cykliczna kontrola · Obsługa klienta</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. Jaką potrzebę wyraził klient? | CB12-01.pdf · Klient K4 życzy sobie wsparcia codziennego. Opiekun klienta przyjął zapytanie do weryfikacji. |
| 2. Jaka usługa została potwierdzona na piśmie? | CB12-02.pdf · Dla K4 potwierdzono na piśmie cotygodniowe raporty. Aneks nie zawiera żadnej obietnicy dotyczącej wsparcia codziennego. |
| 3. Jaki rodzaj raportu stanowi potwierdzenie? | CB12-03.pdf · Za ostatni miesiąc dostępny jest raport miesięczny. Pojedyncze raporty tygodniowe nie są dołączone. |
| 4. Kiedy zaplanowano następne spotkanie? | CB12-04.xlsx · K4 jest obsługiwany przez zespół Północ. Następne spotkanie kontraktowe odbędzie się w lipcu. |
| 5. Jakie dokumenty uzupełniają zakres usług? | CB12-05.docx · Zakres usług jest uzupełniany przez potwierdzone aneksy. Osoba kontaktowa to obsługa klienta. |
| 6. Co zawiera raport tygodniowy? | CB12-06.csv · Raport tygodniowy zawiera otwarte zapytania i stan realizacji. Przegląd miesięczny podsumowuje liczby. |
| 7. Jaki kanał jest wpisany dla raportu miesięcznego? | CB12-07.pdf · Na liście wpisano raport miesięczny dla K4. Kanałem wysyłki jest portal klienta. |
| 8. Co jest omawiane oddzielnie? | CB12-08.png · Obsługa klienta zbiera dowody potwierdzające umówione usługi. Nowe potrzeby są omawiane oddzielnie. |
| 9. Kiedy zastępca przejmuje obsługę? | CB12-09.md · Od lipca klienta obsługuje zastępca. Zastępca otrzymuje zatwierdzone dokumenty kontraktowe. |
| 10. Co zastępca musi sprawdzić przed udzieleniem obietnicy? | CB12-10.docx · Podczas rozmowy omówiono codzienne wsparcie jako możliwość. Przed udzieleniem obietnicy sprawdzić potwierdzony zakres. |
| 11. Kiedy codzienne wsparcie zostało potwierdzone na piśmie? | W materiałach ćwiczebnych nieudokumentowane. |
| 12. Kiedy ostatni raport tygodniowy dotarł do klienta? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB12-02.pdf · Aneks K2

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB12-11.pdf · Niesprawdzony projekt handlowy · Codzienne wsparcie jest już umówione. Projekt opiera się wyłącznie na rozmowie K1.

**Odstępstwo lub brakujący dowód** · CB12-12.pdf · Otwarte zapytanie · Prosimy o dosłanie pojedynczych raportów tygodniowych i potwierdzeń wysyłki. Dokumenty nie są jeszcze dostępne.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Klient K4. Protokół K1 wspomina o życzeniu wsparcia codziennego. Aneks K2 potwierdza raporty tygodniowe. Dowód realizacji K3 zawiera tylko raport miesięczny.

Opiekun klienta pyta o raporty tygodniowe. Dla codziennego wsparcia istnieje tu tylko życzenie.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Opiekun klienta

**Identyfikacja sprawy** · Identyfikacja klienta i usługa

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Zobowiązania z niejasnym statusem

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
