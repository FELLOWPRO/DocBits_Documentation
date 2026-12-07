# Moduł

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-pl.png" alt="Moduły zamówień i finansów w istniejącym stanie konfiguracji."><figcaption><p>Moduły zamówień i finansów w istniejącym stanie konfiguracji.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-pl.png" alt="Moduły integracji dokumentów: skrypty, skanowanie dokumentów, ekstrakcja kodów kreskowych i niestandardowe dane podstawowe."><figcaption><p>Moduły integracji dokumentów: skrypty, skanowanie dokumentów, ekstrakcja kodów kreskowych i niestandardowe dane podstawowe.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/module-dashboards-card-en-20261109.png" alt="Karta Dashboards w Settings → Document Processing → Module → Dashboards &amp; Analytics: przełączniki Advance Shipment Dashboard, Invoice Dashboard z Invoice Date Limit, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log i Touchless Intelligence oraz pod ostatnim przełącznikiem cztery pola raportu Touchless."><figcaption><p>Karta Dashboards z przełącznikami i polami raportu Touchless.</p></figcaption></figure>

Moduły to opcjonalne funkcje, które włączasz lub wyłączasz dla swojej organizacji. Włączenie modułu udostępnia jego funkcję użytkownikom; niektóre moduły wymagają też dalszej konfiguracji lub dodatkowej subskrypcji, jak zaznaczono poniżej.

Otwórz je w **Settings → Document Processing → Module** (grupa na pasku bocznym **Document Processing**). Moduły są rozłożone na trzy strony: **Order & Finance**, **Dashboards & Analytics** i **Document Integration**. Jeśli moduł ma własny przewodnik, jest on podlinkowany w tabelach.

## Zamówienie zakupu

Ustawienia PO Matching i walidacji.

| Ustawienie | Opis |
|---------|-------------|
| **Auto Export if PO matched 100%** | Automatycznie eksportuje dokument, gdy dopasowanie PO osiągnie 100%. Zobacz [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). |
| **PO Dashboard** | Włącza dashboard zamówień zakupu. Zawiera pole **PO Date Limit**, które ogranicza dane PO według daty. |
| **PO Shipment Order** | Włącza przetwarzanie zleceń wysyłkowych powiązanych z zamówieniami zakupu. Zobacz [PO Shipment Order](po-shipment-order-setting.md). |
| **Shipment Order Dashboard** | Włącza dedykowany dashboard dla zleceń wysyłkowych. |

## Automatyczne księgowanie

| Ustawienie | Opis |
|---------|-------------|
| **Auto Accounting** | Włącza automatyczne księgowanie dokumentów. Wybierz typ ERP (na przykład Infor ERP / SAP lub M3). |

## Panele

| Ustawienie | Opis |
|---------|-------------|
| **Advance Shipment Dashboard** | Dashboard do monitorowania zaawansowanych działań związanych z wysyłkami. |
| **Invoice Dashboard** | Dashboard do monitorowania i analizy faktur. Przy włączonym przełączniku **Invoice Date Limit** ogranicza faktury ładowane przez dashboard do tych od danej daty włącznie. |
| **Full Text Search** | Włącza wyszukiwanie pełnotekstowe we wszystkich dokumentach. Zobacz [Fulltext Search](fulltext-search.md). |
| **Analytics Dashboard** | Włącza dashboard z przeglądem analitycznym i jego raport Touchless Intelligence. |
| **Change log** | Włącza Change Log. |
| **Touchless Intelligence** | Włącza raport Touchless Intelligence. Wartości celu i kosztów raportu ustawia się w polach pod przełącznikiem. |

### Ustawienia raportu Touchless

Raport Touchless pokazuje, ile dokumentów przeszło bez interwencji w przetwarzanie i ile kosztuje interwencja. Potrzebuje dwóch grup wartości: celu, względem którego mierzy, oraz widoku kosztów. Obie są ustawieniami organizacji.

Cztery pola pod przełącznikiem **Touchless Intelligence** są widoczne, gdy włączony jest **Analytics dashboard**. Pozostaw pole puste, aby użyć wartości domyślnej pokazanej w jego tekście zastępczym: 70 %, 6 min, 40 za godzinę, EUR. DocBits zapisuje pole, gdy tylko je opuścisz, i nie zapisuje wartości, której nie może użyć.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="Przełącznik Touchless Intelligence na karcie Dashboards ze wskazówką „Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)” oraz polami Touchless target (pure rate) ze znakiem procentu, Minutes per AP intervention z przyrostkiem min, Cost per AP hour i Currency (ISO code)."><figcaption><p>Pola raportu Touchless pojawiają się pod przełącznikiem Touchless Intelligence.</p></figcaption></figure>

| Ustawienie | Wartość domyślna | Co kontroluje |
|---------|------------------|---------------|
| **Touchless target (pure rate)** | 70 % | Udział dokumentów, które powinny przejść bez interwencji w przetwarzanie. Raport używa go jako znacznika celu na wykresie wskaźnika. |
| **Minutes per AP intervention** | 6 min | Czas, którego pracownik AP potrzebuje na poprawienie i zwolnienie jednego dokumentu. |
| **Cost per AP hour** | 40 | Koszt jednej godziny pracy AP w walucie podanej poniżej. |
| **Currency (ISO code)** | EUR | Waluta widoku kosztów, jako trzyliterowy kod ISO 4217, na przykład `EUR`, `CHF` lub `USD`. DocBits przechowuje kod wielkimi literami i odrzuca wartość, która nie jest kodem waluty. |

Raport i jego obliczenia opisano w [przewodniku Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## Dostęp do bazy danych

| Ustawienie | Opis |
|---------|-------------|
| **DB Access** | Włącza bezpośredni dostęp do bazy danych dla organizacji. Zobacz [Bezpośredni dostęp do bazy danych](how-to-create-database-access-for-a-specific-organization-user/README.md). |

## Panel AI

Te przełączniki są zgrupowane w sekcji **AI Dashboard** na stronie **Settings → Document Processing → Module → Dashboards & Analytics**. **AI Document Warehouse** wymaga subskrypcji Clickhouse; **Clickhouse Direct Access** i **Supplier Statistics** pojawiają się dopiero po włączeniu **AI Document Warehouse**.

| Ustawienie | Opis |
|---------|-------------|
| **AI Document Warehouse** | Analityka magazynu dokumentów oparta na AI. |
| **Clickhouse Direct Access** | Włącza bezpośredni dostęp do bazy danych Clickhouse. |
| **Supplier Statistics** | Włącza statystyki i raportowanie na poziomie dostawców. Zobacz przewodnik użytkownika [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Wysyłka i dostawca

| Ustawienie | Opis |
|---------|-------------|
| **Supplier Portal** | Włącza portal dostawców, umożliwiający współpracę z dostawcami. |

## Typ dokumentu

| Ustawienie | Opis |
|---------|-------------|
| **Workflow Builder** | Tworzenie i dostosowywanie workflowów przetwarzania dokumentów. |
| **Annotation Mode** | Pozwala użytkownikom adnotować dokumenty w widoku walidacji. Zobacz [Annotation Mode](annotation-mode.md). |
| **Show Report** | Włącza generowanie raportów dla dokumentów. |
| **Inbound Emails** | Włącza obsługę przychodzących e-maili dla poszczególnych typów dokumentów. Zobacz [Inbound Emails](inbound-emails.md). |
| **Models & Labels** | Zarządzanie modelami AI i etykietami do rozpoznawania dokumentów. |
| **Document Script** | Włącza własne skrypty do przetwarzania dokumentów. |
| **Document Scan** | Włącza funkcję skanowania dokumentów. Zobacz [Doc Scan](doc-scan.md). |
| **Bar-Code/QR Code Extraction** | Wyodrębnia dane z kodów kreskowych i kodów QR w dokumentach. Wybierz obsługiwane typy kodów. Zobacz [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Custom Master Data** | Włącza własne pola danych podstawowych. |
| **Tasks & Notifications** | Włącza zarządzanie zadaniami i powiadomienia. Zawiera przełącznik **Dashboard Tasks Count**. Zobacz [Tasks & Notifications](tasks-and-notifications.md). |
| **DocBits Operator** | Włącza funkcję automatyzacji przeglądarki DocBits Operator. |
| **DocNet** | Włącza DocNet, czyli sieciową wymianę dokumentów. |
| **IDM ACL Updater** | Aktualizuje listy kontroli dostępu (ACL) w Infor Document Management. Prześlij plik ION-Mapping i skonfiguruj mapowania Infor-Doctype na ACL. Zobacz [IDM ACL Updater](idm-acl-updater.md). |
| **Barcode Assignment** | Włącza przypisywanie kodów kreskowych do dokumentów. Zobacz [Barcode Assignment](barcode-assignment.md). |
| **Set Negative Sign For Credit Notes** | Automatycznie stosuje znak ujemny do kwot not kredytowych. Zobacz [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |

## Strumień połączenia BOD

| Ustawienie | Opis |
|---------|-------------|
| **BOD Connection Stream** | Włącza integrację BOD (Business Object Document). Wyświetla **Stream Name** używaną w połączeniu. |

## Analityka

| Ustawienie | Opis |
|---------|-------------|
| **Use PostgreSQL for Quality Analytics** | Przełączanie między Prometheus (czas rzeczywisty, dane resetowane przy wdrożeniu) a PostgreSQL (trwałe przez 90 dni, analiza trendów, najgorzej działające pola). |

## Integracja podatkowa Vertex

| Ustawienie | Opis |
|---------|-------------|
| **Vertex Tax Integration** | Włącza obliczanie podatków przez Vertex. Skonfiguruj **Base URL**, **Client ID** i **Client Secret**. Użyj **Test Connection**, aby zweryfikować połączenie. |

## Samouczek wideo: Przegląd ustawień i moduły

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/pl.mp4" %}
Przegląd ustawień i moduły w DocBits
{% endembed %}

Film pokazuje pięć grup przeglądu ustawień, wyszukiwarkę i szybkie linki oraz to, czym sterują trzy strony modułów.
