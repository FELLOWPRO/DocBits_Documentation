# Zadania i gdzie je znaleźć

Wszystko zaczyna się w kliencie DocBits w sekcji **Company Brain**. Karty u góry pokazują **Czat**, **Baza wiedzy**, **Agenty**, **Automatyzacje**, **Narzędzia**, **Przestrzeń współdzielona** i **Ustawienia**. Pytania zadajesz na karcie **Czat**, a dokumentami zarządzasz na karcie **Baza wiedzy**. Administrator włącza szablony branżowe na karcie **Ustawienia**. **Narzędzia** i **Przestrzeń współdzielona** nie są omówione w tej dokumentacji.

Ekrany zależą od języka użytkownika DocBits. Niektóre polecenia podano po angielsku. W Twojej wersji DocBits ich nazwy mogą się różnić. Nazwy baz wiedzy i agentów szablonu branżowego są tworzone w języku osoby, która włącza szablon (niemiecki lub angielski), i pozostają w tym języku.

<figure><img src="../../.gitbook/assets/cb-chat-start-pl.png" alt="Menu Company Brain z pozycjami Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space i Settings oraz pusty czat z polem wprowadzania i wyborem agenta Standard"><figcaption><p>Menu Company Brain i pusty czat.</p></figcaption></figure>

W kolumnie **Status** oznaczenie **Dostępne** wskazuje funkcję sprawdzoną w testach. **Ograniczone** oznacza, że obowiązują podane ograniczenia. Funkcje oznaczone jako **Niedostępne** są wyłączone lub nie są oferowane.

## Zadanie i ścieżka kliknięć

| Zadanie | Ścieżka kliknięć | Co się dzieje | Status |
| --- | --- | --- | --- |
| Włączenie Company Brain | Ustawienia → Moduł → Integracja Dokumentów → karta **Company Brain** (administrator) | W lewym menu pojawia się pozycja **Company Brain**. | Dostępne |
| Włączenie wyszukiwania internetowego (opcjonalnie) | Company Brain → Ustawienia → **Organisation** → **Functions** → **Web search** (administrator) | Asystent może przeszukiwać publiczny internet; domyślnie każdy tekst wyszukiwania wymaga Twojego potwierdzenia. Zobacz [Włączanie i kontrolowanie wyszukiwania internetowego](web-search-admin.md). | Ograniczone – wynik zależy od dostępnych źródeł |
| Użycie wyszukiwania internetowego w pytaniu | Company Brain → Czat → agent **Thorough** → zadaj pytanie wymagające informacji publicznych | Asystent proponuje tekst wyszukiwania; potwierdzasz go przyciskiem **Send**, chyba że administrator wyłączył potwierdzanie. Zobacz [Korzystanie z wyszukiwania internetowego w asystencie](web-search-use.md). | Ograniczone – wynik zależy od dostępnych źródeł |
| Włączenie szablonu branżowego | Company Brain → Ustawienia → **Organisation** → **Szablony branżowe** (administrator) | Tworzone są trzy bazy wiedzy i trzech agentów. | Dostępne |
| Włączenie uzgadniania jednostek miary (opcjonalnie) | Company Brain → Ustawienia → **Organisation** → **Functions** → **Unit of measure reconcile** (administrator) | Asystent może wyjaśnić różnice w jednostce, wielkości opakowania, ilości i cenie pojedynczej faktury względem zamówienia, przyjęcia towaru i konosamentu. Zobacz [Konfiguracja uzgadniania jednostek miary](uom-reconcile-setup.md). | Ograniczone: jedna faktura na pytanie, tylko odczyt |
| Włączenie czasu przetwarzania faktur (opcjonalnie) | Company Brain → Ustawienia → **Organisation** → **Functions** → **Invoice processing times** (administrator) | Asystent może wyjaśnić krok po kroku czas przetwarzania pojedynczej faktury. Zobacz [Konfiguracja czasu przetwarzania faktur](invoice-processing-times-setup.md). | Ograniczone: jedna faktura na pytanie |
| Zapytanie, dlaczego faktura została opłacona z opóźnieniem | Company Brain → Czat → agent **Thorough** → zadaj pytanie z numerem faktury lub identyfikatorem dokumentu | Otrzymujesz liczbę dni dla każdego etapu. Zobacz [Wyjaśnienie czasu przetwarzania faktur na czacie](invoice-processing-times.md). | Ograniczone: bez kwot, bez analizy wielu faktur |
| Zapytanie, dlaczego ilości lub jednostki na fakturze się nie zgadzają | Company Brain → Czat → agent **Thorough** → zadaj pytanie z numerem faktury, nazwą pliku lub identyfikatorem dokumentu | Otrzymujesz dokumenty dla każdej pozycji, przelicznik wraz ze źródłem oraz tolerancję. Zobacz [Wyjaśnienie różnic jednostek miary na czacie](uom-reconcile.md). | Ograniczone: jedna faktura na pytanie, bez zmian przeliczników |
| Zadanie pytania | Company Brain → Czat → wybierz agenta pod polem wprowadzania → wpisz pytanie | Otrzymujesz odpowiedź z odwołaniem do źródła. | Dostępne |
| Otwarcie źródła | Czat → kliknij odwołanie do źródła pod odpowiedzią | Dokument otwiera się po prawej stronie, ze stroną, na której znaleziono odpowiedź. | Dostępne; ograniczone dla Excela i obrazów |
| Rozpoczęcie nowej rozmowy | **New chat** (przycisk **+** obok listy czatów) | Pusta rozmowa bez wcześniejszej historii. | Dostępne |
| Utworzenie bazy wiedzy | Baza wiedzy → **Create Knowledge Base** | Wybierasz typ i indeksowanie oraz wpisujesz nazwę. | Dostępne |
| Przesłanie dokumentów | Baza wiedzy → otwórz bazę wiedzy → **Dodaj dokument** → **Prześlij dokument** | Pliki są odczytywane i stają się przeszukiwalne. | Dostępne; zdjęć nie sprawdzono ponownie |
| Przesłanie całego folderu | **Dodaj dokument** → **Prześlij folder** | Struktura folderów jest zachowana. | Ograniczone: przetestowano strukturę, okna wyboru nie |
| Wpisanie tekstu bezpośrednio | **Dodaj dokument** → **Edycja online** | Piszesz dokument w Markdown i publikujesz go przyciskiem **Publish**. | Dostępne |
| Dodanie dokumentów z DocBits | Otwórz bazę wiedzy → **From DocBits** | Wybierasz dokumenty DocBits i dodajesz je do bazy wiedzy. | Ograniczone: zobacz poniżej |
| Odczytanie statusu przetwarzania | Baza wiedzy → lista dokumentów, kolumna **Status** | Completed, Failed lub May be stuck; kliknięcie dokumentu pokazuje jego szczegóły i potok przetwarzania. | Dostępne |
| Ponowne przetworzenie dokumentu | Wybierz dokument → **Odbuduj dokument** | Dokument jest odczytywany ponownie. | Dostępne |
| Foldery i tagi | Baza wiedzy → drzewo folderów po lewej; **Add tags** w wierszu dokumentu | Dokumenty można sortować i filtrować. | Dostępne |
| Przenoszenie dokumentów między folderami | Wybierz dokumenty → **Przenieś do folderu** | Dokument zmienia folder bez ponownego odczytu. | Dostępne |
| Pobranie kilku dokumentów | Wybierz dokumenty → **Pobierz wybrane** | Otrzymujesz plik ZIP z oryginałami. | Dostępne |
| Edycja sekcji tekstu | Otwórz dokument → **View Chunks** → ołówek przy sekcji | Zmieniony tekst jest od razu używany w odpowiedziach. | Dostępne |
| Prowadzenie metadanych | Otwórz dokument → **Custom metadata** → ołówek | Do 20 własnych pól na dokument. | Dostępne |
| Śledzenie zmian | Baza wiedzy → symbol koła zębatego → **Management & Audit** → **Activity** | Lista utworzeń, przesłań i zmian z czasem i osobą. | Dostępne |
| Wyświetlanie obrazów z dokumentów | Baza wiedzy → karta **Gallery** | Pokazuje obrazy osadzone w dokumentach. | Ograniczone |
| Przegląd tygodniowy | Company Brain → **Automatyzacje** | Asystent przygotowuje przegląd dokumentów, które wkrótce wygasają. | Ograniczone |
| Kopiowanie bazy wiedzy | Funkcja **Copy** bazy wiedzy | Kopia jest tworzona w tle, wraz z folderami. | Ograniczone: ścieżki na ekranie nie sprawdzono osobno |
| Przenoszenie dokumentów między bazami wiedzy | – | Nie jest oferowane w zaznaczaniu wielokrotnym. | Niedostępne |
| Pobranie dokumentu z adresu internetowego | – | Import z adresu internetowego jest wyłączony. | Niedostępne |

## Włączanie Company Brain (administrator)

1. Otwórz **Ustawienia** → **Moduł** → **Integracja Dokumentów**.
2. Włącz **Company Brain**. Pozycja pojawi się w menu po lewej stronie. Funkcje Company Brain (wyszukiwanie internetowe, graf wiedzy i inne) ustawia się w **Company Brain** → **Ustawienia** → **Organisation** → **Functions**. Zobacz [Administracja](administration.md).

<figure><img src="../../.gitbook/assets/ka-module-card-pl-1231.png" alt="Przełącznik Company Brain przed włączeniem modułu"><figcaption><p>Włącz Company Brain przełącznikiem po prawej stronie.</p></figcaption></figure>

{% hint style="info" %}
Jeśli pozycji **Company Brain** brakuje w lewym menu, moduł nie jest włączony dla Twojej organizacji. Zapytaj administratora.
{% endhint %}

## Włączanie szablonu branżowego (administrator)

Otwórz **Company Brain** → **Ustawienia** → **Organisation** → **Szablony branżowe**. Szablony istnieją dla branż: budownictwo, chemia, elektrotechnika, handel, żywność, nauki przyrodnicze, budowa maszyn, prawo i umowy (Legal and contracts) oraz transport. Zobacz [Szablony branżowe](industry-templates/README.md), aby sprawdzić, co zapewnia każdy z nich.

<figure><img src="../../.gitbook/assets/cb-templates-pl.png" alt="Company Brain Ustawienia, sekcja Szablony branżowe: dziewięć kart z 3 agentami i 3 bazami wiedzy oraz przyciskiem Włączać"><figcaption><p>Sekcja Szablony branżowe z dziewięcioma szablonami.</p></figcaption></figure>

1. Otwórz kartę swojej branży i włącz ją przyciskiem **Włączać**. Karta pokazuje wtedy „On” oraz „3 agents · 3 knowledge bases”.
2. Prześlij dokumenty do baz wiedzy.
3. Aby wyłączyć szablon, wybierz **Switch off**. Agenci znikają; bazy wiedzy i dokumenty zostają. Ponowne włączenie nie tworzy duplikatów.

Kartę **Organisation** z sekcją **Szablony branżowe** widzą tylko administratorzy. Członkowie bez uprawnień administratora korzystają z czatu i istniejących agentów. **Ustawienia** zawierają także karty **Assistant**, **Chat history**, **Memory** i **Models**; poza kartą **Assistant** (zobacz [Zatwierdzenia i poziomy dostępu](approvals.md)) nie są tu omówione.

## Zadawanie pytania i otwieranie źródła

Otwórz **Czat**. Pod polem wprowadzania przycisk pokazuje wybranego agenta; domyślnie jest to **Standard**. Wybierz agenta w sekcji **Custom Agents**, aby użyć asystenta z szablonu branżowego. Bazy wiedzy tego asystenta pojawią się wtedy jako znaczniki nad polem wprowadzania. Wpisz pytanie i wyślij je. [Wybór odpowiedniego agenta](choose-the-right-agent.md) wyjaśnia, czym różnią się wbudowani agenci.

<figure><img src="../../.gitbook/assets/cb-agent-picker-pl.png" alt="Wybór agenta pod polem wprowadzania czatu z nagłówkiem Select Agent i listą Custom Agents"><figcaption><p>Wybierz agenta: najpierw wbudowani, potem custom agents z Twoich szablonów.</p></figcaption></figure>

Każda odpowiedź z miejscem pochodzenia pokazuje pod tekstem odwołanie do źródła. Kliknięcie otwiera podgląd po prawej stronie. Pokazuje dokument, jego bazę wiedzy i stronę, na której znaleziono odpowiedź. W naszych testach PDF, zeskanowany PDF, Word, Markdown i tekst pokazywały miejsce, w którym znaleziono odpowiedź.

<figure><img src="../../.gitbook/assets/cb-chat-answer-pl.png" alt="Odpowiedź na czacie na pytanie o zlecenie zmiany z ilością dodatkową i ceną jednostkową oraz odwołaniem do źródła pod tekstem"><figcaption><p>Odpowiedź z odwołaniem do źródła.</p></figcaption></figure>

* **Excel:** plik się otwiera, ale wiersz nie jest podświetlony. Podgląd pokazuje komunikat „Could not pinpoint the cited passage; the original is open”.
* **Obrazy i zdjęcia:** podgląd pokazuje obraz. Tekst wewnątrz nie jest potwierdzony („exact text not confirmed”).
* Odwołania do źródeł mogą pojawić się także przy odpowiedzi „nie ma w dokumentach”. Wymieniają dokumenty, które asystent sprawdził; nie są dowodem wartości.
* **Bądź precyzyjny**, na przykład podając numer dokumentu. Jeśli zapytasz o numer, który nie istnieje, asystent odpowie „nie ma w dokumentach” zamiast podać wartość podobnego numeru.

## Przesyłanie dokumentów i odczyt statusu

Baza wiedzy pokazuje dokumenty na liście z nazwą, tagami i statusem. **Dodaj dokument** otwiera menu z pozycjami **Prześlij dokument**, **Prześlij folder** i **Edycja online**.

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-pl.png" alt="Lista baz wiedzy z opisem i liczbą dokumentów na każdej karcie"><figcaption><p>Bazy wiedzy Twojej organizacji.</p></figcaption></figure>

Jeśli pracujesz w widoku **CROSS**, kliknij **Dodaj dokument** i przejdź do podorganizacji, do której należy baza wiedzy. Kliknij ponownie **Dodaj dokument**, aby otworzyć menu.

<figure><img src="../../.gitbook/assets/ka-add-document-menu-pl-1231.png" alt="Menu przesyłania pliku lub folderu i tworzenia dokumentu online"><figcaption><p>Wybierz plik lub folder albo napisz dokument online.</p></figcaption></figure>

1. Baza wiedzy → otwórz bazę wiedzy → **Dodaj dokument** → **Prześlij dokument**.
2. Wybierz pliki. Na stronie potwierdzenia możesz ustawić tagi i opcje, na przykład czy tworzone jest podsumowanie. Następnie wybierz **Upload and parse**.
3. Panel przesyłania pokazuje liczniki („Parsing 0 of 7”) i stany pośrednie („Waiting to parse”, „Generating summary...”, „Searchable, still optimizing”, „Done”). Możesz opuścić stronę; przetwarzanie trwa dalej.

Uwagi o plikach:

* Ekran podaje maksymalny rozmiar **50 MB na plik** dla PDF, formatów biurowych, tekstu i Markdown. Plików o takim rozmiarze nie testowaliśmy.
* W naszych testach odczytano PDF, zeskanowany PDF, Word, Excel, Markdown, tekst i zdjęcia. Pliki e-mail (.eml) i pliki XML są odrzucane, podobnie jak puste pliki.
* Ponowne przesłanie tego samego pliku jest odrzucane; istniejący plik pozostaje bez zmian.
* **Zdjęcia:** odczyt zdjęcia jako tekstu działał w naszych testach. Przesyłanie zdjęcia na ekranie było blokowane we wcześniejszych wersjach testowych, dopóki nie włączono przetwarzania obrazów („Multimodal”) i nie wybrano modelu. Nie sprawdzaliśmy tego ponownie w bieżącej wersji.

### Status

| Wyświetlane | Znaczenie | Co zrobić |
| --- | --- | --- |
| Zakończony | Odczytany i przeszukiwalny. | Nic. |
| Failed | Przetwarzanie się nie powiodło; komunikat jest widoczny na karcie. | Wybierz dokument → **Odbuduj dokument**. Jeśli znów się nie powiedzie, zobacz [Rozwiązywanie problemów](troubleshooting.md). |
| May be stuck | Od pewnego czasu brak postępu. | Otwórz potok przetwarzania, wybierz **Stop parsing**, a następnie **Odbuduj dokument**. Bez działania dokument po pewnym czasie zostanie automatycznie ustawiony jako Failed. |

Kliknij dokument, aby zobaczyć jego szczegóły: **Basic info**, **Custom metadata**, **Summary** oraz **File Content** z **Preview** i **View Chunks**. U góry szczegółów dokumentu kliknij ikonę wykresu (**Wyświetl ślad**). Na osi czasu sprawdzisz czas trwania każdego etapu. Najedź na ikonę informacji, aby zobaczyć ustawienia użyte podczas tego przetwarzania.

<figure><img src="../../.gitbook/assets/ka-processing-pipeline-pl-1231.png" alt="Oś czasu przetwarzania dokumentu i ustawienia analizy"><figcaption><p>W tym przykładzie generowanie podsumowania jest włączone.</p></figcaption></figure>

Gdy wykryte zostanie zatrzymanie, pojawia się komunikat: „No progress for N minutes; this may be stuck”. Gdy zatrzymanie kończy się automatycznie, komunikat błędu brzmi „task stuck in processing…”. Użyj **Odbuduj dokument**, aby spróbować ponownie. Te komunikaty widzieliśmy we wcześniejszych wersjach testowych.

## Dodawanie dokumentów z DocBits

Użyj **From DocBits** obok **Dodaj dokument**, aby dodać dokumenty, które DocBits już przechowuje, na przykład faktury, bez ponownego przesyłania. Panel „Add documents from DocBits” wyświetla Twoje dokumenty DocBits z polem wyszukiwania, licznikiem („0 of 20 selected”) i przyciskiem **Add N documents**. Poniżej „Copies from DocBits in this knowledge base” wymienia to, co dodano wcześniej.

{% hint style="warning" %}
Każdy, kto może otworzyć tę bazę wiedzy, może czytać treść dodanych przez Ciebie dokumentów, nawet jeśli nie może ich otworzyć w DocBits. Dodawaj tylko dokumenty, które mogą widzieć wszyscy czytelnicy bazy wiedzy.
{% endhint %}

Status: przekazanie dokumentów DocBits zweryfikowaliśmy przez interfejs dla programistów (API) i widzieliśmy panel wyboru na ekranie. W naszych kontrolach nie dodawaliśmy dokumentów przez panel.

## Tworzenie bazy wiedzy

Baza wiedzy → **Create Knowledge Base**. Wybierasz:

* **Content type:** Documents lub FAQ.
* **Indexing (Indexing Strategy):** „RAG Search” do przeszukiwania dokumentów, „Wiki” dla powiązanych stron wiki. Graf wiedzy jest osobnym ustawieniem (**Knowledge Graph**).
* **Images:** **Image Processing** określa, jak przetwarzane są obrazy wewnątrz dokumentów.

Aby otworzyć ustawienia istniejącej bazy wiedzy, użyj symbolu koła zębatego obok kart **Documents** i **Gallery**. Ustawienia są pogrupowane jako **Basic Information**, **Indexing & Parsing** (Parser Engine, Chunking Settings, Image Processing, Knowledge Graph, Advanced Settings), **Publishing** (Sharing) i **Management & Audit** (Activity).

Modele do osadzania, podsumowania i przetwarzania obrazów są predefiniowane; nie wybierasz modelu osadzania. Indeksowanie możesz zmienić, gdy baza wiedzy jest pusta, ale nie później („The indexing strategy cannot be changed once the knowledge base contains content”).

{% hint style="warning" %}
**Zapisywanie rozmiaru sekcji:** w naszych testach zapisanie rozmiaru sekcji (**Chunking Settings**) przyciskiem **Save and Close** nie działało niezawodnie: zmiana nie wchodziła w życie, a istniejące ustawienia mogły zostać zresetowane. Nie sprawdzaliśmy tego ponownie w bieżącej wersji. Sprawdź wartości po zapisaniu i nie zmieniaj ich bez potrzeby.
{% endhint %}

## Foldery i tagi

* **Drzewo folderów** znajduje się po lewej stronie w bazie wiedzy. Przenoś dokumenty przyciskiem **Przenieś do folderu**; nie są one odczytywane ponownie.
* Przeniesienie folderu do jego własnego podfolderu jest odrzucane. Zmianę nazwy, przenoszenie i scalanie folderów testowaliśmy przez interfejs dla programistów (API), nie osobno na ekranie.
* **Tagi:** użyj **Add tags** w wierszu dokumentu albo zaznacz kilka dokumentów i wybierz **Etykieta partii**. Uwaga: **Batch Tag zastępuje istniejące tagi** zaznaczonych dokumentów.
* Filtrowanie według kilku tagów pokazuje dokumenty, które mają dowolny z tych tagów (OR).
* Automatyczne tagi (Auto-Tag, maksymalnie 3 na dokument) są opcjonalne, domyślnie wyłączone i dotyczą tylko dokumentów przetworzonych po ich włączeniu.

## Zaznaczanie kilku dokumentów

Zaznaczaj dokumenty polami wyboru. Pasek na dole pokazuje, ile jest zaznaczonych, oraz akcje **Pobierz wybrane**, **Odbuduj dokument**, **Etykieta partii**, **Przenieś do folderu** i **Usuń wybrane**.

<figure><img src="../../.gitbook/assets/ka-multi-select-pl-1231.png" alt="Pasek działań dla dwóch zaznaczonych dokumentów"><figcaption><p>Sprawdź liczbę zaznaczonych dokumentów przed wykonaniem operacji zbiorczej.</p></figcaption></figure>

{% hint style="warning" %}
**Usuń wybrane** usuwa zaznaczone dokumenty. Sprawdź zaznaczenie, zanim potwierdzisz.
{% endhint %}

## Edycja sekcji tekstu

W dokumencie **View Chunks** pokazuje sekcje tekstu. Każda sekcja ma ołówek, historię i przełącznik. Po zapisaniu sekcja jest indeksowana ponownie, a odpowiedzi korzystają z nowego tekstu. Wcześniejsze wersje pozostają w historii i można je przywrócić. Jeśli dwie osoby edytują tę samą sekcję jednocześnie, druga osoba otrzymuje komunikat o konflikcie („Chunk was modified by another user”) i musi ponownie załadować stronę. Po zmianie możesz wygenerować podsumowanie dokumentu ponownie lub wpisać je ręcznie.

## Metadane

Każdy dokument może mieć do 20 własnych pól (widoczne jako „20/20”). 21. pole jest odrzucane.

## Kopiowanie, przenoszenie i pobieranie

* **Kopiowanie bazy wiedzy** odbywa się w tle i obejmuje dokumenty oraz foldery. Kopia ma tę samą nazwę co oryginał; zmień ją, aby można było je odróżnić.
* **Pobieranie zbiorcze:** pobierać mogą tylko role z prawem edycji (Contributor i wyższe); Viewer nie może. Plik ZIP zachowuje oryginalne nazwy plików.
* Nie testowaliśmy pobierania więcej niż 200 dokumentów ani bardzo dużych wolumenów.

## Wiki, graf wiedzy i galeria

* **Gallery** (karta obok **Documents**): pokazuje obrazy **osadzone w dokumentach** (na przykład w PDF lub Word), pod warunkiem że przetwarzanie obrazów jest włączone. Zdjęcia przesłane osobno się tam nie pojawiają; są odczytywane przez rozpoznawanie tekstu i dostępne w pytaniach. Opisy obrazów były puste w naszych testach („No caption”).
* **Wiki i graf wiedzy:** agent **Ekspert grafu wiedzy** wskazuje powiązane dokumenty ze źródłami, na przykład które raporty odwołują się do listu przewozowego. Szablon branżowy Legal and contracts buduje graf dla swojej bazy wiedzy **Contracts and amendments**. Zobacz [Graf wiedzy](knowledge-graph.md).

## Przegląd tygodniowy (Automations)

**Automatyzacje** wyświetla jeden tygodniowy harmonogram dla każdego szablonu branżowego („Every Mon at 07:00”). Każdy harmonogram zaczyna jako **Paused**. Stojący za nim asystent zestawia, co wkrótce wygaśnie według Twoich dokumentów, z miejscem pochodzenia i uwagą, gdy brakuje daty. W naszych testach przegląd uruchomiony ręcznie zakończył się powodzeniem w ośmiu z dziewięciu branż.

<figure><img src="../../.gitbook/assets/cb-automations-pl.png" alt="Lista Automatyzacji z harmonogramami tygodniowymi, każdy „Co pon. o 07:00” i oznaczony „Wstrzymano”"><figcaption><p>Tygodniowe harmonogramy szablonów branżowych, wszystkie wstrzymane.</p></figcaption></figure>

Ograniczenia: wynik pojawia się w historii asystenta; nie ma dostarczania e-mailem. Nie testowaliśmy osobno uruchamiania z ekranu **Automatyzacje**. Sprawdziliśmy wynik pod kątem powodzenia i formy, a nie poprawność każdego wiersza.

## Role

* **Administrator:** włącza i wyłącza moduł oraz szablony branżowe.
* **Contributor (domyślna rola członków):** przesyła, edytuje i usuwa własne bazy wiedzy oraz tworzy nowe.
* **Viewer:** czyta i zadaje pytania. Przesyłanie, edycja, usuwanie, tworzenie i pobieranie są dla Viewerów zablokowane i nieoferowane na ekranie.

Te zasady ról pochodzą z naszych testów na osobnej instalacji testowej; nie testowaliśmy ich ponownie w bieżącym środowisku deweloperskim.

Zobacz też: [Rozwiązywanie problemów](troubleshooting.md) oraz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md).
