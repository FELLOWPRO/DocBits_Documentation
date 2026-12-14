# Administracja

W Ustawienia, Organizacja, Funkcje zobaczysz status każdej funkcji. **Włączone:** organizacja pozwala na funkcję. **Wyłączone:** funkcja jest oferowana, ale wyłączona; sprawdź warunki, potem administrator może ją włączyć. **Jeszcze niedostępne:** funkcja nie jest obecnie oferowana w Twoim środowisku i nie można jej włączyć. [Jak zlecić zadanie kilku agentom](multi-agent.md)

Ta strona jest przeznaczona dla administratorów. Wymienia wszystko, co ustawiasz dla Company Brain, oraz miejsce, w którym to znajdziesz. Członkowie bez uprawnień administratora korzystają z Czatu, baz wiedzy i agentów, które im udostępnisz.

## Włączanie Company Brain

1. Otwórz **Settings** → **Module** → **Document Integration**.
2. Znajdź kartę **Company Brain** i włącz ją.

W lewym menu pojawia się wtedy pozycja **Company Brain**. Karta podaje też, gdzie są funkcje: „The functions of Company Brain (web search, skills, memory, knowledge graph and more) are set in the Company Brain settings, under Functions.” Przycisk otwiera te ustawienia.

## Karta Organisation

Wszystko inne, co ustawiasz dla całej organizacji, znajduje się w **Company Brain** → **Ustawienia** → **Organisation**. Tę kartę widzą tylko administratorzy. Obok niej **My settings** zawiera Twoje ustawienia osobiste. Zobacz [Zatwierdzenia i poziomy dostępu](approvals.md).

Karta składa się z trzech części: **Model Settings**, **Szablony branżowe** i **Functions**.

### Model Settings

Lista pokazuje modele Twojej organizacji według typu: **Chat**, **Embedding**, **ReRank** i **Vision**. Standardowe modele DocBits to **DocBits Fast**, **DocBits Vision**, **DocBits Embedding** i **DocBits Reranker**. Własny model dodasz przyciskiem **Add Model**. Własny model obowiązuje dla całej organizacji, łącznie ze wszystkimi sub-organizacjami. Każdy członek może z niego korzystać, a nikt nie może odczytać klucza. Pytania i treść dokumentów trafiają do dostawcy tego modelu.

### Szablony branżowe

Dziewięć kart, po jednej na branżę. Przycisk **Włączać** tworzy trzy bazy wiedzy i trzech agentów dla całej organizacji. Wyłączenie usuwa agentów. Bazy wiedzy i dokumenty zostają. Zobacz [Szablony branżowe](industry-templates/README.md).

<figure><img src="../../.gitbook/assets/cb-templates-pl.png" alt="Sekcja Szablony branżowe z kartami Budowa, Chemikalia, Elektryczny, Handel, Żywność, Nauki o życiu, Inżynieria mechaniczna, Legal and contracts i Transport, każda z informacją 3 agentów i 3 baz wiedzy oraz przyciskiem Włączać"><figcaption><p>Dziewięć szablonów branżowych. Karty wyłączonych szablonów oferują przycisk Włączać.</p></figcaption></figure>

### Functions

Niektóre funkcje wysyłają dane poza DocBits albo działają poza Twoją organizacją. Każda jest wyłączona, dopóki jej nie włączysz, a ustawienie obowiązuje dla całej organizacji, łącznie ze wszystkimi sub-organizacjami. Funkcje ustawia się tylko tutaj, nie w ustawieniach modułu.

<figure><img src="../../.gitbook/assets/cb-functions-pl.png" alt="Sekcja Functions z przełącznikami Web search, Web search without confirmation, Import from web addresses, Data sources i kolejnymi funkcjami"><figcaption><p>Funkcje Company Brain. Każdy przełącznik obowiązuje dla całej organizacji.</p></figcaption></figure>

| Funkcja | Co robi |
| --- | --- |
| **Wyszukiwanie w sieci** (Web search) | Asystent może przeszukiwać internet. Zapytania wyszukiwania opuszczają DocBits. Zobacz [Włączanie i kontrolowanie wyszukiwania internetowego](web-search-admin.md). |
| **Wyszukiwanie w sieci bez potwierdzenia** (Web search without confirmation) | Tekst wyszukiwania pochodzący z samego pytania jest wysyłany bez pytania o zgodę. Wymaga włączonego wyszukiwania internetowego. |
| **Import z adresów internetowych** (Import from web addresses) | Strony z adresów internetowych można dodawać do baz wiedzy. DocBits pobiera te adresy z internetu. |
| **Źródła danych** (Data sources) | Podłącz usługi zewnętrzne jako źródło dokumentów. Dane są wymieniane z tymi usługami. |
| **Piaskownica kodu** (Code sandbox) | Asystent uruchamia kod programu w odizolowanym środowisku i może za jego pomocą tworzyć pliki. |
| **Umiejętności** (Skills) | Instalowanie i uruchamianie dodatkowych umiejętności asystenta. Pochodzą ze źródeł zewnętrznych. Wymaga piaskownicy kodu. |
| **Przeglądarka lokalna** (Local browser) | Asystent może sterować przeglądarką na podłączonym komputerze i otwierać tam strony internetowe. |
| **Pamięć** (Memory) | Asystent zapamiętuje szczegóły dotyczące osób między rozmowami i je przechowuje. |
| **Wprowadzanie głosowe** (Voice input) | Wypowiedzi głosowe są wysyłane do usługi mowy i zamieniane na tekst. |
| **Własne modele** (Own models) | Używanie własnych modeli AI z własnym kluczem. |
| **Kanały** (Channels) | Udostępnienie asystenta na zewnątrz, na przykład przez komunikatory. |
| **Usługi MCP** (MCP services) | Zewnętrzne usługi narzędziowe, które asystent może wywoływać. Pytania i dane są wysyłane do tych usług. |
| **Obrazy i dokumenty ze zdjęciami** (Images and documents with pictures) | Obrazy z pytań i dokumenty są wysyłane do usługi AI platformy w celu opisania. Zdjęcia mogą przedstawiać osoby. |
| **Graf wiedzy** (Knowledge graph) | Encje i relacje są wyodrębniane z dokumentów przez model AI i zapisywane razem z bazą wiedzy. Potrzebne do stron umów i pytań o graf. Zobacz [Graf wiedzy](knowledge-graph.md). |
| **Automatyczny import dokumentów DocBits** (Automatic import of DocBits documents) | Dokumenty wybranych typów są kopiowane do bazy wiedzy, gdy osiągną wybrany status. Usunięcie dokumentu w DocBits usuwa kopię. |
| **Invoice processing times** | Asystent może sprawdzić, gdzie podziały się dni jednej faktury. Zobacz [Konfiguracja czasu przetwarzania faktur](invoice-processing-times-setup.md). |
| **Unit of measure reconciliation** | Asystent porównuje fakturę, zamówienie, przyjęcie towaru i konosament pozycja po pozycji. Tylko odczyt. Zobacz [Konfiguracja uzgadniania jednostek miary](uom-reconcile-setup.md). |
| **Supply chain investigations** | Pięć narzędzi do badania zmian zamówień, przyjęcia towaru, terminów płatności, uzgadniania i jakości dostawców. Tylko analiza, bez księgowania. |

Przy niektórych przełącznikach widać **Jeszcze niedostępne.** W Twoim środowisku ta funkcja nie jest oferowana. Dodane przez Ciebie modele można stosować tylko wtedy, gdy **Własne modele** (Own models) mają stan **Włączone**. Nie obiecujemy wyszukiwania w sieci, kanałów, piaskownicy kodu, źródeł danych ani konkretnego kanału czy połączenia w Twoim środowisku; to, z czego może korzystać Twoja organizacja, pokazuje ekran Funkcje. W naszym środowisku deweloperskim **Własne modele** pokazywały podczas ostatniej kontroli **Włączone**, a **Wyszukiwanie w sieci** (Web search), **Kanały** (Channels), **Piaskownica kodu** (Code sandbox) i **Źródła danych** (Data sources) pokazywały **Jeszcze niedostępne.**

<!-- Beleg: Oberfläche dev (Company Brain, Settings, Organisation, Functions), Stand 14.12.2026 (Ticket CORE-7990). Eigene Modelle An; Websuche, Kanäle, Code-Umgebung und Datenquellen Noch nicht verfügbar. Nicht als Zusage für andere Umgebungen formuliert. -->

## Sub-organizacje

Baza wiedzy należy do sub-organizacji. Dzięki temu dokumenty i odpowiedzi pozostają rozdzielone między jednostkami jednej organizacji.

* W organizacji nadrzędnej możesz czytać i przypisywać, ale nic nie można tam tworzyć ani przesyłać. Bazy wiedzy twórz i dokumenty przesyłaj w sub-organizacji.
* Bazy wiedzy bez sub-organizacji są oznaczone **Organisation-wide** i w widoku sub-organizacji są tylko do odczytu. Baner „organisation-wide knowledge bases without a sub-organisation, read-only in this view” ma przycisk **Assign**. Karta oferuje **Assign to sub-organisation**.
* Agenci i automatyzacje podlegają temu samemu przypisaniu. Członek widzi bazy wiedzy, agentów i automatyzacje sub-organizacji, w której pracuje.
* Funkcje i szablony obowiązują dla całej organizacji, łącznie z każdą sub-organizacją.

## Role

* **Administrator:** włącza i wyłącza moduł, szablony branżowe i funkcje oraz ustala górną granicę poziomu dostępu.
* **Contributor (domyślna rola członków):** przesyła, edytuje i usuwa własne bazy wiedzy oraz tworzy nowe.
* **Viewer:** czyta i zadaje pytania. Przesyłanie, edycja, usuwanie, tworzenie i pobieranie są zablokowane.

## Lista kontrolna na start

1. Włącz **Company Brain** w **Settings** → **Module** → **Document Integration**.
2. Otwórz **Company Brain** → **Ustawienia** → **Organisation** i włącz szablon swojej branży.
3. Zdecyduj, których funkcji potrzebujesz. Resztę zostaw wyłączoną.
4. Sprawdź **Najwyższy poziom dostępu** w **My settings** → **Asystent**.
5. Utwórz lub wybierz sub-organizację i prześlij pierwsze dokumenty.
6. Zadaj trzy pytania, na które znasz odpowiedzi, i jedno o czymś, czego nie ma w dokumentach.
