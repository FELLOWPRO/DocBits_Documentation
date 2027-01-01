# Company Brain

[Instalacja Company Brain w systemach macOS i Windows](install-company-brain.md)

[12 przykładów współpracy kilku agentów](multi-agent-use-cases.md)

[Jak zlecić zadanie kilku agentom](multi-agent.md)

**Kiedy odchodzi najbardziej doświadczona koleżanka**

W piątek kierownik serwisu przechodzi na emeryturę. W poniedziałek klient pyta, kiedy może liczyć na odpowiedź w sprawie „Niebieskej Siódemki”. Nowa koleżanka nie zna ani tego przezwiska, ani wyjątku w umowie serwisowej.

[Ścieżka nauki · Przekazywanie wiedzy](knowledge-transfer.md) · [Kancelaria i weryfikacja umów](industry-templates/legal-and-contracts.md)

{% file src="../../.gitbook/assets/Company-Brain-12-pl.zip" %}
Pobierz pakiet ćwiczeń · dwanaście fikcyjnych plików PDF w czterech folderach
{% endfile %}

**Czy w maju będziemy mieć oba certyfikaty dla pompy P7?**

Dział zakupów znajduje certyfikat, który wygasa 30 kwietnia. Wyszukiwanie wyłącznie po datach ważności pominęłoby drugie wymaganie. Karta produktu wymienia także certyfikat materiałowy, a ten certyfikat nie ma daty końcowej. Kupujący musi **poprosić o jedno przedłużenie i wyjaśnić brakującą datę**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/certificate-review/a9fe7e7f9695/pl.mp4" %}

[Obejrzyj film po polsku w bibliotece wideo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/0fd88f83aab0435f/index.html?v=company-brain-certificate-review) · [Poznaj dziewięć filmów branżowych](industry-templates/README.md)

## Wypróbuj z trzema dokumentami

Użyj daty **1 kwietnia 2027** jako daty testowej. Pobierz te fikcyjne dokumenty i umieść wszystkie trzy w tej samej bazie wiedzy.

* [Karta produktu P7](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/P7.pdf) wskazuje Demo Nord jako dostawcę i wymienia oba wymagane certyfikaty.
* [Świadectwo kontroli Z17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z17.pdf) zawiera datę ważności.
* [Certyfikat materiałowy Z18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z18.pdf) wymienia materiał i nie podaje daty ważności.

### Jak baza wiedzy pomaga odpowiedzieć na pytanie

W **Knowledge Base** [utwórz bazę wiedzy opartą na dokumentach](set-up-a-knowledge-base.md) o nazwie „Suppliers”. W sekcji **Advanced** wybierz jednocześnie **RAG Search** i **Wiki**, gdy baza wiedzy jest jeszcze pusta. W tym przykładzie włącz także [graf wiedzy](knowledge-graph.md) dla swojej organizacji oraz ekstrakcję relacji dla tej bazy wiedzy. Prześlij pliki i poczekaj na przetworzenie.

| Pytanie zespołu | Jak Company Brain pomaga | Co sprawdzić |
| --- | --- | --- |
| „Kiedy wygasa Z17?” | **RAG** oznacza *retrieval-augmented generation*. Wyszukiwanie pobiera odpowiednie fragmenty i przekazuje je modelowi językowemu, aby odpowiedział na Twoje pytanie na [czacie](chat-with-sources.md). | Otwórz Z17 na stronie 1 i odczytaj „Valid through”. |
| „Co dostarcza Demo Nord?” | **wiki** tworzy połączone strony tematyczne. Nowa koleżanka może poznać dostawcę i produkt oraz przejść do dokumentów za pomocą linków. | Potwierdź szczegóły w oryginalnych źródłach. |
| „Czego jeszcze potrzebujemy do tej pompy?” | **graph** może połączyć Demo Nord z P7, a P7 z Z17 i Z18. Możesz odkryć drugi certyfikat, nawet jeśli znałeś tylko Z17. | Porównaj połączenia z kartą produktu. Graf może pomijać powiązanie. |

### Zapisz sprawdzenie, aby cały zespół mógł je powtórzyć

Czat obsługuje jedno pytanie. Aby każdy sprawdzał brakujące daty przy następnej pompie, wybierz **Agents → Create Agent**. Nazwij [agenta](agents.md) „Certificate reviewer”, wybierz bazę wiedzy Suppliers i zapisz tę instrukcję w **Prompts**.

> Używaj wyłącznie bazy wiedzy Suppliers. Znajdź każdy certyfikat, którego karta produktu wymaga dla wskazanego produktu. Sprawdź każdy certyfikat na podaną datę. Oddzielnie wypisz terminy wygasania w ciągu najbliższych 30 dni i brakujące daty. Podaj produkt, identyfikator certyfikatu, ustalenie, plik źródłowy i stronę. Oznacz brakujące dokumenty. Nigdy nie wymyślaj daty.

Wybierz w czacie **Certificate reviewer** i zapytaj „Sprawdź P7 na dzień 1 kwietnia 2027 r.” Porównaj odpowiedź z tą **oczekiwaną listą kontrolną**.

| Ustalenie | Dowód | Następny krok |
| --- | --- | --- |
| Z17 wygasa w ciągu 30 dni | Z17.pdf, strona 1, ważny do 30 kwietnia 2027 r. | Poproś o przedłużenie na maj |
| Z18 nie ma daty końcowej | Z18.pdf, strona 1, brak okresu ważności | Potwierdź ważność u dostawcy. Brak daty nie oznacza wygaśnięcia. |

### Uruchamiaj to samo sprawdzenie w każdy poniedziałek

Wybierz **Automations → New automation**. Wpisz „W każdy poniedziałek o 7 rano poproś Certificate reviewer o sprawdzenie P7 na dzień uruchomienia. Pokaż nierozwiązane problemy wraz ze źródłami.” Wybierz strefę czasową zespołu i **Read only**. Użyj **Run now**, aby przetestować i przejrzeć wynik w historii, zanim włączysz [harmonogram](automations.md).

Dział zakupów może zaczynać każdy tydzień od listy nierozwiązanych problemów. Gdy przyjdzie nowy certyfikat, zespół aktualizuje bazę wiedzy. Agent zachowuje te same zasady sprawdzania. Zespół decyduje, kto skontaktuje się z dostawcą i czy pompa może zostać zatwierdzona.

## Więcej filmów wprowadzających

**Jak zamienić jedno pytanie w cotygodniową kontrolę?**

Zadaj pytanie na czacie i sprawdź odpowiedź w dokumencie źródłowym w bazie wiedzy. W wiki znajdziesz kontekst, a na grafie wiedzy zobaczysz powiązania między dokumentami. Przetestuj tę samą kontrolę z własnym agentem, zanim ustawisz harmonogram.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/pl.mp4" %}

_Company Brain · Polski · 2:24_

[Obejrzyj film po polsku w bibliotece wideo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/0fd88f83aab0435f/index.html?v=company-brain-overview) · [Pobierz film Company Brain](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/pl.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demonstracja z wymyślonymi danymi · Angielski · 1:23 min · Full HD_

[Angielski film z napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Pobierz angielski film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4" %}

_DocBits Company Brain w 78 sekund: od rozproszonych dokumentów do odpowiedzi ze źródłami · Demonstracja z wymyślonymi danymi · Angielski · 1:18 min · Full HD_

[Pobierz film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-pl.png" alt="Company Brain with the tabs Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space and Settings, and an empty chat with the input field"><figcaption><p>Company Brain w kliencie DocBits: karty u góry, pod nimi pusty czat.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-pl.png" alt="Chat answer about a change order with the source preview on the right showing the scanned document and the note Found on page 1"><figcaption><p>Odpowiedź ze źródłem: dokument otwiera się obok czatu.</p></figcaption></figure>

{% hint style="info" %}
Wszystkie przykłady w tej sekcji wykorzystują **wymyślone dane demonstracyjne**: fikcyjne firmy, numery dokumentów, kwoty i wartości. Pokazują jedynie sposób działania asystenta. Nie są to dane klientów ani obietnica rezultatów z Twoimi dokumentami.
{% endhint %}

## Elementy składowe

| Element | Czym jest | Gdzie go znajdziesz |
| --- | --- | --- |
| **Knowledge base** | Półka na Twoje dokumenty. DocBits je odczytuje, także skany i zdjęcia, i czyni przeszukiwalnymi. | Karta **Knowledge Base**, zobacz [Konfiguracja bazy wiedzy](set-up-a-knowledge-base.md) |
| **Chat** | Rozmowa. Pytasz, agent wyszukuje i pokazuje źródło każdej odpowiedzi. | Karta **Chat**, zobacz [Czat ze źródłami](chat-with-sources.md) |
| **Agent** | Specjalista ze stałymi instrukcjami i stałymi bazami wiedzy. Są agenci wbudowani, a własnych możesz tworzyć, nawet z jednego zdania. | Karta **Agents**, zobacz [Agenci](agents.md) |
| **Automation** | Zadanie, które wraca samo, na przykład raport w każdy poniedziałek o 07:00. | Karta **Automations**, zobacz [Automatyzacje](automations.md) |
| **Approval** | Asystent pyta, zanim cokolwiek zmieni. Ty wybierasz, jak daleko może się posunąć. | **Settings** → **Assistant**, zobacz [Zatwierdzenia i poziomy dostępu](approvals.md) |
| **Knowledge graph** | Mapa stron, umów i terminów, które łączą się ze sobą w różnych dokumentach. Opcjonalny. | Karta **Graph** bazy wiedzy, zobacz [Graf wiedzy](knowledge-graph.md) |
| **Industry template** | Trzy gotowe bazy wiedzy i trzech agentów dla Twojej branży. Dostępnych jest dziewięć branż. | **Settings** → **Organisation**, zobacz [Szablony branżowe](industry-templates/README.md) |

## Co możesz zrobić

* **Zadawać pytania pełnymi zdaniami.** Na przykład: „Jakie warunki płatności i okres wypowiedzenia obowiązują w umowie dostawy LV-2607-9239?” Otrzymasz wartość oraz dokument, z którego ją odczytano.
* **Pracować z obowiązującą wersją.** Jeśli dokument istnieje w dwóch wersjach, asystent podaje wartość z nowszej i wskazuje, którą wersję zastępuje. Jeśli dwa dokumenty są sprzeczne, przedstawia obie wartości ze źródłami zamiast wybierać jedną.
* **Otrzymać informację „nie ma w dokumentach” zamiast wymyślonej liczby.** Jeśli informacji nie ma w przesłanych dokumentach, asystent to komunikuje. To przydatna odpowiedź: brakuje dokumentu.
* **Odczytywać skany i zdjęcia dokumentów.** Zeskanowane pliki PDF są odczytywane przez rozpoznawanie tekstu, dzięki czemu można je przeszukiwać i analizować.
* **Zadawać pytania w swoim języku.** W naszych testach odpowiedź była zgodna z językiem pytania (testowano niemiecki, angielski i francuski), nawet gdy dokument był napisany w innym języku.
* **Opisać agenta jednym zdaniem.** Company Brain proponuje bazy wiedzy i instrukcje. Zobacz [Agenci](agents.md).
* **Uruchamiać pytanie według harmonogramu.** Zobacz [Automatyzacje](automations.md).
* **Rozpocząć od szablonu branżowego.** Administrator włącza szablon dla jednej z dziewięciu branż i otrzymuje gotowe bazy wiedzy oraz agentów. Zobacz [Szablony branżowe](industry-templates/README.md).

## Jak to działa w czterech krokach

1. **Administrator włącza Company Brain** dla Twojej organizacji oraz, jeśli jest to potrzebne, szablon branżowy. Zobacz [Administracja](administration.md).
2. **Przesyłasz dokumenty** do bazy wiedzy (PDF, zeskanowane PDF, Word, Excel, Markdown, tekst, zdjęcia).
3. **Zadajesz pytanie na czacie** i wybierasz agenta. Zobacz [Czat ze źródłami](chat-with-sources.md).
4. **Otwierasz źródło** pod odpowiedzią i potwierdzasz wartość w dokumencie.

Gdy pytanie warto powtarzać, utwórz dla niego agenta i automatyzację, która uruchamia je według harmonogramu.

## Czym nie jest

Company Brain to **narzędzie badawcze ze źródłami**. Nie zastępuje sprawdzenia oryginału i nie podejmuje decyzji za Ciebie.

* Nie udziela **porad prawnych** i nie podejmuje decyzji dotyczących zatwierdzeń, płatności ani zgodności.
* Nie jest **archiwum**. Twoje archiwum lub system zarządzania dokumentami pozostaje miejscem przechowywania oryginałów.
* Nie **zastępuje raportów i pulpitów DocBits**. Sumy, listy i filtry obejmujące wiele dokumentów („wszystkie otwarte faktury powyżej 10 000 EUR”) pochodzą z pulpitu DocBits i wyodrębnionych pól.
* Nie jest **systemem zwalidowanym**. W obszarach regulowanych, na przykład w naukach przyrodniczych, używaj go wyłącznie jako narzędzia wyszukiwania.

Przeczytaj [Co potrafi, a czego nie](what-it-can-and-cannot-do.md), zanim wykorzystasz go przy ważnych decyzjach.

## W tej sekcji

| Strona | Do czego służy |
| --- | --- |
| [Czym jest baza wiedzy DocBits?](what-is-the-knowledge-base.md) | Zrozumienie bazy wiedzy jako półki na Twoje dokumenty |
| [Konfiguracja bazy wiedzy](set-up-a-knowledge-base.md) | Wybór typu, indeksowania, opisu i rodzaju dokumentu przy tworzeniu bazy wiedzy |
| [Czat ze źródłami](chat-with-sources.md) | Zadawanie pytań, wybór agenta, otwieranie źródła i czytanie tego, co pokazuje każda odpowiedź |
| [Agenci](agents.md) | Wybór wbudowanego agenta, opisanie nowego agenta jednym zdaniem albo podział zadania między kilku agentów |
| [Automatyzacje](automations.md) | Uruchamianie pytania według harmonogramu i czytanie wyniku |
| [Zatwierdzenia i poziomy dostępu](approvals.md) | Decydowanie, jak daleko asystent może się posunąć, oraz zatwierdzanie i odrzucanie jego zmian |
| [Graf wiedzy](knowledge-graph.md) | Włączenie mapy stron, umów i terminów oraz zadawanie pytań obejmujących wiele dokumentów |
| [Szablony branżowe](industry-templates/README.md) | Sprawdzenie, co oferuje szablon dla Twojej branży, wraz z przykładowymi pytaniami |
| [Kredyty i rozliczenia](credits-and-billing.md) | Sprawdzenie, jak import dokumentów zużywa kredyty |
| [Administracja](administration.md) | Administratorzy: włączenie Company Brain, szablonów, funkcji i sub-organizacji |
| [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md) | Znalezienie odpowiednich kliknięć dla każdego zadania |
| [Wybór odpowiedniego agenta](choose-the-right-agent.md) | Poznanie wbudowanych agentów i wybór właściwego do swojego pytania |
| [Sprawdzanie typów połączeń](review-connection-types.md) | Zatwierdzanie, zmienianie lub odrzucanie typów połączeń, które asystent proponuje dla grafu wiedzy, i cofanie każdej decyzji |
| [Wybór, skąd pochodzi połączenie](set-connection-source.md) | Zezwalanie na typ połączenia lub rodzaj elementu tylko z określonych źródeł |
| [Wyjaśnienie różnic jednostek miary na czacie](uom-reconcile.md) | Zapytanie, dlaczego ilość, jednostka lub cena na fakturze różni się od zamówienia, przyjęcia i konosamentu |
| [Wyjaśnienie czasu przetwarzania faktur na czacie](invoice-processing-times.md) | Zapytanie, dlaczego faktura została opłacona z opóźnieniem, oraz odczytanie odpowiedzi z liczbą dni dla każdego etapu |
| [Konfiguracja czasu przetwarzania faktur](invoice-processing-times-setup.md) | Administratorzy: włączenie funkcji dla organizacji i jej sprawdzenie |
| [Konfiguracja uzgadniania jednostek miary](uom-reconcile-setup.md) | Administratorzy: włączenie funkcji dla organizacji oraz sprawdzenie danych podstawowych i tolerancji |
| [Bazy wiedzy: co jest odczytywane i jak pytać](knowledge-bases-and-search.md) | Poznanie tego, co DocBits odczytuje z dokumentu, i sposobu pytania o dokładny numer |
| [Rozwiązywanie problemów](troubleshooting.md) | Wyszukanie objawu i działania, które pomaga go rozwiązać |
| [Co potrafi, a czego nie](what-it-can-and-cannot-do.md) | Zrozumienie ograniczeń i zakresu testów |
| [Modele, ograniczenia i słownik pojęć](models-limits-glossary.md) | Sprawdzenie, jakich rodzajów modeli używa asystent, gdzie przechowywany jest graf wiedzy, jakie ma ograniczenia i jakie pojęcia występują w tej sekcji |
| [Korzystanie z wyszukiwania internetowego w asystencie](web-search-use.md) | Użytkownicy: zadawanie pytań wymagających informacji publicznych i poznanie ograniczeń |
| [Włączanie i kontrolowanie wyszukiwania internetowego](web-search-admin.md) | Administratorzy: włączenie opcjonalnego wyszukiwania internetowego oraz zrozumienie ochrony danych i ograniczeń |

{% hint style="warning" %}
Dokumenty demonstracyjne, na których testowaliśmy, są krótkie i czytelne. Wypróbuj pilotaż z kilkoma własnymi dokumentami, zwłaszcza z długimi umowami, pismem odręcznym lub kopiami o słabej jakości. Sprawdź odpowiedzi z oryginałami.
{% endhint %}
