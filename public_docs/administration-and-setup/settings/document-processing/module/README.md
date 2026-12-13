# Moduł

Moduły to opcjonalne funkcje, które włączasz lub wyłączasz dla swojej organizacji. Włączenie modułu udostępnia jego funkcję użytkownikom; niektóre moduły wymagają też dalszej konfiguracji lub dodatkowej subskrypcji, jak zaznaczono poniżej.

Otwórz je w **Ustawienia → Moduł** (grupa na pasku bocznym **Przetwarzanie dokumentów**). Moduły są rozłożone na trzy strony: **Zamówienia i finanse**, **Panele i analityka** i **Integracja dokumentów**. Te strony może otworzyć tylko administrator. Jeśli moduł ma własny przewodnik, jest on podlinkowany w tabelach.

{% hint style="info" %}
**Zmiany są zapisywane od razu.** Każdy przełącznik i każda lista na tych stronach zapisuje się w chwili zmiany i pojawia się krótkie potwierdzenie. Nie ma przycisku **Zapisz** dla całej strony; wyjątki są wymienione w tabelach. Ustawienia obowiązują dla całej organizacji, a nie dla pojedynczego typu dokumentu. Do wyszukiwania ustawień służy **Ustawienia wyszukiwania**: karty bez dopasowania są przyciemnione.
{% endhint %}

Przełączniki uruchamiające funkcję płatną (**Konstruktor przepływu pracy**, **Skanowanie dokumentów**, **Operator DocBits**, **Siła robocza AI**, **Portal dostawców** i **Strumień połączenia BOD**) najpierw pokazują okno potwierdzenia lub wyboru planu. Przełącznik pozostaje wyłączony, dopóki nie potwierdzisz. Sprawdź plan i warunki umowy w tym oknie.

## Order & Finance

Ta strona steruje wszystkim, co dotyczy zamówień zakupu, księgowania i zamówień klientów. Ma cztery karty. Karta **Zamówienie zakupu** jest otwarta po wejściu na stronę; pozostałe są zwinięte, dopóki ich nie klikniesz:

| Karta | Do czego służy |
|-------|----------------|
| **Zamówienie zakupu** (*Dopasowanie i walidacja zamówień*) | Automatyczny eksport po dopasowaniu PO, dashboardy PO i wysyłek, panel wysyłki w PO Matching |
| **Automatyczne rozliczanie** | Automatyczne przypisywanie kont do faktur |
| **Integracja podatkowa Vertex** | Tylko informacja: Vertex konfiguruje się w **Ustawienia → Integracje z rozwiązaniami innych firm** |
| **Przyjmowanie zamówień** | Zamówienia klientów z e-maila lub wklejonego tekstu. Widoczna tylko wtedy, gdy Twoja organizacja ma AI Workforce (DocNet). Zobacz [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md) |

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-pl.png" alt="Strona Zamówienia i finanse w Ustawienia → Moduł z otwartą kartą Zamówienie zakupu oraz zwiniętymi kartami Automatyczne rozliczanie, Integracja podatkowa Vertex i Przyjmowanie zamówień."><figcaption><p>Strona Zamówienia i finanse: karta Zamówienie zakupu jest otwarta, pozostałe trzy karty są zwinięte.</p></figcaption></figure>

### Purchase Order

Ta karta określa, jak samodzielnie może działać dopasowywanie zamówień zakupu i które dashboardy zamówień widzą użytkownicy. Wszystkie przełączniki są wyłączone, dopóki ich nie włączysz.

| Ustawienie | Domyślnie | Co robi | Kto powinien je zmieniać |
|------------|-----------|---------|--------------------------|
| **Automatyczny eksport, jeśli zamówienie zostało dopasowane w 100%** | Wył. | Pozwala DocBits samodzielnie wyeksportować fakturę zaraz po **Auto Match** na ekranie dopasowania zamówienia zakupu. Gdy użytkownik otworzy ekran dopasowania (przyciskiem **PO** na ekranie walidacji lub z dashboardu), DocBits dopasowuje fakturę do zamówienia zakupu i jeśli dopasowanie jest kompletne i nic nie czeka na rozstrzygnięcie, eksportuje ją bez dodatkowego kliknięcia. Nie zmienia to sposobu eksportu dokumentów podczas importu ani w workflowach DocFlow. Faktury są wtedy eksportowane bez ludzkiej kontroli dopasowania, więc włącz to tylko wtedy, gdy reguły dopasowania są wiarygodne. Zobacz [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). | Administrator finansowy, który ufa regułom dopasowania PO |
| **Panel PO** | Wył. | Dodaje dashboard **Purchase Order** do lewego menu. Nie zmienia żadnych danych. | Administratorzy |
| **Limit daty zamówienia** | Puste | Pojawia się obok przełącznika **Panel PO**, gdy ten jest włączony. Dostawcy, którzy otwierają swoje zamówienia zakupu w portalu dostawców, widzą tylko zamówienia utworzone po tej dacie. Kliknij kalendarz, wybierz datę i kliknij **Zapisz**; **Zamknąć** zamyka okno bez zapisu. Puste pole oznacza, że widoczne są wszystkie zamówienia zakupu. Nie filtruje to Twojego własnego dashboardu. | Administratorzy pracujący z portalem dostawców |
| **Zamówienie wysyłki PO** | Wył. | Pokazuje panel **PO Shipment Order** (ilość wysłana, zafakturowana i otwarta dla każdej pozycji) na ekranie dopasowania zamówienia zakupu. Wymaga danych o dostawach z Twojego ERP i nie wpływa na eksport. Zobacz [PO Shipment Order](po-shipment-order-setting.md). | Administratorzy, których ERP dostarcza dane o przyjęciach towaru |
| **Panel zamówień wysyłkowych** | Wył. | Dodaje dashboard **Shipment Order** do lewego menu. Działa niezależnie od **PO Shipment Order**. | Administratorzy |

Oprócz **Automatyczny eksport, jeśli zamówienie zostało dopasowane w 100%** każdy typ dokumentu ma własne uprawnienie **Auto Match and Export permission** (typ dokumentu **More settings → Purchase Order**). Jeśli automatyczny eksport nie działa zgodnie z oczekiwaniami, sprawdź oba.

<figure><img src="../../../../.gitbook/assets/modules-po-date-limit-20261207-pl.png" alt="Karta Zamówienie zakupu z otwartym oknem kalendarza pola Limit daty zamówienia; okno ma przyciski Zapisz i Zamknąć."><figcaption><p>Kliknięcie kalendarza przy polu <strong>Limit daty zamówienia</strong> otwiera okno wyboru daty; <strong>Zapisz</strong> zapisuje datę, <strong>Zamknąć</strong> zamyka okno bez zapisu.</p></figcaption></figure>

### Auto accounting

Auto accounting proponuje przypisania kont i wymiarów dla faktur. Włącz go dopiero wtedy, gdy dostępne są dane podstawowe Twojego ERP. Ikona informacji obok przełącznika przypomina, że działa wyłącznie dla **faktur**.

| Ustawienie | Domyślnie | Co robi |
|------------|-----------|---------|
| **Automatyczne rozliczanie** | Wył. | Udostępnia akcję **Auto Accounting** na fakturach. |
| **Typ** | LN | Twój model księgowy, **LN** lub **M3**. Decyduje o tym, jakie pola pojawiają się niżej. Jeśli typ nigdy nie został zapisany, wyświetlane jest **LN**, więc sprawdź typ przed włączeniem Auto accounting; błędny typ psuje przypisywanie kont. |
| **Konta** | Puste | Lista danych podstawowych z Twoimi kontami, na przykład *chartofaccounts*. Pojawia się, gdy Auto accounting jest włączony. |
| **Rozwijana lista zakresu wymiarów** | Puste | Lista danych podstawowych z zakresami wymiarów. Widoczna dla obu typów; można ją wyczyścić krzyżykiem. |
| **Dimension List Name** (tylko LN) | Puste | Lista danych podstawowych z wymiarami. |
| **Ogólne menu rozwijane** (tylko M3) | Puste | Lista danych podstawowych z wymiarami ogólnymi. Można ją wyczyścić. |
| **Nazwa listy kont PO** (tylko M3) | Puste | Lista danych podstawowych z kontami używanymi do księgowań opartych na PO. |
| **Wyczyść linie księgowe podczas edycji danych podatkowych** | Wył. | Włączone: jeśli faktura ma już linie księgowe, a użytkownik zmieni **Net Amount**, **Tax Code** lub **Tax Country** w linii podatkowej, DocBits prosi o potwierdzenie, a potem usuwa linie księgowe, aby nie wyeksportować nieaktualnych linii. **Anuluj** zachowuje pierwotną wartość. Wyłączone: takie zmiany nie ruszają linii. Zmiana **Invoice Sub Type** zawsze czyści linie. Po potwierdzeniu użytkownicy tracą ręcznie wykonaną pracę księgową. |

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207-pl.png" alt="Otwarta karta Automatyczne rozliczanie z włączonym przełącznikiem Automatyczne rozliczanie, typem M3, listami Konta, Rozwijana lista zakresu wymiarów, Ogólne menu rozwijane i Nazwa listy kont PO oraz przełącznikiem Wyczyść linie księgowe podczas edycji danych podatkowych."><figcaption><p>Karta Automatyczne rozliczanie z typem <strong>M3</strong>: listy danych podstawowych i przełącznik czyszczenia linii księgowych.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-tooltip-20261207-pl.png" alt="Podpowiedź ikony informacji przy przełączniku Wyczyść linie księgowe podczas edycji danych podatkowych, opisująca działanie po włączeniu i po wyłączeniu."><figcaption><p>Ikona informacji przy <strong>Wyczyść linie księgowe podczas edycji danych podatkowych</strong> opisuje oba stany.</p></figcaption></figure>

Listy, które możesz wybrać, pochodzą z danych podstawowych importowanych w **Settings → Lookup Master Data**. Zobacz przewodniki dla [LN](../../../../infor-integration-and-configuration/importing-customer-master-data/ln/auto-accounting.md) i [M3](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/auto-accounting.md) oraz [przewodnik testowania](../../../setup/testing/auto-accounting/README.md).

### Vertex Tax Integration

Karta **Integracja podatkowa Vertex** na tej stronie nie zawiera już żadnych pól. Pokazuje informację *Konfigurację Vertex Tax można teraz przeprowadzić w obszarze Integracje z rozwiązaniami innych firm.* oraz przycisk **Podatek Open Vertex**, który prowadzi do **Ustawienia → Integracje z rozwiązaniami innych firm → Podatek Vertex** (grupa na pasku bocznym **System i administracja**). Dane połączenia, tolerancję i wyzwalacz opisano w [Vertex Tax Verification](../../global-settings/document-types/more-settings/vertex-tax-verification.md).

<figure><img src="../../../../.gitbook/assets/modules-vertex-notice-20261207-pl.png" alt="Otwarta karta Integracja podatkowa Vertex z informacją, że Vertex Tax konfiguruje się w obszarze Integracje z rozwiązaniami innych firm, oraz przyciskiem Podatek Open Vertex."><figcaption><p>Karta Integracja podatkowa Vertex tylko wskazuje Integracje z rozwiązaniami innych firm.</p></figcaption></figure>

### Order Intake

Karta **Przyjmowanie zamówień** steruje agentem, który zamienia zamówienia klientów w sprawdzone zamówienia sprzedaży: aktywacją, tym, o jakie niezgodności agent może pytać klienta, co może samodzielnie wysłać lub wyeksportować, wymaganymi danymi zamówienia, progami dopasowania, kontrolą cen i eksportem do ERP. Każdą pozycję opisano w [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md#jak-aktywować).

<figure><img src="../../../../.gitbook/assets/modules-order-intake-card-20261207-pl.png" alt="Otwarta karta Przyjmowanie zamówień z przełącznikiem Aktywuj panel Przyjmowanie zamówień, przełącznikami Automatyzacja, sekcją Wymagania dotyczące zamówienia, Progi dopasowania z przyciskami Zapisz i Anuluj oraz sekcją Eksport do ERP."><figcaption><p>Karta Przyjmowanie zamówień od przełącznika aktywacji aż do eksportu do ERP.</p></figcaption></figure>

## Dashboards

Strona **Panele i analityka** ma cztery karty w tej kolejności: **Tablice rozdzielcze**, **Panel AI**, **Analityka** i **Dostęp do bazy danych**. Po wejściu otwarta jest tylko karta **Tablice rozdzielcze**; kliknij nagłówek karty, aby otworzyć pozostałe (przy następnym otwarciu strony karty znów są zwinięte). Do wyszukiwania ustawień służy **Ustawienia wyszukiwania**; karty bez dopasowania są przyciemnione. Każdy przełącznik na tej stronie zapisuje się od razu po kliknięciu; nie ma przycisku Save. Poniższe sekcje odpowiadają kartom. Ustawienie zmienia administrator i obowiązuje ono dla całej organizacji.

Karta **Tablice rozdzielcze** włącza dashboardy i funkcje wyszukiwania widoczne dla użytkowników w aplikacji.

<figure><img src="../../../../.gitbook/assets/modules-dashboards-card-20261207-pl.png" alt="Otwarta karta Tablice rozdzielcze z przełącznikami Panel zaawansowanej wysyłki, Panel faktur z polem Limit daty faktury, Arkusz informacyjny PDF, Dokument faktury, Wyszukiwanie pełnotekstowe, Panel analityczny, Dziennik zmian i Inteligencja bezdotykowa oraz pod nimi czterema polami raportu Touchless."><figcaption><p>Karta Tablice rozdzielcze. <strong>Panel analityczny</strong> i <strong>Dziennik zmian</strong> są wyszarzone z pomarańczową ikoną informacji, dopóki AI Document Warehouse jest wyłączony.</p></figcaption></figure>

| Ustawienie | Domyślnie | Co robi | Warto wiedzieć |
|------------|-----------|---------|----------------|
| **Panel zaawansowanej wysyłki** | Wył. | Pokazuje dashboard awizo wysyłki (ASN) i jego pozycję w menu. | Włącz, gdy otrzymujesz awiza wysyłki i chcesz je monitorować. To samo ustawienie występuje też w ustawieniach **Wysyłka i dostawca**, więc zmiana w jednym miejscu zmienia je w obu. |
| **Panel faktur** | Wył. | Udostępnia dostawcom i użytkownikom dashboard faktur. Gdy jest włączony, pojawiają się trzy kolejne pozycje: **Limit daty faktury**, **Arkusz informacyjny PDF** i **Dokument faktury**. | Wyłączenie ukrywa dashboard i te trzy pozycje. Włącz tylko wtedy, gdy dane faktur mają być widoczne dla osób korzystających z dashboardu. |
| **Limit daty faktury** | Puste (wyświetlane jako „-”) | Ogranicza dashboard do faktur utworzonych po wybranej dacie. | Kliknij ikonę kalendarza, wybierz datę i kliknij **Zapisz** w oknie. **Zamknąć** pozostawia zapisaną wartość bez zmian. Data jest pokazywana w Twoim formacie daty. Ikona (i) przy polu mówi: „If date is set, suppliers will be shown invoices created after this date.” Zbyt późna data ukrywa faktury przed dostawcami. |
| **Arkusz informacyjny PDF** | Wył. | Pokazuje każdą fakturę jako wygenerowany PDF karty informacyjnej w podglądzie faktury. | Tylko jedna z opcji **Arkusz informacyjny PDF** i **Dokument faktury** może być włączona. Włączenie jednej wyłącza drugą i resetuje zapisany podgląd faktury. |
| **Dokument faktury** | Wył. | Pokazuje oryginalny dokument faktury jako podgląd faktury. | Zobacz **Arkusz informacyjny PDF**. Wybierz to, gdy dostawcy mają widzieć dokument w takiej postaci, w jakiej dotarł. |
| **Wyszukiwanie pełnotekstowe** | Wył. | Włącza wyszukiwanie w treści Twoich dokumentów. | Włączenie otwiera okno subskrypcji; indeks wyszukiwania jest tworzony po potwierdzeniu. Wyłączenie zapisuje się od razu, **usuwa indeks wyszukiwania** i wyłącza też opcje wyszukiwania wektorowego w ustawieniach Fulltext Search. Ponowne włączenie nie włącza z powrotem opcji wektorowych, a indeks trzeba zbudować od nowa. Zaplanuj wyłączenie z administratorami. Zobacz [Fulltext Search](fulltext-search.md). |
| **Panel analityczny** | Wył. | Włącza obszar analityczny i raport Touchless Intelligence. | Wymaga **AI Document Warehouse** z karty **Panel AI**. Gdy ten jest wyłączony, przełącznik jest wyszarzony, a pomarańczowa ikona informacji mówi „Requires AI Document Warehouse subscription”. Użytkownicy mogą otworzyć analitykę tylko wtedy, gdy są administratorami lub ich rola ma nadane uprawnienie Analytics Dashboard. |
| **Dziennik zmian** | Wył. | Włącza Change Log, czyli historię zmian Twoich obiektów. | Również wymaga **AI Document Warehouse** i jest wyszarzony w ten sam sposób. Jeśli magazyn zostanie później wyłączony, **Panel analityczny** i **Dziennik zmian** zachowują ostatnią wartość, ale nie można ich zmienić, dopóki magazyn nie zostanie ponownie włączony. |
| **Inteligencja bezdotykowa** | Wył. | Pokazuje strony Touchless Intelligence w aplikacji. | Działa razem z **Panel analityczny**: raport otwiera się tylko wtedy, gdy **Panel analityczny** jest włączony, a użytkownik ma dostęp. W przeciwieństwie do dwóch powyższych przełączników ten nie jest wyszarzony, gdy magazyn jest wyłączony. |

### Touchless report settings

Raport Touchless pokazuje, ile dokumentów przeszło bez interwencji w przetwarzanie i ile kosztuje interwencja. Potrzebuje dwóch grup wartości: celu, względem którego mierzy, oraz widoku kosztów. Obie są ustawieniami organizacji.

Cztery pola pod przełącznikiem **Inteligencja bezdotykowa** są widoczne, gdy włączony jest **Panel analityczny**. Pod przełącznikami podpowiedź przypomina, że puste pole używa wartości domyślnej (70 %, 6 min, 40 za godzinę, EUR). DocBits zapisuje pole, gdy tylko je opuścisz, i nie zapisuje wartości, której nie może użyć: czerwony komunikat pod polem oznacza, że wartość nie została zapisana. Akceptowany jest przecinek lub kropka dziesiętna.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="Przełącznik Touchless Intelligence na karcie Dashboards ze wskazówką „Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)” oraz polami Touchless target (pure rate) ze znakiem procentu, Minutes per AP intervention z przyrostkiem min, Cost per AP hour i Currency (ISO code)."><figcaption><p><em>Ilustracja · angielski</em> — Pola raportu Touchless pojawiają się pod przełącznikiem Touchless Intelligence.</p></figcaption></figure>

| Ustawienie | Domyślnie | Dozwolone wartości | Co kontroluje |
|------------|-----------|--------------------|---------------|
| **Cel bezdotykowy (czysta szybkość)** | 70 % | Więcej niż 0 i do 100 | Udział dokumentów, które powinny przejść bez interwencji w przetwarzanie. Raport używa go jako znacznika celu na wykresie wskaźnika. Ustaw cel, który Twoja organizacja uzgodniła dla automatyzacji. |
| **Minuty na interwencję AP** | 6 min | Więcej niż 0 i do 480 | Czas, którego pracownik AP potrzebuje na poprawienie i zwolnienie jednego dokumentu. Używany w widoku kosztów; podaj własną zmierzoną średnią. |
| **Koszt za godzinę AP** | 40 | od 0 do 10 000 | Koszt jednej godziny pracy AP w walucie podanej niżej. Wartość 0 jest dozwolona. |
| **Waluta (kod ISO)** | EUR | Trzyliterowy kod ISO 4217, na przykład `EUR`, `CHF` lub `USD` | Waluta widoku kosztów. DocBits przechowuje kod wielkimi literami i odrzuca wartość, która nie jest kodem waluty. |

Zmiana tych wartości zmienia znacznik celu i kwoty kosztów w raporcie, a nie przetwarzanie dokumentów. API ponownie sprawdza zapisane wartości i dla wartości, z którą nie może pracować, używa domyślnej. Raport i jego obliczenia opisano w [przewodniku Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## AI Dashboard

Karta **Panel AI** zawiera magazyn analityczny. Po wejściu na stronę jest zwinięta.

| Ustawienie | Domyślnie | Co robi | Warto wiedzieć |
|------------|-----------|---------|----------------|
| **AI Document Warehouse** | Wył. | Kopiuje dane Twoich dokumentów do magazynu Clickhouse na potrzeby analityki. | Wymaga subskrypcji Clickhouse: okno prosi o potwierdzenie przed włączeniem przełącznika; do czasu potwierdzenia pozostaje wyłączony. Odblokowuje **Panel analityczny** i **Dziennik zmian** na karcie **Tablice rozdzielcze** oraz dwa poniższe ustawienia. Wyłączenie wyłącza także Reporting Engine i usuwa jego dane dostępowe. |
| **Reporting Engine** (widoczny tylko przy włączonym magazynie; starsze zrzuty ekranu nazywają go **Clickhouse Direct Access**) | Wył. | Tworzy dane dostępowe do odczytu, dzięki którym narzędzia BI mogą czytać magazyn bezpośrednio. | Pokazuje **Username**, **Password**, **Database**, **Host**, **Port** i listę **Available tables for report**; kliknij ikonę kopiowania obok wartości, aby ją skopiować. Hasło jest widoczne jawnym tekstem: nie udostępniaj zrzutów ekranu tej karty i przekazuj dane tylko osobom, które mogą czytać dane analityczne Twojej organizacji. Wyłączenie usuwa dane dostępowe. |
| **Supplier Statistics** (widoczny tylko przy włączonym magazynie) | Wył. | Włącza statystyki dostawców. | DocBits włącza też grupowanie zamówień zakupu, z którego korzystają statystyki. Zobacz przewodnik użytkownika [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Database Access

Karta **Dostęp do bazy danych** po wejściu na stronę jest zwinięta.

<figure><img src="../../../../.gitbook/assets/modules-database-access-20261207-pl.png" alt="Otwarta karta Dostęp do bazy danych z włączonym przełącznikiem Dostęp do bazy danych i danymi dostępowymi tylko do odczytu Nazwa użytkownika, Hasło, Baza danych, Gospodarz i Port z ikonami kopiowania, a pod nimi lista Dostępne tabele dla raportu. Wartości na zrzucie są wartościami zastępczymi."><figcaption><p>Karta Dostęp do bazy danych z włączonym przełącznikiem <strong>Dostęp do bazy danych</strong>. Wartości danych dostępowych na tym zrzucie są wartościami zastępczymi.</p></figcaption></figure>

| Ustawienie | Domyślnie | Co robi | Warto wiedzieć |
|------------|-----------|---------|----------------|
| **Dostęp do bazy danych** | Wył. | Daje Twojej organizacji użytkownika bazy danych tylko do odczytu dla narzędzi SQL i BI. | Włączenie otwiera okno subskrypcji. Po potwierdzeniu pojawiają się **Nazwa użytkownika**, **Hasło**, **Baza danych**, **Gospodarz**, **Port** i lista **Dostępne tabele dla raportu**, każde z ikoną kopiowania. Wyłączenie usuwa dane dostępowe. Zobacz [Bezpośredni dostęp do bazy danych](how-to-create-database-access-for-a-specific-organization-user/README.md). |

**Reporting Engine** (karta **Panel AI**) i **Dostęp do bazy danych** to dwa różne dostępy: pierwszy czyta magazyn analityczny, drugi czyta bazę danych aplikacji. Dane dostępowe obu traktuj jako poufne.

## Shipping & Supplier

Ta karta znajduje się na stronie **Integracja dokumentów**. Domyślnie jest zwinięta; otwórz ją, aby zobaczyć przełącznik.

| Ustawienie | Opis |
|------------|------|
| **Portal dostawców** | Włącza portal dostawców do współpracy z dostawcami. **Efekt:** przełącznik tylko udostępnia portal Twojej organizacji; nie zaprasza ani nie rejestruje żadnego dostawcy. **Zależności:** włączenie otwiera okno subskrypcji, a ustawienie jest zapisywane dopiero po potwierdzeniu; wyłączenie zapisuje się bezpośrednio. **Domyślnie:** wyłączone. Konfigurację portalu i zaproszenia opisuje [przewodnik Supplier Portal](../../../setup/supplier-portal/README.md). |

## Document Type

Ta karta znajduje się na stronie **Integracja dokumentów** i jest domyślnie otwarta. Ustawienia występują w kolejności tabeli. O ile wiersz nie mówi inaczej, przełącznik jest **wyłączony**, dopóki administrator go nie włączy, i zapisuje się natychmiast.

<figure><img src="../../../../.gitbook/assets/modules-document-type-top-20261207-pl.png" alt="Początek karty Typ dokumentu na stronie Integracja dokumentów z przełącznikami Konstruktor przepływu pracy, Tryb adnotacji, Pokaż raport, Wiadomości e-mail przychodzące, Modele i etykiety, Skrypt dokumentu, Skanowanie dokumentów, Ekstrakcja kodów kreskowych/kodów QR z polem Wybierz oraz Niestandardowe dane główne."><figcaption><p>Pierwsze wiersze karty Typ dokumentu, od <strong>Konstruktor przepływu pracy</strong> do <strong>Niestandardowe dane główne</strong>.</p></figcaption></figure>

| Ustawienie | Co robi i kiedy je zmieniać | Zależności, skutek i ryzyko |
|------------|-----------------------------|-----------------------------|
| **Konstruktor przepływu pracy** | Główny przełącznik DocFlow, silnika workflowów do routingu, kroków zatwierdzania, warunków i działań następczych. Włącz go, gdy dokumenty mają przechodzić zdefiniowane kroki. Okno prosi o wybór planu (DocFlow Standard, opcjonalnie DocFlow Advanced). | Włączenie uruchamia subskrypcję; ustawienie jest aktywowane dopiero po potwierdzeniu. **Wyłączenie anuluje subskrypcję i zatrzymuje wszystkie workflowy organizacji.** Najpierw uzgodnij to z właścicielami workflowów i z warunkami umowy. Zobacz [Workflow Builder](workflow-builder.md). |
| **Tryb adnotacji** | Użytkownicy mogą umieszczać notatki na dokumencie podczas walidacji i zatwierdzania. Adnotacje są dołączane przy eksporcie dokumentu do Infor IDM. Włącz, jeśli recenzenci mają komentować bezpośrednio na dokumencie. | Brak zależności. Niskie ryzyko. Zobacz [Annotation Mode](annotation-mode.md). |
| **Pokaż raport** | Dodaje **Report** do menu głównego, aby użytkownicy mogli otworzyć stronę raportowania. Wyłącz, aby usunąć pozycję z menu. | Brak zależności. Niskie ryzyko. Zobacz [Show Report](show-report.md). |
| **Wiadomości e-mail przychodzące** | Pokazuje sekcję **Inbound Emails** w **Ustawienia → Przetwarzanie dokumentów → Import** z adresem importu, listą dozwolonych nadawców i odpowiedzią o błędzie. Włącz przed przekazywaniem dokumentów na adres importu. | Sam przełącznik tylko pokazuje sekcję; adres importu i dozwolonych nadawców konfiguruje się tam. Średnie ryzyko: otwiera skrzynkę, przez którą dokumenty trafiają do organizacji, więc utrzymuj aktualną listę dozwolonych nadawców. Zobacz [Inbound Emails](inbound-emails.md). |
| **Modele i etykiety** | Pokazuje kartę **AI Models** w **Ustawienia → Przetwarzanie dokumentów → Classify & Extract**, gdzie zarządza się własnymi modelami. Włącz tylko wtedy, gdy organizacja trenuje lub utrzymuje własne modele. | Brak zależności. Wyłączenie ukrywa kartę. Zobacz [Models & Labels](models-and-labels.md). |
| **Skrypt dokumentu** | Zezwala na własne skrypty dokumentów. Po włączeniu lista typów dokumentów oferuje dla każdego typu link **Scripts**, a ekrany walidacji i zatwierdzania pokazują przycisk dziennika skryptów z liczbą błędów skryptów. Włącz tylko wtedy, gdy organizacja używa skryptów dokumentów. | Tylko dla administratorów, którzy znają skutki działania skryptu. Wyłączenie usuwa te punkty wejścia. |
| **Skanowanie dokumentów** | Dodaje przycisk **Scan Document** do dashboardu, aby użytkownicy mogli tworzyć dokumenty za pomocą lokalnego skanera. | Włączenie otwiera okno subskrypcji; ustawienie jest zapisywane po potwierdzeniu. Oprogramowanie skanera musi być zainstalowane na komputerze użytkownika. Zobacz [Doc Scan](doc-scan.md). |
| **Ekstrakcja kodów kreskowych/kodów QR** | Odczytuje kody kreskowe i kody QR podczas przetwarzania dokumentu. Po włączeniu pojawia się pole **Wybierz**; wybierz typy kodów, które DocBits ma odczytywać (QR-CODE, EAN-2, EAN-5, EAN-8, EAN-13, UPC-A, UPC-E, ISBN-10, ISBN-13, COMPOSITE, I25, DATABAR, DATABAR-EXP, CODABAR, CODE-39, CODE-93, CODE-128, PDF-417 i SQ-CODE). | Wybierz tylko typy kodów, które naprawdę występują w Twoich dokumentach. Odczytane wartości są podstawą dla [Barcode Assignment](barcode-assignment.md). Zobacz [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Niestandardowe dane główne** | Pozwala podłączyć własne API jako źródło danych podstawowych: odblokowuje okno niestandardowych danych podstawowych w Lookup Master Data (**ERP API Data**). Włącz, gdy Twoje dane podstawowe nie są dostarczane przez jedno ze standardowych połączeń. | Wymaga punktu końcowego API Twojego systemu. Zobacz [Custom Master Data](../../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md). |
| **Zadania i powiadomienia** | Włącza zarządzanie zadaniami: użytkownicy przypisują sobie dokumenty i otrzymują powiadomienia. Po włączeniu poniżej pojawiają się cztery kolejne wiersze: **Liczba zadań na pulpicie**, **Zezwalaj na filtr „Wszystkie” dla użytkowników niebędących administratorami**, **Usuwanie zadań przez użytkowników niebędących administratorami** i **Zamykanie zadań przez użytkowników niebędących administratorami**. | Wyłączenie wyłącza także **Liczba zadań na pulpicie**. Opcje usuwania i ukończenia decydują, co użytkownicy niebędący administratorami mogą robić z zadaniami; administratorzy nigdy nie są ograniczani. **Zamykanie zadań przez użytkowników niebędących administratorami** wpływa też na przepływ zatwierdzania: przy ograniczeniu otwarte zadania są odrzucane automatycznie, gdy dokument w zatwierdzaniu zostaje cofnięty do walidacji. Wszystkie opcje i ich wartości domyślne opisano w [Tasks & Notifications](tasks-and-notifications.md). |
| **Operator DocBits** | Włącza DocBits Operator, automatyzację przeglądarki wykonującą zadania na podstawie instrukcji. Pojawia się wtedy w nawigacji głównej. | Włączenie otwiera okno subskrypcji; ustawienie jest zapisywane po potwierdzeniu. Zobacz [DocBits Operator](../../../../advanced-functions-and-tools/docbits-operator/README.md). |
| **Siła robocza AI** | Włącza aplikację AI Workforce (wcześniejsza nazwa to DocNet): zespół AI, który obsługuje przypadki pomijane przez Twoje reguły. | Włączenie otwiera okno subskrypcji; ustawienie jest zapisywane po potwierdzeniu. Gdy jest wyłączone, strony AI Workforce nie można otworzyć. Zobacz [AI Workforce](../../../../advanced-functions-and-tools/ai_workforce/README.md). |
| **Company Brain** | Włącza Company Brain: czat z własnymi dokumentami, z bazami wiedzy, agentami i automatyzacjami. Po włączeniu Company Brain pojawia się w lewym menu, a pod przełącznikiem pojawia się blok **Functions**. | Zapisuje się bezpośrednio, bez okna. Blok **Functions** widzą tylko administratorzy. Company Brain przetwarza Twoje dokumenty za pomocą AI, więc przed włączeniem zaangażuj osobę odpowiedzialną za ochronę danych. Zobacz [Company Brain](../../../../advanced-functions-and-tools/knowledge-assistant/README.md) i funkcje poniżej. |
| **Aktualizator listy kontroli dostępu IDM** | Mapuje status ACL dokumentów eksportowanych do Infor IDM. Po włączeniu możesz przesłać **Plik mapowania ION** i prowadzić tabelę z kolumnami Infor-Doctype, Old-ACL, New-ACL i Actions. **Add** otwiera okno **Add IDM ACL Mapping** (IDM Document Type, Current IDM ACL status, New IDM ACL status). | Tylko dla eksportu do Infor IDM. Wysokie ryzyko: błędne mapowanie nadaje wyeksportowanym dokumentom złe prawa dostępu, więc niech sprawdzi je administrator Infor. Zobacz [IDM ACL Updater](idm-acl-updater.md). |
| **Przypisanie kodu kreskowego** | Dodaje przycisk kodu kreskowego do paska narzędzi walidacji, aby walidujący mogli przypisać wartość kodu do pola. | Najlepiej działa razem z **Ekstrakcja kodów kreskowych/kodów QR**. Niskie ryzyko. Zobacz [Barcode Assignment](barcode-assignment.md). |
| **Ustaw znak ujemny dla not kredytowych** | Dla faktur, których typem jest **credit note**, kwoty są zamieniane na ujemne; po zmianie typu z powrotem na **invoice** są znów dodatnie. Wyłącz tylko wtedy, gdy Twój system docelowy sam obsługuje znak. | Zależy od poprawnego typu faktury. Średnie ryzyko: zmienia księgowane kwoty. Jeśli ustawienie nigdy nie zostało zapisane, przetwarzanie traktuje je jako włączone, choć przełącznik może być pokazany jako wyłączony. Zobacz [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |
| **Pomiń hybrydową ekstrakcję PDF-XML** | Przetwarza PDF-y ZUGFeRD/Factur-X przez OCR i ignoruje osadzoną fakturę XML. Oryginalny PDF z XML pozostaje zapisany. Przeznaczone dla organizacji bez obowiązku e-fakturowania, na przykład organizacji amerykańskich. | W UE i w Niemczech pozostaw **wyłączone**, ponieważ prawnie wiążącą fakturą jest e-faktura ustrukturyzowana. Zobacz [Skip Hybrid PDF XML Extraction](skip-hybrid-pdf-xml-extraction.md). |

<figure><img src="../../../../.gitbook/assets/modules-document-type-tasks-ai-20261207-pl.png" alt="Karta Typ dokumentu z włączonymi Zadania i powiadomienia i ich czterema podwierszami: Liczba zadań na pulpicie, Zezwalaj na filtr „Wszystkie” dla użytkowników niebędących administratorami, Usuwanie zadań przez użytkowników niebędących administratorami i Zamykanie zadań przez użytkowników niebędących administratorami, a dalej Operator DocBits, Siła robocza AI i Company Brain."><figcaption><p><strong>Zadania i powiadomienia</strong> z czterema podwierszami, a dalej <strong>Operator DocBits</strong>, <strong>Siła robocza AI</strong> i <strong>Company Brain</strong>.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-document-type-idm-barcode-20261207-pl.png" alt="Dolna część karty Typ dokumentu z Aktualizator listy kontroli dostępu IDM (pole Plik mapowania ION i tabela Infor-Doctype, Old-ACL, New-ACL, Akcje), Przypisanie kodu kreskowego, Ustaw znak ujemny dla not kredytowych i Pomiń hybrydową ekstrakcję PDF-XML."><figcaption><p><strong>Aktualizator listy kontroli dostępu IDM</strong>, <strong>Przypisanie kodu kreskowego</strong>, <strong>Ustaw znak ujemny dla not kredytowych</strong> i <strong>Pomiń hybrydową ekstrakcję PDF-XML</strong>.</p></figcaption></figure>

### Company Brain functions

Pod **Company Brain** blok **Functions** (widoczny dla administratorów, gdy Company Brain jest włączony) pozwala wybrać, z których funkcji Company Brain korzysta Twoja organizacja. Zmiana zaczyna obowiązywać po ponownym otwarciu Company Brain; przypomina o tym komunikat pod listą. Wiersza z napisem **Not available in this version.** nie można włączyć. Wiersz z napisem **Switch on "..." first.** wymaga najpierw innej funkcji (**Skills** wymaga **Code sandbox**). Jeśli listy nie da się wczytać, blok pokazuje błąd z przyciskiem **Try again**.

| Funkcja | Co robi |
|---------|---------|
| **Web search** | Odpowiedzi mogą korzystać z wyszukiwania w sieci, gdy pytanie wymaga aktualnych informacji. |
| **Import from web addresses** | Dodawanie stron internetowych do bazy wiedzy na podstawie adresu. |
| **Data sources** | Podłączanie zewnętrznych źródeł i synchronizowanie baz wiedzy. |
| **Code sandbox** | Agenci mogą uruchamiać kod w izolowanym środowisku. |
| **Skills** | Agenci mogą korzystać z gotowych umiejętności wielokrotnego użytku. Wymaga code sandbox. |
| **Local browser** | Agenci mogą otwierać i czytać strony w przeglądarce. |
| **Memory** | Asystent zapamiętuje fakty z wcześniejszych czatów. Przed włączeniem sprawdź zasady ochrony danych. |
| **Speech input** | Zadawanie pytań głosem. |
| **Own models** | Używanie modeli językowych, które organizacja podłącza samodzielnie. Przed włączeniem sprawdź, dokąd trafiają dane. |
| **Channels** | Korzystanie z asystenta z podłączonych kanałów czatu. |
| **MCP services** | Podłączanie zewnętrznych usług narzędziowych dla agentów. Przed włączeniem sprawdź zasady bezpieczeństwa. |
| **Images and multimodal** | Rozumienie obrazów w dokumentach i czatach. |

## BOD Connection Stream

Ta karta znajduje się na stronie **Integracja dokumentów** i jest domyślnie zwinięta. Ikona informacji obok przełącznika mówi **Cloud only feature**: strumień jest celem przepływu danych dla klientów chmurowych Infor.

| Ustawienie | Opis |
|------------|------|
| **Strumień połączenia BOD** | Włącza integrację BOD (Business Object Document). **Efekt:** włączenie otwiera okno potwierdzenia; po potwierdzeniu połączenie jest tworzone jako subskrypcja, a DocBits generuje **Nazwa strumienia**. Wyłączenie anuluje subskrypcję strumienia. **Domyślnie:** wyłączone. |
| **Nazwa strumienia** | Pojawia się, gdy przełącznik jest włączony. Pole jest tylko do odczytu; skopiuj nazwę ikoną kopiowania i wprowadź ją w Infor OS w **ION → Data Flows**. Zobacz [Stream for Cloud Customers](../../../../infor-integration-and-configuration/exporting-to-infor/stream-for-cloud-customers.md). |

<figure><img src="../../../../.gitbook/assets/modules-shipping-bod-20261207-pl.png" alt="Strona Integracja dokumentów z kartą Wysyłka i dostawca z przełącznikiem Portal dostawców oraz kartą Strumień połączenia BOD z przełącznikiem i polem Nazwa strumienia tylko do odczytu z ikoną kopiowania. Nazwa strumienia jest wartością zastępczą."><figcaption><p>Karty <strong>Wysyłka i dostawca</strong> i <strong>Strumień połączenia BOD</strong> (nazwa strumienia jest wartością zastępczą).</p></figcaption></figure>

## Analytics

Karta **Analityka** ma jeden przełącznik, **Use PostgreSQL for Quality Analytics**. Wybiera on, skąd analizy jakości czytają dane. Zmiana zapisuje się od razu i nie pojawia się żaden komunikat potwierdzenia. Teksty na tej karcie są pokazywane po angielsku w każdym języku interfejsu.

<figure><img src="../../../../.gitbook/assets/modules-analytics-card-20261207-pl.png" alt="Otwarta karta Analityka z przełącznikiem Use PostgreSQL for Quality Analytics i tabelą Feature Comparison dla Prometheus i PostgreSQL."><figcaption><p>Karta Analityka z przełącznikiem i porównaniem funkcji.</p></figcaption></figure>

| | Prometheus (przełącznik wyłączony) | PostgreSQL (przełącznik włączony) |
|---|---|---|
| Trwałość danych | Resetowane przy każdym wdrożeniu | Przechowywane przez 90 dni |
| Analiza trendów | Nie | Tak |
| Lista najgorszych pól | Nie | Tak |
| Wskaźnik aktualności danych | Nie | Tak |
| Aktualizacje w czasie rzeczywistym | Natychmiast | Odświeżanie co 15 minut |

Domyślnie przełącznik jest wyłączony. Włącz go, jeśli chcesz mieć trendy i listę pól o najgorszych wynikach. Pozostaw wyłączony, jeśli potrzebujesz tylko widoku na żywo.

## Samouczek wideo: Przegląd ustawień i moduły

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/pl.mp4" %}
Przegląd ustawień i moduły w DocBits
{% endembed %}

Film pokazuje pięć grup przeglądu ustawień, wyszukiwarkę i szybkie linki oraz to, czym sterują trzy strony modułów.
