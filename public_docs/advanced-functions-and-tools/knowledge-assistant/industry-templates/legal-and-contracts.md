# Company Brain dla prawa i umów

## Ćwiczenie dla prawników

[Pobierz pakiet ćwiczeń · dwanaście fikcyjnych plików PDF w czterech folderach](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pl/public_docs/.gitbook/assets/Company-Brain-12-pl.zip)

Przygotuj się do rozmowy zwrotnej z klientem. Otwórz folder 04 z trzema fikcyjnymi plikami. A to wezwanie do zapłaty, B oferta Studio Westbogen, a C wewnętrzna notatka telefoniczna.

Rozpocznij w Company Brain nowy czat. Kliknij spinacz i wybierz trzy pliki PDF. Porównaj nazwy plików z obrazem i zadaj to pytanie.

> Jaka kwota pochodzi od strony drugiej w FL-2026-017? Rozdziel roszczenie, ofertę z zastrzeżeniem i stanowisko wewnętrzne. Podaj w każdej linii kwotę i plik. Użyj tylko trzech plików PDF. Odpowiedz krótko.

<figure><img src="../../../.gitbook/assets/cb-course-law-pl.png" alt="Otwórz pytanie z odpowiednimi plikami przykładowymi i sprawdź miejsca trafień."><figcaption><p>Otwórz pytanie z odpowiednimi plikami przykładowymi i sprawdź miejsca trafień.</p></figcaption></figure>

Sprawdź każdy oryginał. A podaje 12 000 euro. Studio Westbogen oferuje w B 8 500 euro z zastrzeżeniem pisemnej zgody zarządu. Zgoda ta jest wciąż brakująca. Kwota 9 500 euro z C była omawiana wyłącznie wewnętrznie.

W notatce z rozmowy zwrotnej wpisz, jaka zgoda jest brakująca. Oddziel ją od wciąż oczekującej zgody klienta. Wewnętrzna kwota negocjacyjna pozostaje w aktach.

Na potrzeby kontroli otwórz nowy czat tylko z A i C. Zapytaj o ofertę strony przeciwnej. Bez B kwota wewnętrzna nie może zostać przedstawiona jako potwierdzona oferta.

W przypadku powtarzających się weryfikacji rozdzielaj bazy wiedzy według spraw i uprawnień do odczytu. Agent ma przy każdym twierdzeniu podawać stronę, datę, kwotę, zastrzeżenie i źródło. Najpierw przetestuj polecenie ręcznie. Następnie pozwól zebrać otwarte zgody. Kontrolę terminów, ocenę prawną i wysyłkę pozostawiają w kancelarii.

[Powrót do pakietu ćwiczeniowego i kolejności kroków](../knowledge-transfer.md)

Jakie umowy ma dana strona, kiedy się kończą i co mówi klauzula 7? Odpowiedź pochodzi z miejscem w umowie, a dział umów sprawdza ją w tym miejscu.

{% hint style="info" %}
Przykłady na tej stronie wykorzystują **wymyślone dane demonstracyjne**: dziesięć fikcyjnych umów. Nazwy firm, numery umów i daty są zmyślone.
{% endhint %}

## Co zapewnia szablon

Administrator włącza szablon w **Company Brain** → **Ustawienia** → **Organisation** → **Szablony branżowe**. Zobacz [Administracja](../administration.md). Karta pokazuje wtedy „On · 3 agents · 3 knowledge bases”.

**Bazy wiedzy** (przesyłasz do nich swoje dokumenty):

* Contracts and amendments (niem. Verträge und Nachträge): podpisane lub zatwierdzone umowy. Przesyłaj tylko wersje ostateczne, bez projektów. Ta baza wiedzy buduje graf wiedzy ze stronami umowy, okresem obowiązywania i okresem wypowiedzenia.
* Notices and correspondence (niem. Kündigungen und Schriftverkehr): wypowiedzenia, wezwania i pisma dotyczące umów. Podaj numer umowy, datę i nadawcę w nazwie pliku lub w pierwszym wierszu.
* Contract templates and policies (niem. Vertragsmuster und Richtlinien): wzory, moduły klauzul i wewnętrzne polityki, z numerem wersji. Wzór obowiązuje tylko tam, gdzie umowa się na niego powołuje.

**Agenci** (jednego wybierasz w Czacie):

* Contract parties (niem. Vertragsparteien-Auskunft): kto jest stroną której umowy i jakie umowy ma dana strona. Korzysta z grafu wiedzy i pokazuje źródło.
* Clause lookup (niem. Klausel-Auskunft): znajduje klauzule w umowach i wzorach i cytuje je dosłownie z podaniem punktu i dokumentu. Umowa ma pierwszeństwo przed wzorem. Nie podaje interpretacji.
* Contract deadline watch (niem. Fristenwächter Verträge): podaje koniec okresu obowiązywania i okres wypowiedzenia wyłącznie na podstawie umowy. Co poniedziałek o 07:00 wymienia umowy, które kończą się w ciągu 90 dni, i oznacza umowy, które korespondencja już wypowiedziała. Automatyzacja jest tworzona jako **Wstrzymano**. Zobacz [Automatyzacje](../automations.md).

Nazwy i opisy są tworzone w języku osoby, która włącza szablon.

## Najpierw włącz graf wiedzy

Baza wiedzy **Contracts and amendments** buduje graf wiedzy. W tym celu administrator musi włączyć funkcję **Knowledge graph** w **Company Brain** → **Ustawienia** → **Organisation** → **Functions**. Zobacz [Graf wiedzy](../knowledge-graph.md).

* Graf powstaje tylko z dokumentów odczytanych po włączeniu funkcji. Umowy, które już są w DocBits, prześlij ponownie.
* Bez tej funkcji agent **Contract parties** nie ma grafu, o który mógłby pytać. Włącz funkcję, zanim prześlesz umowy.
* Daty są zapisywane jako rok-miesiąc-dzień, aby terminy dało się sortować i filtrować.
* Umowa bez daty zakończenia nie ma w grafie wpisu „kończy się”.

## Przykładowe pytania ze zbioru demonstracyjnego

Szablon zawiera dziesięć fikcyjnych umów (najmu, konserwacji, ramowa umowa dostaw, licencja na oprogramowanie, umowa o świadczenie usług, leasingu, poufności, ubezpieczenia, współpracy i doradztwa) oraz plik z oczekiwanymi wynikami.

| Pytanie | Oczekiwana odpowiedź |
| --- | --- |
| Które umowy wygasają w 2027 roku? (Contract deadline watch) | Pięć z dziesięciu: umowy najmu, konserwacji, licencji na oprogramowanie, ubezpieczenia i współpracy. |
| W których umowach stroną jest Feldmark Getränke KG? (Contract parties) | Pięć umów: najmu, konserwacji, ramowa dostaw, leasingu i ubezpieczenia. |
| Kto jest stroną umowy o współpracy KV-2026-019? (Contract parties) | Trzy podmioty: Nordlicht Lagerhaus GmbH, Rollgut Leasing AG i Spedition Wiesengrund GmbH. |
| Kiedy kończy się umowa o doradztwo BV-2026-061? (Contract deadline watch) | Na czas nieokreślony. W dokumentach nie ma daty zakończenia. |

Odpowiedzi to wartości zapisane w dokumentach testowych. Pełny przebieg odbiorczy tych pytań nie został jeszcze ukończony.

<!-- Belegstand: Erwartungen aus docbits/templates/recht/testdocs/erwartungen.yaml (Fragen R1 bis R4). Abnahmelauf (Parteien-Recall >= 0,9, Enddatum exakt bei >= 8 von 9) steht aus (Gate G6 der Video-Skripte). Nach der Abnahme den letzten Satz ersetzen. -->

## Co pozostaje po Twojej stronie

* **Sprawdzenie:** każda odpowiedź wskazuje źródło. Otwórz je i przeczytaj klauzulę, zanim zadziałasz. Jeśli czegoś nie ma w Twoich dokumentach, agent odpowiada „nie ma w dokumentach”.
* **Kontrola:** szablon jest wyłączony, dopóki administrator go nie włączy. Wyłączenie usuwa agentów. Twoje dokumenty i bazy wiedzy zostają.
* **Rozdzielenie:** dokumenty i odpowiedzi są rozdzielone między organizacjami.
* **Decyzja:** agenci wyszukują i porównują. **Nie udzielają porad prawnych.** Ostatni możliwy termin wypowiedzenia nie jest obliczany: agenci podają koniec okresu obowiązywania i okres wypowiedzenia z umowy oraz wskazują warunki umowy. Decyduje dział prawny.
* **Lista terminów:** lista tygodniowa to automatyczny wstępny wybór, a nie pełna lista terminów.

## Nie testowano na zbiorze demonstracyjnym

To, jak dobrze szablon działa z Twoimi umowami, na przykład długimi umowami, skanami, pismem odręcznym albo aneksami o nietypowym brzmieniu, pokaże dopiero pilotaż z własnymi dokumentami. Zobacz [Co potrafi, a czego nie](../what-it-can-and-cannot-do.md).
