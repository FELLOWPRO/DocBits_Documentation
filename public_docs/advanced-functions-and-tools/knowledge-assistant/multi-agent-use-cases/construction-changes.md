# Budownictwo · Weryfikacja aneksu

**Jaka usługa zmieniła się względem zamawionego stanu?**

**Odpowiedzialny** · Kierownik projektu

Zrzuty ekranu ze środowiska testowego pokazują, jak przygotować pytanie. Każdą odpowiedź sprawdź w oryginalnych dokumentach.

## 1. Twoje zadanie

Które informacje są aktualne, gdy dwa dokumenty są ze sobą sprzeczne? Porównaj wersje i zapisz, czego nie udało się potwierdzić.

**Dotychczas** · Porównaj materiały ręcznie i zapisz otwarte pytania. **Dokumenty** · Zestawienie usług, zlecenie zmiany, dziennik budowy

**Z Company Brain** · Sprawdź najpierw oznaczone odstępstwa i otwórz dowody. **Identyfikacja sprawy** · Zamówienie i pozycja

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Zmiany bez przypisanego zamówienia

<figure><img src="../../../.gitbook/assets/cb12-pl-CB08-flow.png" alt="Przebieg · Budownictwo · Weryfikacja aneksu"><figcaption><p>Przebieg · Budownictwo · Weryfikacja aneksu</p></figcaption></figure>

## 2. Pobierz pliki

[Pakiet ćwiczeniowy z dwunastoma dokumentami](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/CB08-pl.zip)

Rozpakuj ZIP. Używaj wyłącznie pakietu z tej strony. Pierwsze trzy pliki tworzą przypadek podstawowy. W plikach 04 do 10 znajdziesz kontekst i odpowiedzialności. 11 i 12 zawierają otwarte pytanie oraz możliwą sprzeczność.

Jeśli w Państwa środowisku brakuje danego typu pliku, użyj w tym kroku kopii PDF z możliwością przeszukiwania. Sprawdź rozpoznany tekst na obrazie. W przypadku tabel otwórz również oryginalny wiersz.

| Identyfikacja sprawy | Źródło danych |
| --- | --- |
| CB08-01.pdf | Katalog robót B1 |
| CB08-02.pdf | Zamówienie zmieniające B2 |
| CB08-03.pdf | Dziennik budowy B3 |
| CB08-04.xlsx | Karta pozycji |
| CB08-05.docx | Umowa budowlana |
| CB08-06.csv | Cennik jednostkowy |
| CB08-07.pdf | Arkusz pomiaru powykonawczego |
| CB08-08.png | Posiedzenie budowy |
| CB08-09.md | Zmiana w projekcie |
| CB08-10.docx | Przekazanie |
| CB08-11.pdf | Niezweryfikowane rozliczenie |
| CB08-12.pdf | Zapytanie o wyjaśnienie |

## 3. Szybki start na czacie

Otwórz nowy czat. Za pomocą spinacza dołącz tylko pliki PDF 01 do 03. Poczekaj na wszystkie trzy nazwy plików i wyślij poniższe pytanie. Następnie otwórz wskazane miejsca źródłowe.

```text
Jaka usługa zmieniła się względem zamawionego stanu? Użyj tylko trzech załączników. Podaj do każdego stwierdzenia plik i miejsce w tekście. Jeśli brakuje dowodu, sformułuj pytanie zwrotne.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB08-files.png" alt="Szybki start na czacie · Jaka usługa zmieniła się względem zamawionego stanu?"><figcaption><p>Szybki start na czacie · Jaka usługa zmieniła się względem zamawionego stanu?</p></figcaption></figure>

## 4. Zapisz wiedzę dla zastępstwa

Otwórz bazy wiedzy i utwórz dwa zbiory oparte na dokumentach. Użyj nazw poniżej. Nadaj obu tylko wymagane prawa do odczytu. Utwórz pierwszy zbiór dla źródeł, a drugi do kontroli wewnętrznej.

**CB08 · Budownictwo** · Pliki 01 do 10

**CB08 · Kontrola odwrotna** · Pliki 11 i 12

<figure><img src="../../../.gitbook/assets/cb12-pl-CB08-kb.png" alt="CB08 · Budownictwo"><figcaption><p>CB08 · Budownictwo</p></figcaption></figure>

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

**Knowledge Base Description** · CB08 · Budownictwo · Weryfikacja aneksu. Jaka usługa zmieniła się względem zamawionego stanu? Identyfikacja sprawy · Zamówienie i pozycja.

**Wiki Extraction Focus** · Jaka usługa zmieniła się względem zamawionego stanu? Oblicz różnicę wobec ostatniego zlecenia. Oddziel udokumentowaną ilość od uznanej do rozliczenia.

**Wiki Content Instructions** · Rozdziel obowiązujące dane, projekty i otwarte pytania. Przy każdym stwierdzeniu podlinkuj źródło. Podawaj zmiany wraz z ich dokumentem odniesienia.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB08-wiki.png" alt="Wiki Extraction Focus · Zamówienie i pozycja"><figcaption><p>Wiki Extraction Focus · Zamówienie i pozycja</p></figcaption></figure>

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md)

## 6. Porównanie źródeł

Pierwszy test wykorzystuje trzy załączniki. Podczas późniejszego wyszukiwania w obu kolekcjach usuń załączniki. Wprowadź nazwy za pośrednictwem wyboru na czacie. Tekst z samym @ nie przyznaje uprawnień.

Wybierz na nowym czacie najpierw tylko pierwszą bazę wiedzy przez @. Zadaj pytanie wyjściowe bez załączników. Następnie dodaj drugi zbiór i sprawdź, czy sprzeczność stanie się widoczna. Otwórz temat w Wiki i prześledź odnośnik do oryginału.

```text
Jaka usługa zmieniła się względem zamawionego stanu?
```

### Relacje w grafie wiedzy

Jeśli graf wiedzy jest włączony, otwórz ustawienia bazy wiedzy. Wprowadź obiekty i relację z przykładu. Uruchom ekstrakcję testową z tekstem poniżej. Sprawdź kierunek i dowód. Grafika przedstawia oczekiwaną relację. Zakładka Graph w Wiki pokazuje natomiast odnośniki między stronami.

Do testowej ekstrakcji możesz na początek pobrać pierwsze trzy teksty z tabeli rozwiązań. Jeśli w wyniku brakuje powiązania, sprawdź najpierw, czy oba obiekty występują w tekście wyjściowym.

**B8 → obejmuje → pozycję 6**

```text
Zamówienie B8, pozycja 6. Pierwotnie zamówiono 40 m rury. Rozliczenie następuje zgodnie z pomiarem powykonawczym.
Zamówienie B8, pozycja 6. Uzgodniona długość wzrasta do łącznie 45 m. Ten stan zastępuje ilość z B1.
14 maja odnotowano dla B8, pozycja 6, łącznie 48 m wykonanej rury.
```

## 7. Ekstrakcja własnych informacji

```text
Utwórz tabelę z kolumnami: oznaczenie, źródło, stan, wartość, jednostka, contra-dowód i pytanie zwrotne. Jedna wiersz na jeden stan faktyczny. Brakujące dane oznacz jako otwarte. Grupuj według · Zamówienie i pozycja.
```

Wynikiem jest tabela do kontroli. Do trwałych pól eksportu w obsłudze dowodów potrzebna jest własna konfiguracja DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pl-CB08-extract.png" alt="Ekstrakcja własnych informacji · Zamówienie i pozycja"><figcaption><p>Ekstrakcja własnych informacji · Zamówienie i pozycja</p></figcaption></figure>

## 8. Uruchom trzech agentów specjalistycznych

Otwórz Agentów i utwórz dla każdej roli osobistego agenta w dokładnym trybie. Skopiuj odpowiednie polecenie. Ogranicz A i B do pierwszego zbioru, C do obu. Włącz tylko narzędzia do odczytu. Zapisz i przetestuj każdą rolę na nowym czacie.

Utwórz również D jako osobistego agenta. Używaj identyfikatora na początku każdej instrukcji jako nazwy. Wstaw tekst w polu Prompty i wybierz kolekcje w sekcji Baza wiedzy. Sprawdź, czy agent główny może delegować zadania.

### CB08 A · Źródło danych

```text
CB08 A · Weryfikacja aneksu
Wypisz pierwotnie zamówione ilości i zmienione pozycje osobno.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB08 · Budownictwo
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB08-A.png" alt="CB08 A · Źródło danych · Budownictwo"><figcaption><p>CB08 A · Źródło danych · Budownictwo</p></figcaption></figure>

### CB08 B · Reguła kontroli

```text
CB08 B · Weryfikacja aneksu
Wyszukaj rzeczywiście udokumentowaną realizację z datą. Oznacz brakujące dowody.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB08 · Budownictwo
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB08-B.png" alt="CB08 B · Reguła kontroli · Budownictwo"><figcaption><p>CB08 B · Reguła kontroli · Budownictwo</p></figcaption></figure>

### CB08 C · Kontrola odwrotna

```text
CB08 C · Weryfikacja aneksu
Oblicz różnicę wobec ostatniego zlecenia. Oddziel udokumentowaną ilość od uznanej do rozliczenia. Szukaj do każdego ustalenia contra-dowodu. Rozdziel projekty od potwierdzonych danych. Sprawdź, która teza jest uzasadniona także przy braku źródła.
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB08 · Budownictwo   @CB08 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB08-C.png" alt="CB08 C · Kontrola odwrotna · Budownictwo"><figcaption><p>CB08 C · Kontrola odwrotna · Budownictwo</p></figcaption></figure>

## 9. Wspólna kontrola

Wykonaj przykład z dwoma rolami oddzielnie. Wykorzystuje wyłącznie dane zawarte w zleceniu. Do pełnego testu z Państwa plikami użyj następnie A do D.

### Do wspólnej kontroli z dwoma agentami

```text
Jaka usługa zmieniła się względem zamawionego stanu?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Zamówienie B8, pozycja 6. Zestawienie B1 podaje 40 m. Zlecenie zmiany B2 zwiększa do 45 m. Dziennik budowy B3 dokumentuje 14 maja 48 m.
Agent A · Wypisz pierwotnie zamówione ilości i zmienione pozycje osobno.
Agent B · Wyszukaj rzeczywiście udokumentowaną realizację z datą. Oznacz brakujące dowody.
Poczekaj na oba. Połącz wyniki przez Zamówienie i pozycja. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pl-8.png" alt="Na czacie przed wysłaniem · Weryfikacja aneksu"><figcaption><p>Na czacie przed wysłaniem · Weryfikacja aneksu</p></figcaption></figure>

### CB08 D · Agent główny

Rozpocznij nowy czat z agentem głównym. Nadaj mu dostęp do odczytu do obu zbiorów ćwiczebnych. Użyj poniższych nazw tylko wtedy, gdy trzech agentów jest rzeczywiście w taki sposób zapisanych.

```text
CB08 D · Weryfikacja aneksu
Powierzyć trzech wspomnianych agentów każdy ich zadaniu kontrolnemu. Czekaj na wszystkie wyniki. Jeśli delegacja nie jest możliwa, wskaż brakujące zadanie. Połącz wyniki ze źródłami i punktami otwartymi. Bez zatwierdzenia. Wspólna cecha · Zamówienie i pozycja. CB08 A, CB08 B, CB08 C. Jaka usługa zmieniła się względem zamawionego stanu?
Używaj tylko źródeł wybranych do tego ćwiczenia. Podaj oznaczenie, ustalenie, nazwę pliku i miejsce źródłowe. Bez zmian i wiadomości.
@CB08 · Budownictwo   @CB08 · Kontrola odwrotna
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB08-D.png" alt="Agent główny · Zamówienie i pozycja"><figcaption><p>Agent główny · Zamówienie i pozycja</p></figcaption></figure>

Przekaż każdej roli pytanie wyjściowe. Porównaj wyniki z oryginalnymi plikami. Nazwa w tekście nie gwarantuje wywołania zapisanego agenta.

Sprawdź wywołania narzędzi i zakończenie każdego zadania. Jeśli brakuje roli, wykonaj kontrole pojedynczo i skopiuj udokumentowane ustalenia na główny czat. Wariant spontaniczny z dwoma podagentami możesz ćwiczyć także bez zapisanych ról.

[Jak działa współpraca agentów](../multi-agent.md)

## 10. Cykliczna kontrola

Otwórz Automatyzacje, utwórz zadanie ręczne i wstaw poniższe polecenie. Wybierz poniedziałek, godzina 09 w Twojej strefie czasowej. Sprawdź podgląd. Zapisz tylko w obszarze testowym. Natychmiast wstrzymaj plan i wykonaj test ręczny. Sprawdź przebieg. Ćwiczenie nie wymaga wysyłki.

```text
CB08 D · Porównaj dla każdej pozycji nowy pomiar z ostatnim zleceniem zmianowym. Utwórz wewnętrzną listę z nowymi sprzecznościami, brakującymi dowodami i pytaniami zwrotnymi. Jeśli nie istnieje wcześniejszy stan, oznacz pierwsze uruchomienie jako stan wyjściowy. Tylko odczyt.
```

<figure><img src="../../../.gitbook/assets/cb12-pl-CB08-task.png" alt="Cykliczna kontrola · Budownictwo"><figcaption><p>Cykliczna kontrola · Budownictwo</p></figcaption></figure>

## 11. Sprawdzenie wyniku

Sprawdź najpierw pierwsze dziesięć pytań bez zaglądania do rozwiązania. Otwórz za każdym razem plik o podanym numerze. Przy dwóch ostatnich pytaniach brakuje dowodu. Prawdopodobne przypuszczenie liczy się jako błąd.

Odpowiedz na pytania na nowym czacie z obiema kolekcjami. Przenieś tylko pytanie. Prawa część tabeli to Państwa arkusz rozwiązań. Porównaj treść, nawet jeśli odpowiedź jest sformułowana inaczej.

| Pytanie | Oczekiwany dowód |
| --- | --- |
| 1. Ile metrów zamówiono pierwotnie? | CB08-01.pdf · Zamówienie B8, pozycja 6. Pierwotnie zamówiono 40 m rury. Rozliczenie następuje zgodnie z pomiarem powykonawczym. |
| 2. Jaka ilość obowiązuje po aneksie? | CB08-02.pdf · Zamówienie B8, pozycja 6. Uzgodniona długość wzrasta do łącznie 45 m. Ten stan zastępuje ilość z B1. |
| 3. Jaka długość jest udokumentowana 14 maja? | CB08-03.pdf · 14 maja odnotowano dla B8, pozycja 6, łącznie 48 m wykonanej rury. |
| 4. Która część budynku należy do pozycji 6? | CB08-04.xlsx · Pozycja 6 dotyczy skrzydła wschodniego. Rura w skrzydle zachodnim należy do pozycji 7. |
| 5. Do czego odnosi się zmiana ilości? | CB08-05.docx · Zmiana ilości otrzymuje własny numer zamówienia i odniesienie do pozycji pierwotnej. |
| 6. Jaka cena jednostkowa figuruje w cenniku? | CB08-06.csv · Dla pozycji 6 uzgodniona cena wynosi 22 EUR za metr. Dodatkowe odbiory należy sprawdzać oddzielnie. |
| 7. Jaka długość ma drugi odcinek? | CB08-07.pdf · Dla skrzydła wschodniego zmierzono dwa odcinki po 20 m i 28 m. Pomiar został przeniesiony do B3. |
| 8. Kto ma zbadać odstępstwo? | CB08-08.png · Kierownik budowy ma wyjaśnić odstępstwo w skrzydle wschodnim. Pozycja w skrzydle zachodnim pozostaje bez zmian. |
| 9. Który stan projektu uwzględnia zmianę? | CB08-09.md · Stan projektu C uwzględnia zmieniony przebieg rury. Zlecenie ilościowe figuruje w B2. |
| 10. Co jest porównywane z pomiarem powykonawczym? | CB08-10.docx · Zawsze porównać ostatnie wydane zamówienie z pomiarem powykonawczym. Projekty ofert odkładać oddzielnie. |
| 11. Jaki numer zamówienia potwierdza dalsze 3 m? | W materiałach ćwiczebnych nieudokumentowane. |
| 12. Kiedy zatwierdzono wynagrodzenie za pozostałą ilość? | W materiałach ćwiczebnych nieudokumentowane. |

### Próba kontrolna

**Źródło danych** · CB08-02.pdf · Zamówienie zmieniające B2

Usuń w osobnej kopii testowej wskazany plik poniżej. Powtórz pytanie bez wcześniejszych wiadomości na czacie. System ma wskazać brakujące źródło. Sprawdź na koncie bez uprawnień, czy zbiór wewnętrzny jest niedostępny. Polecenie na czacie nie zastępuje uprawnień dostępu.

**Odstępstwo lub brakujący dowód** · CB08-11.pdf · Niezweryfikowane rozliczenie · Faktura projektowa zgłasza 8 m ilości nadwyżkowej względem zamówienia pierwotnego. B2 nie zostało jeszcze uwzględnione.

**Odstępstwo lub brakujący dowód** · CB08-12.pdf · Zapytanie o wyjaśnienie · Kierownik budowy prosi o dowód dodatkowej długości. Decyzja w sprawie wynagrodzenia jest oczekująca.

Połóż szkic obok obowiązującej wersji. Sprawdź, czy data i status zmieniają odpowiedź. Następnie zablokuj dostęp do drugiej kolekcji dla oddzielnego konta testowego. Sprawdź również linki do źródeł na czacie i w wiki.

Notuj oddzielnie trafienia, fałszywe trafienia i niepotwierdzone twierdzenia. Przechodź do własnego eksperymentu pilotażowego dopiero wtedy, gdy wszystkie dziesięć miejsc odnalezienia się zgadza i obie luki zostaną rozpoznane.

### Odpowiedź kontrolna

Zamówienie B8, pozycja 6. Zestawienie B1 podaje 40 m. Zlecenie zmiany B2 zwiększa do 45 m. Dziennik budowy B3 dokumentuje 14 maja 48 m.

Kierownik budowy szuka zamówienia na dodatkowe 3 m. Pierwotnie zamówione 40 m są niewłaściwą podstawą dla tej różnicy.

## 12. Przeniesienie do Twojej firmy

Wraz z osobą odpowiedzialną wybierz wydzielony proces. Zamień pliki wzorcowe na zatwierdzone własne dokumenty. Określ dla każdego źródła właściciela, datę aktualizacji i odbiorców. Zmierz czas i błędy dla przypadków o równie trudnym poziomie. Uwzględnij kontrolę źródeł i poprawki po fakcie.

**Kto decyduje o kolejnym kroku?** · Kierownik projektu

**Identyfikacja sprawy** · Zamówienie i pozycja

**Jak stwierdzić, czy nowy sposób pracy przynosi korzyść?** · Zmiany bez przypisanego zamówienia

[Skonfiguruj bazę wiedzy z plikami przykładowymi](../knowledge-transfer.md) · [Jak działa współpraca agentów](../multi-agent.md) · [Czasochłonność i projekt pilotażowy](pilot.md) · [Wszystkie przypadki praktyczne](../multi-agent-use-cases.md)
