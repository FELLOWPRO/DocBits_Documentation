# 12 przykładów współpracy kilku agentów

Które zadanie pochłania czas zespołu w każdym tygodniu? Wybierz przypadek i wypróbuj go najpierw z danymi fikcyjnymi w zleceniu. Nie potrzebujesz do tego własnych plików.

## Jakie zadanie chcesz rozwiązać?

Wybierz poniżej swój obszar. Krótkie przypadki działają bezpośrednio na czacie. Na linkowanych stronach ćwiczeniowych znajdziesz pliki, role i pytania kontrolne do pracy z własnymi bazami wiedzy.

| Warsztat praktyczny | Pytanie | Miarę |
| --- | --- | --- |
| [Zakupy](multi-agent-use-cases/supplier-change.md) | Które komponenty musielibyśmy ponownie sprawdzić przy zmianie? | Artykuły bez odpowiedniego dowodu |
| [Utrzymanie ruchu](multi-agent-use-cases/maintenance-handover.md) | Która z dwóch wyglądających identycznie pomp została przebudowana? | Pytania zastępcy do czasu prawidłowego wyboru części |
| [Handel](multi-agent-use-cases/tender-check.md) | Którą pozycję nie możemy jeszcze zaoferować wiążąco? | Otwarte wymagania przed złożeniem oferty |
| [Serwis](multi-agent-use-cases/service-diagnosis.md) | Czy nowy błąd ma tę samą przyczynę co poprzedni? | Sprawy z udokumentowanym rozwiązaniem przy pierwszym kontakcie |
| [Kancelaria prawna](multi-agent-use-cases/legal-offers.md) | Jakie kwoty rzeczywiście zaoferowano? | Szkice błędnie zaklasyfikowane jako oferta |
| [Nieruchomości](multi-agent-use-cases/property-charges.md) | Jaka usługa została ujęta dwukrotnie? | Pozycje ujęte podwójnie do ponownej weryfikacji |
| [Kadry](multi-agent-use-cases/onboarding.md) | Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy? | Prawidłowo rozpoznane wyjątki w teście ślepym |
| [Budownictwo](multi-agent-use-cases/construction-changes.md) | Jaka usługa zmieniła się względem zamawionego stanu? | Zmiany bez przypisanego zamówienia |
| [Logistyka](multi-agent-use-cases/freight-handover.md) | Na którym punkcie przekazania udokumentowano pierwsze odchylenie? | Czas do pełnej teczki dokumentowej |
| [IT](multi-agent-use-cases/it-instructions.md) | Którą instrukcję stanowiskową musimy przerobić po aktualizacji? | Przestarzałe kroki po aktualizacji |
| [Jakość](multi-agent-use-cases/quality-check.md) | Czy działanie zapobiegające zostało sprawdzone przy następnym partii? | Działania bez udokumentowanej ponownej weryfikacji |
| [Obsługa klienta](multi-agent-use-cases/customer-promises.md) | Które zobowiązania z ostatniej rozmowy są wciąż otwarte? | Zobowiązania z niejasnym statusem |

[Wszystkie dwanaście pakietów ćwiczeniowych (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/Company-Brain-pl-144.zip) · [Czasochłonność i projekt pilotażowy](multi-agent-use-cases/pilot.md)

## Start z dwoma agentami

1. Otwórz nowy czat w Company Brain. Wybierz pod polem wprowadzania agenta do gruntownej analizy. Skopiuj całe zlecenie z przykładu do pola wprowadzania i wyślij je.
2. Otwórz wywołania narzędzi i sprawdź, czy oba zadania cząstkowe zostały zakończone. Dwa akapity same w sobie nie dowodzą delegacji. Jeśli funkcja jest niedostępna, uruchom obie weryfikacje w osobnych czatach i porównaj wyniki samodzielnie.

Zrzuty ekranu pokazują całe polecenie lub jego fragment. Skopiuj pełny tekst z bloku kodu. W przykładzie zmiany dostawcy znajdziesz też rzeczywistą odpowiedź ze środowiska testowego. Porównaj wyniki z odpowiedziami wzorcowymi. O zatwierdzeniu decyduje Twój zespół.

[Jak działa współpraca agentów](multi-agent.md) · [Skonfiguruj bazę wiedzy z plikami przykładowymi](knowledge-transfer.md)

## 1. Zakupy · Zmiana dostawcy

Które komponenty musielibyśmy ponownie sprawdzić przy zmianie?

**Dokumenty do testu praktycznego** · Lista części, zgłoszenie zmiany, lista zatwierdzeń

**Zlecenie do skopiowania**

```text
Które komponenty musielibyśmy ponownie sprawdzić przy zmianie?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Lista części S1 podaje D7/A. Zmiana S2 zastępuje D7/A przez D7/B. Zatwierdzenie S3 podaje tylko D7/A.
Agent A · Dopasuj stare i nowe numery artykułów. Oznacz niejasne dopasowania.
Agent B · Ustal, do którego numeru artykułu i rewizji odnosi się każde zatwierdzenie.
Poczekaj na oba. Połącz wyniki przez Artykuł i rewizja. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-1.png" alt="Zmiana dostawcy · Na czacie przed wysłaniem"><figcaption><p>Zmiana dostawcy · Na czacie przed wysłaniem</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-workshop-pl-13.png" alt="Pierwsza odpowiedź była po angielsku. Po prośbie o przetłumaczenie jej na język polski czat wyświetlił tę tabelę. Zatwierdzenie wymienia tylko D7/A."><figcaption><p>Pierwsza odpowiedź była po angielsku. Po prośbie o przetłumaczenie jej na język polski czat wyświetlił tę tabelę. Zatwierdzenie wymienia tylko D7/A.</p></figcaption></figure>

**Odpowiedź kontrolna** · Dla D7/B brakuje zatwierdzenia. Dział zakupów pyta o nową rewizję przed złożeniem zamówienia.

* Odpowiedzialny · Dział zakupów i kierownik jakości
* Miarę · Artykuły bez odpowiedniego dowodu

## 2. Utrzymanie ruchu · Zabezpieczenie wiedzy przed emeryturą

Która z dwóch wyglądających identycznie pomp została przebudowana?

**Dokumenty do testu praktycznego** · Protokół przekazania, książka serwisowa, lista części zamiennych

**Zlecenie do skopiowania**

```text
Która z dwóch wyglądających identycznie pomp została przebudowana?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Przekazanie H1 podaje P7-12 i P7-13. Książka serwisowa H2 odnotowuje przebudowę P7-13. Według H3 tylko przebudowana pompa potrzebuje D8 zamiast D7.
Agent A · Wyszukaj pseudonimy i powiązane numery seryjne. Wskaż przypadki wątpliwe.
Agent B · Przypisz do każdego numeru seryjnego ostatnią udokumentowaną przebudowę i odpowiednią część zamienną.
Poczekaj na oba. Połącz wyniki przez Numer seryjny. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-2.png" alt="Zabezpieczenie wiedzy przed emeryturą · Na czacie przed wysłaniem"><figcaption><p>Zabezpieczenie wiedzy przed emeryturą · Na czacie przed wysłaniem</p></figcaption></figure>

**Odpowiedź kontrolna** · P7-13 potrzebuje D8. Zastępca sprawdza numer seryjny na urządzeniu przed zamówieniem części.

* Odpowiedzialny · Kierownik zmiany
* Miarę · Pytania zastępcy do czasu prawidłowego wyboru części

## 3. Handel · Przetarg

Którą pozycję nie możemy jeszcze zaoferować wiążąco?

**Dokumenty do testu praktycznego** · Zestawienie usług, karty produktowe, aneksy

**Zlecenie do skopiowania**

```text
Którą pozycję nie możemy jeszcze zaoferować wiążąco?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Pozycja 14 wymaga zgodnie z T1 co najmniej 60 litrów na minutę. Karta produktowa T2 potwierdza 55 litrów na minutę. Aneks T3 zmienia tylko kolor.
Agent A · Wyodrębnij wszystkie wymagania obowiązkowe z numerem pozycji i jednostką.
Agent B · Wyszukaj w zatwierdzonych kartach produktowych udokumentowaną wartość i jednostkę.
Poczekaj na oba. Połącz wyniki przez Pozycja i jednostka. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-3.png" alt="Przetarg · Na czacie przed wysłaniem"><figcaption><p>Przetarg · Na czacie przed wysłaniem</p></figcaption></figure>

**Odpowiedź kontrolna** · Dla pozycji 14 brakuje 5 litrów na minutę. Dział handlu ustala alternatywę, zanim zobowiąże się do wydajności.

* Odpowiedzialny · Kierownik handlowca
* Miarę · Otwarte wymagania przed złożeniem oferty

## 4. Serwis · Reklamacja

Czy nowy błąd ma tę samą przyczynę co poprzedni?

**Dokumenty do testu praktycznego** · Zgłoszenia awarii, informacje o wersjach, raporty z wdrożeń

**Zlecenie do skopiowania**

```text
Czy nowy błąd ma tę samą przyczynę co poprzedni?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Zgłoszenie F1 raportuje E7 przy modelu M4 z wersją 3.2. Raport F2 opisuje E7 przy M4 z wersją 3.1 po uszkodzeniu kabla. Test dla 3.2 brakuje.
Agent A · Porównaj objawy, serię konstrukcyjną i stan oprogramowania. Traktuj podobieństwa jako wskazówki.
Agent B · Sprawdź, jakie działania udokumentowano przy dokładnie tym stanie i czy błąd powrócił.
Poczekaj na oba. Połącz wyniki przez Seria konstrukcyjna i wersja. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-4.png" alt="Reklamacja · Na czacie przed wysłaniem"><figcaption><p>Reklamacja · Na czacie przed wysłaniem</p></figcaption></figure>

**Odpowiedź kontrolna** · Kod błędu się zgadza. Dla nowszej wersji przyczyna jest nieustalona. Serwis żąda protokołu badania.

* Odpowiedzialny · Kierownik serwisu
* Miarę · Sprawy z udokumentowanym rozwiązaniem przy pierwszym kontakcie

## 5. Kancelaria prawna · Przygotowanie ugody

Jakie kwoty rzeczywiście zaoferowano?

**Dokumenty do testu praktycznego** · Pismo prawnika, projekt i notatka wewnętrzna dotyczące tej samej sprawy

**Zlecenie do skopiowania**

```text
Jakie kwoty rzeczywiście zaoferowano?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Akta L7 z 12 maja. Pismo L1 oferuje 8200 EUR pod zastrzeżeniem zgody. Szkic L2 podaje 9000 EUR. Notatka wewnętrzna L3 podaje 9500 EUR.
Agent A · Wypisz tylko stwierdzenia strony przeciwnej z kwotą, zastrzeżeniem, datą i lokalizacją.
Agent B · Przypisz każdą kwotę do źródła. Oddziel wewnętrzny zakres, szkic i otrzymane pismo.
Poczekaj na oba. Połącz wyniki przez Sygnatura akt i status dokumentu. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-5.png" alt="Przygotowanie ugody · Na czacie przed wysłaniem"><figcaption><p>Przygotowanie ugody · Na czacie przed wysłaniem</p></figcaption></figure>

**Odpowiedź kontrolna** · Tylko kwota 8200 EUR pochodzi z pisma drugiej strony. Kancelaria sprawdza warunek i nie ujawnia w odpowiedzi wewnętrznego limitu.

* Odpowiedzialny · Prawnik prowadzący sprawę
* Miarę · Szkice błędnie zaklasyfikowane jako oferta

## 6. Nieruchomości · Weryfikacja kosztów eksploatacyjnych

Jaka usługa została ujęta dwukrotnie?

**Dokumenty do testu praktycznego** · Umowa serwisowa, raporty konserwatora, faktury

**Zlecenie do skopiowania**

```text
Jaka usługa została ujęta dwukrotnie?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Budynek B w marcu. Umowa V1 zawiera dojazd dla serwisu W4. Raport V2 potwierdza W4. Faktura V3 dolicza dodatkowo 85 EUR za dojazd.
Agent A · Ustal dla każdego obiektu usługi zawarte w ryczałcie.
Agent B · Przypisz rozliczone usługi dodatkowe do raportów z realizacji.
Poczekaj na oba. Połącz wyniki przez Obiekt, okres i usługa. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-6.png" alt="Weryfikacja kosztów eksploatacyjnych · Na czacie przed wysłaniem"><figcaption><p>Weryfikacja kosztów eksploatacyjnych · Na czacie przed wysłaniem</p></figcaption></figure>

**Odpowiedź kontrolna** · Zarządca wyjaśnia z usługodawcą opłatę w wysokości 85 EUR za dojazd do W4. Przed ewentualnym obniżeniem kwoty trzeba sprawdzić, czy opłatę naliczono podwójnie.

* Odpowiedzialny · Zarządca nieruchomości
* Miarę · Pozycje ujęte podwójnie do ponownej weryfikacji

## 7. Kadry · Wdrożenie nowej pracownicy

Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy?

**Dokumenty do testu praktycznego** · Zweryfikowane przekazanie, instrukcja stanowiskowa, zanonimizowane przypadki wyjątkowe

**Zlecenie do skopiowania**

```text
Jak nowa pracownica może rozpoznać, że standardowa procedura nie wystarczy?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Instrukcja A1 pozwala na wysyłkę zastępczą po sprawdzeniu adresu. Przekazanie A2 wymaga konsultacji przy odchylnym adresie dostawy. Sprawa A3 podaje nowy adres dostawy.
Agent A · Utwórz normalne kroki z obowiązującej instrukcji stanowiskowej.
Agent B · Znajdź w protokołach spraw cechy, które wywołały pytanie zwrotne.
Poczekaj na oba. Połącz wyniki przez Krok procesu. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-7.png" alt="Wdrożenie nowej pracownicy · Na czacie przed wysłaniem"><figcaption><p>Wdrożenie nowej pracownicy · Na czacie przed wysłaniem</p></figcaption></figure>

**Odpowiedź kontrolna** · Nowa koleżanka rozpoznaje wyjątek i ustala adres przed wysyłką. Kierownik zespołu uzupełnia instrukcję po weryfikacji.

* Odpowiedzialny · Kierownik zespołu
* Miarę · Prawidłowo rozpoznane wyjątki w teście ślepym

## 8. Budownictwo · Weryfikacja aneksu

Jaka usługa zmieniła się względem zamawionego stanu?

**Dokumenty do testu praktycznego** · Zestawienie usług, zlecenie zmiany, dziennik budowy

**Zlecenie do skopiowania**

```text
Jaka usługa zmieniła się względem zamawionego stanu?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Zamówienie B8, pozycja 6. Zestawienie B1 podaje 40 m. Zlecenie zmiany B2 zwiększa do 45 m. Dziennik budowy B3 dokumentuje 14 maja 48 m.
Agent A · Wypisz pierwotnie zamówione ilości i zmienione pozycje osobno.
Agent B · Wyszukaj rzeczywiście udokumentowaną realizację z datą. Oznacz brakujące dowody.
Poczekaj na oba. Połącz wyniki przez Zamówienie i pozycja. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-8.png" alt="Weryfikacja aneksu · Na czacie przed wysłaniem"><figcaption><p>Weryfikacja aneksu · Na czacie przed wysłaniem</p></figcaption></figure>

**Odpowiedź kontrolna** · Kierownik budowy szuka zamówienia na dodatkowe 3 m. Pierwotnie zamówione 40 m są niewłaściwą podstawą dla tej różnicy.

* Odpowiedzialny · Kierownik projektu
* Miarę · Zmiany bez przypisanego zamówienia

## 9. Logistyka · Uszkodzenie transportowe

Na którym punkcie przekazania udokumentowano pierwsze odchylenie?

**Dokumenty do testu praktycznego** · Spis pakowy, list przewozowy, protokół przyjęcia towaru, opisy zdjęć

**Zlecenie do skopiowania**

```text
Na którym punkcie przekazania udokumentowano pierwsze odchylenie?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Przesyłka S9. Spis pakowy P1 podaje o 8:00 12 kartonów. List przewozowy P2 podaje o 9:00 12. Przyjęcie towaru P3 liczy o 14:00 11. Kontrola pośrednia brakuje.
Agent A · Utwórz oś czasu dla każdego numeru przesyłki z ilością i stanem.
Agent B · Sprawdź pierwsze odchylenie i wypisz wszystkie luki w łańcuchu przekazania. Nie wyciągaj wniosków o odpowiedzialności.
Poczekaj na oba. Połącz wyniki przez Numer przesyłki i punkt czasowy. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-9.png" alt="Uszkodzenie transportowe · Na czacie przed wysłaniem"><figcaption><p>Uszkodzenie transportowe · Na czacie przed wysłaniem</p></figcaption></figure>

**Odpowiedź kontrolna** · Pierwszy udokumentowany brak jednego kartonu pojawia się o 14:00. Dział logistyki prosi o potwierdzenie przekazania. Nie wiadomo, kiedy zaginął karton.

* Odpowiedzialny · Zespół reklamacji
* Miarę · Czas do pełnej teczki dokumentowej

## 10. IT · Zmiana wersji

Którą instrukcję stanowiskową musimy przerobić po aktualizacji?

**Dokumenty do testu praktycznego** · Release Notes, instrukcje wewnętrzne, oczyszczone zgłoszenia wsparcia

**Zlecenie do skopiowania**

```text
Którą instrukcję stanowiskową musimy przerobić po aktualizacji?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Wydanie R4 zmienia w uwadze I1 opcję Wysyłka natychmiastowa na Wysyłka bezpośrednia. Instrukcja I2 używa w kroku 3 Wysyłka natychmiastowa. Zgłoszenie I3 odsyła do kroku 3.
Agent A · Wypisz zmienione ustawienia z dotychczasową i nową nazwą.
Agent B · Wyszukaj instrukcje i zgłoszenia ze starymi nazwami. Wskaż każdy dotknięty krok.
Poczekaj na oba. Połącz wyniki przez Wersja i ustawienie. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-10.png" alt="Zmiana wersji · Na czacie przed wysłaniem"><figcaption><p>Zmiana wersji · Na czacie przed wysłaniem</p></figcaption></figure>

**Odpowiedź kontrolna** · Redakcja aktualizuje krok 3 i sprawdza odesłanie w zgłoszeniu wsparcia. Prosi nową osobę o znalezienie opcji.

* Odpowiedzialny · Produkt owner
* Miarę · Przestarzałe kroki po aktualizacji

## 11. Jakość · Powtarzające się odchylenie

Czy działanie zapobiegające zostało sprawdzone przy następnym partii?

**Dokumenty do testu praktycznego** · Protokoły badań, lista działań, raport następczy

**Zlecenie do skopiowania**

```text
Czy działanie zapobiegające zostało sprawdzone przy następnym partii?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Partia Q8, działanie M2. Raport Q1 wymaga wymiany filtra do 15 czerwca. Q2 zgłasza 12 czerwca jako zakończone. Dla partii następczej Q9 w Q3 brakuje pomiaru.
Agent A · Ustal dla każdego odchylenia uzgodnione działanie i termin docelowy.
Agent B · Wyszukaj w raporcie następczym dowód skuteczności. Sam wpis zamknięcia nie wystarcza.
Poczekaj na oba. Połącz wyniki przez Partia i ID działania. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-11.png" alt="Powtarzające się odchylenie · Na czacie przed wysłaniem"><figcaption><p>Powtarzające się odchylenie · Na czacie przed wysłaniem</p></figcaption></figure>

**Odpowiedź kontrolna** · Wymiana filtra jest udokumentowana. Dział zapewnienia jakości żąda pomiaru dla Q9, zanim potwierdzi skuteczność.

* Odpowiedzialny · Kierownik jakości
* Miarę · Działania bez udokumentowanej ponownej weryfikacji

## 12. Obsługa klienta · Przedłużenie umowy

Które zobowiązania z ostatniej rozmowy są wciąż otwarte?

**Dokumenty do testu praktycznego** · Protokół rozmowy, umowa, aneks, raport realizacji

**Zlecenie do skopiowania**

```text
Które zobowiązania z ostatniej rozmowy są wciąż otwarte?
Uruchom równolegle dwóch podagentów za pomocą spawn_agent. Korzystajcie tylko z tej wiadomości. Nie przeszukujcie baz wiedzy ani internetu.
Klient K4. Protokół K1 wspomina o życzeniu wsparcia codziennego. Aneks K2 potwierdza raporty tygodniowe. Dowód realizacji K3 zawiera tylko raport miesięczny.
Agent A · Odróżnij życzenie klienta, ustne stwierdzenie i pisemnie potwierdzone zobowiązanie.
Agent B · Sprawdź, do których pisemnych zobowiązań istnieje dowód realizacji.
Poczekaj na oba. Połącz wyniki przez Identyfikacja klienta i usługa. Podaj dowody i otwarte pytania. Tylko odczyt. Jeśli delegacja jest niemożliwa, powiedz to. Odpowiedz po polsku.
```

<figure><img src="../../.gitbook/assets/cb-workshop-pl-12.png" alt="Przedłużenie umowy · Na czacie przed wysłaniem"><figcaption><p>Przedłużenie umowy · Na czacie przed wysłaniem</p></figcaption></figure>

**Odpowiedź kontrolna** · Opiekun klienta pyta o raporty tygodniowe. Dla codziennego wsparcia istnieje tu tylko życzenie.

* Odpowiedzialny · Opiekun klienta
* Miarę · Zobowiązania z niejasnym statusem

## Od przykładu do własnej próby pilotażowej

Utwórz własną bazę wiedzy do testu. Umieść w niej tylko zatwierdzone dokumenty. Zastąp w zleceniu fikcyjne dane odwołaniem do tej kolekcji. Poproś o podanie pliku i lokalizacji dla każdego wyniku.

Usuń jeden dowód w kopii testowej. Czy luka zostanie wykryta? Porównaj też przypadek ze sprzecznymi danymi. Pozwól drugiej osobie sprawdzić stwierdzenia w oryginalnych dokumentach.

Zmierz minuty na przypadek przed i po teście, włącznie z weryfikacją źródeł i poprawkami. Przy 24 przypadkach miesięcznie i 15 zamiast 20 minut na przypadek zespół oszczędza 120 minut. To przykład obliczeniowy. Notuj też przeoczone wyjątki i fałszywe alarmy.

[Jak działa współpraca agentów](multi-agent.md) · [Skonfiguruj bazę wiedzy z plikami przykładowymi](knowledge-transfer.md)
