# Infrastruktura

Strona **Infrastructure** daje administratorom widok tylko do odczytu na to, gdzie działa każda część platformy (EU lub US), jak dokument przepływa przez DocBits i czy przetwarzanie jest w dobrym stanie. Niczego tu nie konfiguruje się; jedyne akcje to linki do stron, na których coś zmieniasz (**Activate**, **Edit**), oraz przyciski **Refresh** i **Retry**.

> **Dostęp:** Infrastructure to strona wyłącznie dla administratorów. Otwórz **Settings → Organization & Access → Infrastructure**.

Strona ma sześć kart. **Document flow** otwiera się domyślnie. Każdą kartę można otworzyć bezpośrednio przez link, więc inne strony ustawień mogą kierować Cię we właściwe miejsce.

| Karta | Odpowiada na pytanie |
|-----|---------|
| **Document flow** | Jak dokument przepływa przez DocBits i które opcjonalne kroki są aktywne dla Twojej organizacji? |
| **Import channels** | Które foldery FTP i skrzynki e-mail dostarczają dokumenty do Twojej organizacji? |
| **Search index** | Czy indeks wyszukiwania jest aktywny i ile Twoich dokumentów jest zaindeksowanych? |
| **Architecture** | Gdzie działa każdy komponent i czy te krytyczne są w dobrym stanie? (Dawniej **Topology**.) |
| **Processing** | Czy etapy przetwarzania dokumentów działają i czy praca się kumuluje? |
| **Scheduled Tasks** | Czy cykliczne zadania w tle uruchamiają się zgodnie z harmonogramem? |

## Document flow

Karta **Document flow** pokazuje statyczny diagram ścieżki, którą przechodzi dokument. Nie jest animowany.

<figure><img src="../../.gitbook/assets/infrastructure-document-flow-20261207-pl.png" alt="Diagram przepływu dokumentów od Skrzynki odbiorczej, Folderu FTP i Przesyłania przez stronę przez API, OCR, Ekstrakcję, Dopasowanie zamówień, Automatyczne księgowanie i Eksport z paskiem Magazyny danych"><figcaption><p>Karta Przepływ dokumentów.</p></figcaption></figure>

* **Wejście:** **Email inbox**, **FTP folder** i **Web upload**. Email i FTP pokazują licznik, taki jak „2 of 3 active" lub „not set up", oraz plakietkę regionu; kliknięcie ich otwiera **Import channels**. Web upload jest zawsze włączony.
* **Etapy:** API, OCR, Extraction, PO Matching, Auto Accounting i Export.
* **Magazyny danych:** pasek poniżej pokazuje **Database** i **File storage**.

PO Matching i Auto Accounting są opcjonalne. Każdy ma plakietkę **Active** lub **Inactive**. Nieaktywny etap jest wyszarzony i oferuje link **Activate**: dla PO Matching prowadzi do **Document Types**, dla Auto Accounting do ustawień modułu **Order & Finance**.

## Import channels

Karta **Import channels** wymienia źródła, które zasilają Twoją organizację. Użyj przełącznika u góry, aby pokazać **FTP folder** lub **Email inbox**. Przycisk **Edit** otwiera ustawienia importu, w których je zmieniasz.

<figure><img src="../../.gitbook/assets/infrastructure-import-channels-20261207-pl.png" alt="Karta Importuj kanały z przełącznikiem Folder FTP, banerem regionu i jednym nieaktywnym źródłem"><figcaption><p>Karta Importuj kanały z folderami FTP.</p></figcaption></figure>

* **FTP folder:** baner regionu pokazuje, czy cel FTP działa w regionie Twojej organizacji, i podaje nazwę hosta celu. Poniżej każde źródło pokazuje swój typ i adres URL serwera, plakietkę **Active** lub **Inactive**, katalog importu, katalog archiwum, informację, czy uwzględniane są podfoldery, oraz nadpisanie regionu, jeśli jest ustawione. Dane uwierzytelniające nigdy nie są pokazywane.
* **Email inbox:** każda skrzynka pokazuje swój adres, protokół, folder, informację, czy jest skrzynką współdzieloną, oraz plakietkę **Active** lub **Inactive**.

Jeśli nic nie jest skonfigurowane, karta to zaznacza. Jeśli ładowanie się nie powiedzie, użyj **Retry**.

## Search index

Karta **Search index** pokazuje, w jakim stopniu Twoje dokumenty są zaindeksowane na potrzeby wyszukiwania.

<figure><img src="../../.gitbook/assets/infrastructure-search-index-20261207-pl.png" alt="Karta Indeks wyszukiwania z komunikatem „Nie można załadować indeksu wyszukiwania”"><figcaption><p>Jeśli nie można załadować indeksu, wybierz „Spróbować ponownie”. Komunikat nie oznacza, że indeks jest pusty.</p></figcaption></figure>

* Jeśli moduł wyszukiwania pełnotekstowego jest wyłączony, baner informuje, że nie jest aktywny, i oferuje **Activate**, co prowadzi do ustawień modułu **Dashboards & Analytics**.
* W przeciwnym razie karta pokazuje ścieżkę od bazy danych do indeksu wyszukiwania z plakietkami regionów oraz trzy paski pokrycia: **slim**, **text** i **vector**. Każdy pasek porównuje zaindeksowane dokumenty z dokumentami w bazie danych i pokazuje wartość procentową. Pasek vector pokazuje **off**, gdy wyszukiwanie wektorowe nie jest włączone dla Twojej organizacji.
* Wskazówka pojawia się, gdy baza danych i indeks wyszukiwania działają w różnych regionach. Użyj **Retry**, jeśli ładowanie się nie powiedzie.

## Architecture

Karta **Architecture** rysuje platformę jako pasy kart komponentów: Edge / Web, Core API, Import, Background Services, Modules, Data i Authentication. Strzałki pokazują połączenia między kartami. Nie ma przełącznika widoku ani kontrolki live lub odtwarzania; diagram jest migawką wykonaną w chwili otwarcia karty.

<figure><img src="../../.gitbook/assets/infrastructure-architecture-20261207-pl.png" alt="Karta Architektura z pasami komponentów, plakietkami regionów i kropkami stanu"><figcaption><p>Karta Architektura.</p></figcaption></figure>

Baner nad diagramem podsumowuje kontrolę regionów:

* **Zielony**: wszystkie komponenty działają w regionie Twojej organizacji, a baner podaje nazwę tego regionu (na przykład **EU**). Nie jest wyświetlany, gdy występuje uwaga (advisory).
* **Czerwony**: krytyczny komponent działa poza regionem Twojej organizacji („A component is in the WRONG region").
* **Bursztynowy**: **Cross-region (non-blocking)** wskazuje niekrytyczne komponenty, które znajdują się w innym regionie. To różnica regionów, a nie awaria.

Każda karta pokazuje nazwę komponentu i plakietkę regionu, a host w podpowiedzi. Komponenty krytyczne (Database, Cache/Queue i Search Store) pokazują także kropkę stanu: zieloną z opóźnieniem w milisekundach, gdy komponent odpowiada, czerwoną, gdy nie odpowiada.

| Plakietka | Znaczenie |
|-------|---------|
| **EU ✓** / **US ✓** | Komponent działa w regionie Twojej organizacji. |
| **SHARED** | Komponent globalny, taki jak CDN, bez jednego regionu. To jest oczekiwane. |
| **EU ⓘ** / **US ⓘ** | Komponent działa w innym regionie i jest zgłaszany jako uwaga. |
| **EU ⚠** / **US ⚠** | Komponent działa w innym regionie i jest zgłaszany jako błąd. Zgłoś to do pomocy technicznej. |
| **N/A** | Region tego komponentu nie jest znany. |

### Moduły opcjonalne

Karty Full-Text Search, DocFlow, Auto-Accounting i DocNet mają plakietkę **Active** lub **Inactive**. Nieaktywny moduł oferuje **Activate**, co prowadzi do ustawień modułu: **Dashboards & Analytics** dla Full-Text Search, **Document Integration** dla DocFlow i DocNet oraz **Order & Finance** dla Auto-Accounting. PO Matching pojawia się tylko na karcie **Document flow**.

## Processing

Karta **Processing** pokazuje, kiedy każdy etap przetwarzania dokumentów był ostatnio uruchamiany dla Twojej organizacji. **Refresh** ponownie ładuje liczby.

<figure><img src="../../.gitbook/assets/infrastructure-processing-20261207-pl.png" alt="Karta Przetwarzanie z etapami przetwarzania, czasami ostatniego uruchomienia i plakietkami statusu"><figcaption><p>Karta Przetwarzanie.</p></figcaption></figure>

| Kolumna | Opis |
|--------|-------------|
| **Process** | Etap przetwarzania: Document Processing, OCR, TR-OCR, Barcode Split, Barcode Extraction, Extraction i PO Match. Etap jest wymieniony dopiero, gdy ma dane. |
| **Last run** | Jak dawno temu etap był ostatnio uruchamiany. Najedź kursorem, aby zobaczyć dokładny znacznik czasu. **Never run yet** oznacza, że żaden dokument nie dotarł jeszcze do tego etapu. |
| **Status** | Jedna lub więcej plakietek (patrz poniżej). |

Plakietki statusu są niezależnymi sygnałami, a liczby dotyczą zadań:

* Czerwona **Errors (N)**: `N` zadań zakończyło się niepowodzeniem na tym etapie w ciągu ostatnich 24 godzin.
* Bursztynowa **In progress (N)**: `N` zadań jest otwartych (oczekujących lub rozpoczętych), niezależnie od wieku. Zadania zablokowane od dawna są wliczane, więc stale wysoka liczba zasługuje na zbadanie.
* Zielona **OK**: brak błędów w ciągu ostatnich 24 godzin i brak otwartych zadań.

Ponieważ błędy i otwarte zadania są liczone osobno, etap może jednocześnie pokazywać obie plakietki.

## Scheduled Tasks

Karta **Scheduled Tasks** wymienia cykliczne zadania w tle, które utrzymują DocBits w działaniu, na przykład odświeżanie pamięci podręcznej, alerty stanu, limity czasu dokumentów i synchronizacje wychodzące. Zadania te należą do całej instancji DocBits, a nie do Twojej organizacji, więc lista jest taka sama dla każdej organizacji w niej działającej. **Refresh** ponownie ładuje liczby.

<figure><img src="../../.gitbook/assets/infrastructure-scheduled-tasks-20261207-pl.png" alt="Karta Zaplanowane zadania z listą zadań w tle, ostatnim uruchomieniem i statusem"><figcaption><p>Karta Zaplanowane zadania.</p></figcaption></figure>

| Kolumna | Opis |
|--------|-------------|
| **Task** | Nazwa zadania zaplanowanego, w której separatory zastąpiono spacjami. |
| **Last run** | Jak dawno temu zadanie było uruchamiane. Najedź kursorem, aby zobaczyć dokładny znacznik czasu. **Never run yet** oznacza, że jeszcze się nie uruchomiło. |
| **Status** | Stan harmonogramu (patrz poniżej). |

| Status | Znaczenie |
|--------|---------|
| **On schedule** (zielony) | Zadanie działa w oczekiwanym interwale. |
| **Delayed** (czerwony) | Następne uruchomienie jest opóźnione. Zbadaj to lub zgłoś do pomocy technicznej. |
| **Unknown** (szary) | Nie udało się ustalić stanu harmonogramu. |

**Powiązane instrukcje** · [Przepływ Dokumentów](../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) · [Infor Infrastruktura](../../overview-and-basics/infor-infrastructure.md)
