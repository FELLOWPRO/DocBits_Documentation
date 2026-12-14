# Nieruchomości · Weryfikacja kosztów eksploatacyjnych

**Jaka usługa została ujęta dwukrotnie?**

**Odpowiedzialny** · Zarządca nieruchomości

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Umowa serwisowa, raporty konserwatora, faktury

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Obiekt, okres i usługa

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Pozycje ujęte podwójnie do ponownej weryfikacji

<figure><img src="../../../.gitbook/assets/cb12-pl-CB06-flow.png" alt="Przebieg · Nieruchomości · Weryfikacja kosztów eksploatacyjnych"><figcaption><p>Przebieg · Nieruchomości · Weryfikacja kosztów eksploatacyjnych</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB06-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB06-01.pdf | Umowa konserwacyjna V1 |
| CB06-02.pdf | Raport z interwencji V2 |
| CB06-03.pdf | Faktura V3 |
| CB06-04.xlsx | Rejestr obiektów |
| CB06-05.docx | Cennik |
| CB06-06.csv | Opis zakresu usług |
| CB06-07.pdf | Raport zarządcy budynku |
| CB06-08.png | Lista miesięczna |
| CB06-09.md | Dopisek |
| CB06-10.docx | Notatka przekazaniowa |
| CB06-11.pdf | Szkic kontroli |
| CB06-12.pdf | Zapytanie do usługodawcy |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Jaka usługa została ujęta dwukrotnie? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB06-files.png" alt="Szybki start na czacie · Jaka usługa została ujęta dwukrotnie?"><figcaption><p>Szybki start na czacie · Jaka usługa została ujęta dwukrotnie?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB06 · Nieruchomości** · Pliki 01 do 10

**CB06 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB06-kb.png" alt="CB06 · Nieruchomości"><figcaption><p>CB06 · Nieruchomości</p></figcaption></figure>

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

**Knowledge Base Description** · CB06 · Nieruchomości · Weryfikacja kosztów eksploatacyjnych. Jaka usługa została ujęta dwukrotnie? Identyfikacja sprawy · Obiekt, okres i usługa.

**Wiki Extraction Focus** · Jaka usługa została ujęta dwukrotnie? Sprawdź, czy udokumentowano drugijazd. Oddziel nieprawidłowość od potwierdzonego podwójnego naliczenia.

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB06-wiki.png" alt="Wiki Extraction Focus · Obiekt, okres i usługa"><figcaption><p>Wiki Extraction Focus · Obiekt, okres i usługa</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Jaka usługa została ujęta dwukrotnie?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**W4 → dotyczy → budynku B**

```text
Budynek B. Ryczałt za konserwację W4 obejmuje w marcu jeden dojazd do obiektu. Kolejne interwencje wymagają osobnego przypisania.
Technik udokumentował w marcu wizytę w budynku B w ramach konserwacji W4. Drugi dojazd nie jest wykazany.
Budynek B, marzec. Oprócz ryczałtu za W4 naliczono dojazd w kwocie 85 EUR.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Obiekt, okres i usługa.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB06-extract.png" alt="Ekstrakcja własnych informacji · Obiekt, okres i usługa"><figcaption><p>Ekstrakcja własnych informacji · Obiekt, okres i usługa</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB06 A · Źródło danych

```text
CB06 A · Weryfikacja kosztów eksploatacyjnych
Ustal dla każdego obiektu usługi zawarte w ryczałcie.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB06 · Nieruchomości
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB06-A.png" alt="CB06 A · Źródło danych · Nieruchomości"><figcaption><p>CB06 A · Źródło danych · Nieruchomości</p></figcaption></figure>

### CB06 B · Reguła kontroli

```text
CB06 B · Weryfikacja kosztów eksploatacyjnych
Przypisz rozliczone usługi dodatkowe do raportów z realizacji.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB06 · Nieruchomości
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB06-B.png" alt="CB06 B · Reguła kontroli · Nieruchomości"><figcaption><p>CB06 B · Reguła kontroli · Nieruchomości</p></figcaption></figure>

### CB06 C · Kontrola odwrotna

```text
CB06 C · Weryfikacja kosztów eksploatacyjnych
Sprawdź, czy udokumentowano drugijazd. Oddziel nieprawidłowość od potwierdzonego podwójnego naliczenia. Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB06 · Nieruchomości   @CB06 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB06-C.png" alt="CB06 C · Kontrola odwrotna · Nieruchomości"><figcaption><p>CB06 C · Kontrola odwrotna · Nieruchomości</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Jaka usługa została ujęta dwukrotnie?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Budynek B w marcu. Umowa V1 zawiera dojazd dla serwisu W4. Raport V2 potwierdza W4. Faktura V3 dolicza dodatkowo 85 EUR za dojazd.
Agent A · Ustal dla każdego obiektu usługi zawarte w ryczałcie.
Agent B · Przypisz rozliczone usługi dodatkowe do raportów z realizacji.
Poczekaj na oba. Połącz wyniki przez Obiekt, okres i usługa. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-6.png" alt="Na czacie przed wysłaniem · Weryfikacja kosztów eksploatacyjnych"><figcaption><p>Na czacie przed wysłaniem · Weryfikacja kosztów eksploatacyjnych</p></figcaption></figure>

### CB06 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB06 D · Weryfikacja kosztów eksploatacyjnych
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Obiekt, okres i usługa. CB06 A, CB06 B, CB06 C. Jaka usługa została ujęta dwukrotnie?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB06 · Nieruchomości   @CB06 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB06-D.png" alt="Agent główny · Obiekt, okres i usługa"><figcaption><p>Agent główny · Obiekt, okres i usługa</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB06 D · Sprawdź dla każdego obiektu i miesiąca, jaki dojazd jest już zawarty w ryczałcie. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB06-task.png" alt="Cykliczna kontrola · Nieruchomości"><figcaption><p>Cykliczna kontrola · Nieruchomości</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. Który dojazd jest zawarty w ryczałcie? | CB06-01.pdf · Budynek B. Ryczałt za konserwację W4 obejmuje w marcu jeden dojazd do obiektu. Kolejne interwencje wymagają osobnego przypisania. |
| 2. Ile dojazdów dokumentuje raport? | CB06-02.pdf · Technik udokumentował w marcu wizytę w budynku B w ramach konserwacji W4. Drugi dojazd nie jest wykazany. |
| 3. Jaka kwota została naliczona dodatkowo? | CB06-03.pdf · Budynek B, marzec. Oprócz ryczałtu za W4 naliczono dojazd w kwocie 85 EUR. |
| 4. Jakie oznaczenie nosi budynek B? | CB06-04.xlsx · Budynek B należy do nieruchomości Lindenhof. Oznaczenie obiektu to B04. |
| 5. Ile kosztuje osobno zlecony dojazd? | CB06-05.docx · Osobno zlecony dodatkowy dojazd kosztuje 85 EUR. W zleceniu musi być podany powód. |
| 6. W jaki sposób rozliczane są części zamienne? | CB06-06.csv · Konserwacja W4 obejmuje kontrolę wzrokową i wpis do książki obiektowej. Części zamienne wykazuje się oddzielnie. |
| 7. Jaka czynność figuruje w raporcie zarządcy budynku? | CB06-07.pdf · Zarządca budynku otworzył konserwatorom pomieszczenie techniczne. Wizyta została zarejestrowana jako W4. |
| 8. Która czynność dotyczy budynku C? | CB06-08.png · W marcu zarejestrowano W4 w budynku B i W5 w budynku C. Czynności dotyczą różnych obiektów. |
| 9. Od którego miesiąca obowiązuje zmiana? | CB06-09.md · Od kwietnia obowiązuje nowy ryczałt. Dla marca dotychczasowe porozumienie pozostaje wiążące. |
| 10. Jakie trzy cechy należy porównać? | CB06-10.docx · Przed zapytaniem sprawdzić łącznie obiekt, miesiąc i numer konserwacji. Same ceny dojazdów nie są dowodem podwójnego rozliczenia. |
| 11. Kto zlecił drugi dojazd? | W materiałach ćwiczebnych nieudokumentowane. |
| 12. Kiedy otrzymano uznanie? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB06-01.pdf · Umowa konserwacyjna V1

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB06-11.pdf · Szkic kontroli · W szkicu dojazd dla W4 oznaczono jako dojazd dodatkowy. Osobne zlecenie nie dołączono do szkicu.

**Odstępstwo lub brakujący dowód** · CB06-12.pdf · Zapytanie do usługodawcy · Proszę przypisać pozycję dojazdową do konkretnej interwencji. Odpowiedź nie została dotąd zarejestrowana.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Budynek B w marcu. Umowa V1 zawiera dojazd dla serwisu W4. Raport V2 potwierdza W4. Faktura V3 dolicza dodatkowo 85 EUR za dojazd.

Zarządca wyjaśnia z usługodawcą opłatę w wysokości 85 EUR za dojazd do W4. Przed ewentualnym obniżeniem kwoty trzeba sprawdzić, czy opłatę naliczono podwójnie.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Zarządca nieruchomości

**Identyfikacja sprawy** · Obiekt, okres i usługa

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Pozycje ujęte podwójnie do ponownej weryfikacji

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
