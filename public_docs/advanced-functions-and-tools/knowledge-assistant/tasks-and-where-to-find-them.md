# Zadania i gdzie je znaleźć

Wszystko zaczyna się w kliencie DocBits w sekcji **Company Brain**. Karty u góry pokazują **Chat**, **Knowledge Base**, **Agents**, **Automations**, **Toolbox**, **Shared Space** i **Settings** (w interfejsie polskim: **Czat**, **Baza wiedzy**, **Agenty**, **Automatyzacje**, **Narzędzia**, **Przestrzeń współdzielona** i **Ustawienia**). Pytania zadajesz w **Chat**, dokumentami zarządzasz w **Knowledge Base**, a szablony branżowe włącza administrator w **Settings**. **Toolbox** i **Shared Space** nie są omówione w tej dokumentacji.

Ekrany zależą od języka użytkownika DocBits. Sprawdziliśmy język angielski i niemiecki; poniższe nazwy są angielskie, dokładnie takie, jak na ekranie. Tam, gdzie interfejs polski ma własną nazwę (na przykład **Ustawienia** i **Szablony branżowe**), podajemy ją w treści. Nazwy baz wiedzy i agentów szablonu branżowego są tworzone w języku osoby, która włącza szablon (niemiecki lub angielski), i pozostają w tym języku.

<figure><img src="../../.gitbook/assets/cb-chat-start-pl.png" alt="Menu Company Brain z pozycjami Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space i Settings oraz pusty czat z polem wprowadzania i wyborem agenta Quick Answer"><figcaption><p>Menu Company Brain i pusty czat.</p></figcaption></figure>

Kolumna Status: **Available** (dostępne) działa w naszych testach. **Limited** (ograniczone) działa z podanym ograniczeniem. **Not available** (niedostępne) jest celowo wyłączone lub nieoferowane.

## Zadanie i ścieżka kliknięć

| Zadanie | Ścieżka kliknięć | Co się dzieje | Status |
| --- | --- | --- | --- |
| Włączenie Company Brain | Settings → Module → Document Integration → karta **Company Brain** (administrator) | W lewym menu pojawia się pozycja **Company Brain**. | Available |
| Włączenie wyszukiwania internetowego (opcjonalnie) | Company Brain → Ustawienia → **Organisation** → **Functions** → **Web search** (administrator) | Asystent może przeszukiwać publiczny internet; domyślnie każdy tekst wyszukiwania wymaga Twojego potwierdzenia. Zobacz [Włączanie i kontrolowanie wyszukiwania internetowego](web-search-admin.md). | Limited: best effort |
| Użycie wyszukiwania internetowego w pytaniu | Company Brain → Chat → agent **Smart Reasoning** → zadaj pytanie wymagające informacji publicznych | Asystent proponuje tekst wyszukiwania; potwierdzasz go przyciskiem **Send**, chyba że administrator wyłączył potwierdzanie. Zobacz [Korzystanie z wyszukiwania internetowego w asystencie](web-search-use.md). | Limited: best effort |
| Włączenie szablonu branżowego | Company Brain → Ustawienia → **Organisation** → **Szablony branżowe** (administrator) | Tworzone są trzy bazy wiedzy i trzech agentów. | Available |
| Włączenie uzgadniania jednostek miary (opcjonalnie) | Company Brain → Ustawienia → **Organisation** → **Functions** → **Unit of measure reconcile** (administrator) | Asystent może wyjaśnić różnice w jednostce, wielkości opakowania, ilości i cenie pojedynczej faktury względem zamówienia, przyjęcia towaru i konosamentu. Zobacz [Konfiguracja uzgadniania jednostek miary](uom-reconcile-setup.md). | Limited: jedna faktura na pytanie, tylko odczyt |
| Włączenie czasu przetwarzania faktur (opcjonalnie) | Company Brain → Ustawienia → **Organisation** → **Functions** → **Invoice processing times** (administrator) | Asystent może wyjaśnić krok po kroku czas przetwarzania pojedynczej faktury. Zobacz [Konfiguracja czasu przetwarzania faktur](invoice-processing-times-setup.md). | Limited: jedna faktura na pytanie |
| Zapytanie, dlaczego faktura została opłacona z opóźnieniem | Company Brain → Chat → agent **Smart Reasoning** → zadaj pytanie z numerem faktury lub identyfikatorem dokumentu | Otrzymujesz liczbę dni dla każdego etapu. Zobacz [Wyjaśnienie czasu przetwarzania faktur na czacie](invoice-processing-times.md). | Limited: bez kwot, bez analizy wielu faktur |
| Zapytanie, dlaczego ilości lub jednostki na fakturze się nie zgadzają | Company Brain → Chat → agent **Smart Reasoning** → zadaj pytanie z numerem faktury, nazwą pliku lub identyfikatorem dokumentu | Otrzymujesz dokumenty dla każdej pozycji, przelicznik wraz ze źródłem oraz tolerancję. Zobacz [Wyjaśnienie różnic jednostek miary na czacie](uom-reconcile.md). | Limited: jedna faktura na pytanie, bez zmian przeliczników |
| Zadanie pytania | Company Brain → Chat → wybierz agenta pod polem wprowadzania → wpisz pytanie | Otrzymujesz odpowiedź z odwołaniem do źródła. | Available |
| Otwarcie źródła | Chat → kliknij odwołanie do źródła pod odpowiedzią | Dokument otwiera się po prawej stronie, ze stroną, na której znaleziono odpowiedź. | Available; ograniczone dla Excela i obrazów |
| Rozpoczęcie nowej rozmowy | **New chat** (przycisk **+** obok listy czatów) | Pusta rozmowa bez wcześniejszej historii. | Available |
| Utworzenie bazy wiedzy | Knowledge Base → **Create Knowledge Base** | Wybierasz typ i indeksowanie oraz wpisujesz nazwę. | Available |
| Przesłanie dokumentów | Knowledge Base → otwórz bazę wiedzy → **Add Document** → **Upload Document** | Pliki są odczytywane i stają się przeszukiwalne. | Available; zdjęć nie sprawdzono ponownie |
| Przesłanie całego folderu | **Add Document** → **Upload Folder** | Struktura folderów jest zachowana. | Limited: przetestowano strukturę, okna wyboru nie |
| Wpisanie tekstu bezpośrednio | **Add Document** → **Online Edit** | Piszesz dokument w Markdown i publikujesz go przyciskiem **Publish**. | Available |
| Dodanie dokumentów z DocBits | Otwórz bazę wiedzy → **From DocBits** | Wybierasz dokumenty DocBits i dodajesz je do bazy wiedzy. | Limited: zobacz poniżej |
| Odczytanie statusu przetwarzania | Baza wiedzy → lista dokumentów, kolumna **Status** | Completed, Failed lub May be stuck; kliknięcie dokumentu pokazuje jego szczegóły i potok przetwarzania. | Available |
| Ponowne przetworzenie dokumentu | Wybierz dokument → **Rebuild Document** | Dokument jest odczytywany ponownie. | Available |
| Foldery i tagi | Baza wiedzy → drzewo folderów po lewej; **Add tags** w wierszu dokumentu | Dokumenty można sortować i filtrować. | Available |
| Przenoszenie dokumentów między folderami | Wybierz dokumenty → **Move to folder** | Dokument zmienia folder bez ponownego odczytu. | Available |
| Pobranie kilku dokumentów | Wybierz dokumenty → **Download selected** | Otrzymujesz plik ZIP z oryginałami. | Available |
| Edycja sekcji tekstu | Otwórz dokument → **View Chunks** → ołówek przy sekcji | Zmieniony tekst jest od razu używany w odpowiedziach. | Available |
| Prowadzenie metadanych | Otwórz dokument → **Custom metadata** → ołówek | Do 20 własnych pól na dokument. | Available |
| Śledzenie zmian | Baza wiedzy → symbol koła zębatego → **Management & Audit** → **Activity** | Lista utworzeń, przesłań i zmian z czasem i osobą. | Available |
| Wyświetlanie obrazów z dokumentów | Baza wiedzy → karta **Gallery** | Pokazuje obrazy osadzone w dokumentach. | Limited |
| Przegląd tygodniowy | Company Brain → **Automations** | Asystent przygotowuje przegląd dokumentów, które wkrótce wygasają. | Limited |
| Kopiowanie bazy wiedzy | Funkcja **Copy** bazy wiedzy | Kopia jest tworzona w tle, wraz z folderami. | Limited: ścieżki na ekranie nie sprawdzono osobno |
| Przenoszenie dokumentów między bazami wiedzy | – | Nie jest oferowane w zaznaczaniu wielokrotnym. | Not available |
| Pobranie dokumentu z adresu internetowego | – | Import z adresu internetowego jest wyłączony. | Not available |

## Włączanie Company Brain (administrator)

1. Otwórz **Settings** → **Module** → **Document Integration**.
2. Znajdź kartę **Company Brain** i włącz ją. Karta zawiera opis: „Chat with your documents. Answers cite their sources. Includes knowledge bases, agents and automations.” oraz „After you switch this on, Company Brain appears in the left menu.” Funkcje Company Brain (wyszukiwanie internetowe, graf wiedzy i inne) ustawia się w **Company Brain** → **Ustawienia** → **Organisation** → **Functions**. Zobacz [Administracja](administration.md).

<figure><img src="../../.gitbook/assets/ka-module-card-en.png" alt="Settings, Module, Document Integration: karta Company Brain z opisem i włączonym przełącznikiem"><figcaption><p><em>Ilustracja · angielski</em> — Karta Company Brain w sekcji Document Integration.</p></figcaption></figure>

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

Otwórz **Chat**. Pod polem wprowadzania przycisk pokazuje wybranego agenta; domyślnie jest to **Quick Answer**. Wybierz agenta w sekcji **Custom Agents**, aby użyć asystenta z szablonu branżowego. Bazy wiedzy tego asystenta pojawią się wtedy jako znaczniki nad polem wprowadzania. Wpisz pytanie i wyślij je. [Wybór odpowiedniego agenta](choose-the-right-agent.md) wyjaśnia, czym różnią się wbudowani agenci.

<figure><img src="../../.gitbook/assets/cb-agent-picker-pl.png" alt="Wybór agenta pod polem wprowadzania czatu z nagłówkiem Select Agent i listą Custom Agents"><figcaption><p>Wybierz agenta: najpierw wbudowani, potem custom agents z Twoich szablonów.</p></figcaption></figure>

Każda odpowiedź z miejscem pochodzenia pokazuje pod tekstem odwołanie do źródła. Kliknięcie otwiera podgląd po prawej stronie. Pokazuje dokument, jego bazę wiedzy i stronę, na której znaleziono odpowiedź. W naszych testach PDF, zeskanowany PDF, Word, Markdown i tekst pokazywały miejsce, w którym znaleziono odpowiedź.

<figure><img src="../../.gitbook/assets/cb-chat-answer-pl.png" alt="Odpowiedź na czacie na pytanie o zlecenie zmiany z ilością dodatkową i ceną jednostkową oraz odwołaniem do źródła pod tekstem"><figcaption><p>Odpowiedź z odwołaniem do źródła.</p></figcaption></figure>

* **Excel:** plik się otwiera, ale wiersz nie jest podświetlony. Podgląd pokazuje komunikat „Could not pinpoint the cited passage; the original is open”.
* **Obrazy i zdjęcia:** podgląd pokazuje obraz. Tekst wewnątrz nie jest potwierdzony („exact text not confirmed”).
* Odwołania do źródeł mogą pojawić się także przy odpowiedzi „nie ma w dokumentach”. Wymieniają dokumenty, które asystent sprawdził; nie są dowodem wartości.
* **Bądź precyzyjny**, na przykład podając numer dokumentu. Jeśli zapytasz o numer, który nie istnieje, asystent odpowie „nie ma w dokumentach” zamiast podać wartość podobnego numeru.

## Przesyłanie dokumentów i odczyt statusu

Baza wiedzy pokazuje dokumenty na liście z nazwą, tagami i statusem. **Add Document** otwiera menu z pozycjami **Upload Document**, **Upload Folder** i **Online Edit**.

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-pl.png" alt="Lista baz wiedzy z opisem i liczbą dokumentów na każdej karcie"><figcaption><p>Bazy wiedzy Twojej organizacji.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-add-document-menu-en.png" alt="Lista dokumentów bazy wiedzy z otwartym menu Add Document z pozycjami Upload Document, Upload Folder i Online Edit"><figcaption><p><em>Ilustracja · angielski</em> — Menu Add Document.</p></figcaption></figure>

1. Knowledge Base → otwórz bazę wiedzy → **Add Document** → **Upload Document**.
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
| Completed | Odczytany i przeszukiwalny. | Nic. |
| Failed | Przetwarzanie się nie powiodło; komunikat jest widoczny na karcie. | Wybierz dokument → **Rebuild Document**. Jeśli znów się nie powiedzie, zobacz [Rozwiązywanie problemów](troubleshooting.md). |
| May be stuck | Od pewnego czasu brak postępu. | Otwórz potok przetwarzania, wybierz **Stop parsing**, a następnie **Rebuild Document**. Bez działania dokument po pewnym czasie zostanie automatycznie ustawiony jako Failed. |

Kliknij dokument, aby zobaczyć jego szczegóły: **Basic info**, **Custom metadata**, **Summary** oraz **File Content** z **Preview** i **View Chunks**. Symbol potoku u góry szczegółów otwiera **Processing pipeline**. Pokazuje czas trwania, główne etapy i etapy na osi czasu: **Document parsing**, **Chunking**, **Vectorization**, **Multimodal recognition** i **Post-processing**. Symbol informacji pokazuje, jakiej konfiguracji odczytu użyło uruchomienie, na przykład „Using knowledge base defaults”.

<figure><img src="../../.gitbook/assets/ka-processing-pipeline-en.png" alt="Potok przetwarzania dokumentu ze statusem Done, czasem trwania, głównymi etapami, osią czasu etapów i podpowiedzią Parse config for this run: Using knowledge base defaults"><figcaption><p><em>Ilustracja · angielski</em> — Potok przetwarzania zakończonego dokumentu.</p></figcaption></figure>

Gdy wykryte zostanie zatrzymanie, pojawia się komunikat: „No progress for N minutes; this may be stuck”. Gdy zatrzymanie kończy się automatycznie, komunikat błędu brzmi „task stuck in processing…”. Użyj **Rebuild Document**, aby spróbować ponownie. Te komunikaty widzieliśmy we wcześniejszych wersjach testowych.

## Dodawanie dokumentów z DocBits

Użyj **From DocBits** obok **Add Document**, aby dodać dokumenty, które DocBits już przechowuje, na przykład faktury, bez ponownego przesyłania. Panel „Add documents from DocBits” wyświetla Twoje dokumenty DocBits z polem wyszukiwania, licznikiem („0 of 20 selected”) i przyciskiem **Add N documents**. Poniżej „Copies from DocBits in this knowledge base” wymienia to, co dodano wcześniej.

{% hint style="warning" %}
Każdy, kto może otworzyć tę bazę wiedzy, może czytać treść dodanych przez Ciebie dokumentów, nawet jeśli nie może ich otworzyć w DocBits. Dodawaj tylko dokumenty, które mogą widzieć wszyscy czytelnicy bazy wiedzy.
{% endhint %}

Status: przekazanie dokumentów DocBits zweryfikowaliśmy przez interfejs dla programistów (API) i widzieliśmy panel wyboru na ekranie. W naszych kontrolach nie dodawaliśmy dokumentów przez panel.

## Tworzenie bazy wiedzy

Knowledge Base → **Create Knowledge Base**. Wybierasz:

* **Content type:** Documents lub FAQ.
* **Indexing (Indexing Strategy):** „RAG Search” do przeszukiwania dokumentów, „Wiki” dla powiązanych stron wiki. Graf wiedzy jest osobnym ustawieniem (**Knowledge Graph**).
* **Images:** **Image Processing** określa, jak przetwarzane są obrazy wewnątrz dokumentów.

Aby otworzyć ustawienia istniejącej bazy wiedzy, użyj symbolu koła zębatego obok kart **Documents** i **Gallery**. Ustawienia są pogrupowane jako **Basic Information**, **Indexing & Parsing** (Parser Engine, Chunking Settings, Image Processing, Knowledge Graph, Advanced Settings), **Publishing** (Sharing) i **Management & Audit** (Activity).

Modele do osadzania, podsumowania i przetwarzania obrazów są predefiniowane; nie wybierasz modelu osadzania. Indeksowanie możesz zmienić, gdy baza wiedzy jest pusta, ale nie później („The indexing strategy cannot be changed once the knowledge base contains content”).

{% hint style="warning" %}
**Zapisywanie rozmiaru sekcji:** w naszych testach zapisanie rozmiaru sekcji (**Chunking Settings**) przyciskiem **Save and Close** nie działało niezawodnie: zmiana nie wchodziła w życie, a istniejące ustawienia mogły zostać zresetowane. Nie sprawdzaliśmy tego ponownie w bieżącej wersji. Sprawdź wartości po zapisaniu i nie zmieniaj ich bez potrzeby.
{% endhint %}

## Foldery i tagi

* **Drzewo folderów** znajduje się po lewej stronie w bazie wiedzy. Przenoś dokumenty przyciskiem **Move to folder**; nie są one odczytywane ponownie.
* Przeniesienie folderu do jego własnego podfolderu jest odrzucane. Zmianę nazwy, przenoszenie i scalanie folderów testowaliśmy przez interfejs dla programistów (API), nie osobno na ekranie.
* **Tagi:** użyj **Add tags** w wierszu dokumentu albo zaznacz kilka dokumentów i wybierz **Batch Tag**. Uwaga: **Batch Tag zastępuje istniejące tagi** zaznaczonych dokumentów.
* Filtrowanie według kilku tagów pokazuje dokumenty, które mają dowolny z tych tagów (OR).
* Automatyczne tagi (Auto-Tag, maksymalnie 3 na dokument) są opcjonalne, domyślnie wyłączone i dotyczą tylko dokumentów przetworzonych po ich włączeniu.

## Zaznaczanie kilku dokumentów

Zaznaczaj dokumenty polami wyboru. Pasek na dole pokazuje, ile jest zaznaczonych, oraz akcje **Download selected**, **Rebuild Document**, **Batch Tag**, **Move to folder** i **Delete selected**.

<figure><img src="../../.gitbook/assets/ka-multi-select-en.png" alt="Lista dokumentów z dwoma zaznaczonymi dokumentami i paskiem akcji z Download selected, Rebuild Document, Batch Tag, Move to folder i Delete selected"><figcaption><p><em>Ilustracja · angielski</em> — Pasek akcji dla zaznaczonych dokumentów.</p></figcaption></figure>

{% hint style="warning" %}
**Delete selected** usuwa zaznaczone dokumenty. Sprawdź zaznaczenie, zanim potwierdzisz.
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
* **Wiki i graf wiedzy:** agent **Knowledge Graph Expert** wskazuje powiązane dokumenty ze źródłami, na przykład które raporty odwołują się do listu przewozowego. Szablon branżowy Legal and contracts buduje graf dla swojej bazy wiedzy **Contracts and amendments**. Zobacz [Graf wiedzy](knowledge-graph.md).

## Przegląd tygodniowy (Automations)

**Automations** wyświetla jeden tygodniowy harmonogram dla każdego szablonu branżowego („Every Mon at 07:00”). Każdy harmonogram zaczyna jako **Paused**. Stojący za nim asystent zestawia, co wkrótce wygaśnie według Twoich dokumentów, z miejscem pochodzenia i uwagą, gdy brakuje daty. W naszych testach przegląd uruchomiony ręcznie zakończył się powodzeniem w ośmiu z dziewięciu branż.

<figure><img src="../../.gitbook/assets/cb-automations-pl.png" alt="Lista Automatyzacji z harmonogramami tygodniowymi, każdy „Co pon. o 07:00” i oznaczony „Wstrzymano”"><figcaption><p>Tygodniowe harmonogramy szablonów branżowych, wszystkie wstrzymane.</p></figcaption></figure>

Ograniczenia: wynik pojawia się w historii asystenta; nie ma dostarczania e-mailem. Nie testowaliśmy osobno uruchamiania z ekranu **Automations**. Sprawdziliśmy wynik pod kątem powodzenia i formy, a nie poprawność każdego wiersza.

## Role

* **Administrator:** włącza i wyłącza moduł oraz szablony branżowe.
* **Contributor (domyślna rola członków):** przesyła, edytuje i usuwa własne bazy wiedzy oraz tworzy nowe.
* **Viewer:** czyta i zadaje pytania. Przesyłanie, edycja, usuwanie, tworzenie i pobieranie są dla Viewerów zablokowane i nieoferowane na ekranie.

Te zasady ról pochodzą z naszych testów na osobnej instalacji testowej; nie testowaliśmy ich ponownie w bieżącym środowisku deweloperskim.

Zobacz też: [Rozwiązywanie problemów](troubleshooting.md) oraz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md).
