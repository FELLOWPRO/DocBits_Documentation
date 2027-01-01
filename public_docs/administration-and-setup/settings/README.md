# Ustawienia

[Konfiguracja i odbiór](../../practice/implementation.md) · [Automatyzacja Testów Faktur z DocBits](../../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md)

[Infor LN](../../practice/erp-ln.md) · [Infor M3](../../practice/erp-m3.md) · [Infor CSD](../../practice/erp-csd.md) · [SAP](../../practice/erp-sap.md)

Codziennie sprawdzaj oczekujące importy i eksporty. Co tydzień grupuj błędy według źródła i reguły. Co miesiąc sprawdzaj uprawnienia grup i zastępstwa. Zapisuj organizację, poprzednią wartość i oczekiwany efekt każdej zmiany.

[Co chcesz zrobić w DocBits?](../../practice/README.md) · [Asystent ustawień](settings-assistant/README.md) · [50 przykładów według zadania](../../practice/50-cases.md)

Potrzebujesz pomocy z ustawieniem? Zapytaj [Settings Assistant](settings-assistant/README.md).

## Samouczek wideo: przegląd Ustawień i modułów

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/pl.mp4" %}
Przegląd ustawień i modułów w DocBits
{% endembed %}

Film pokazuje pięć grup przeglądu Ustawień, wyszukiwanie i szybkie linki oraz to, czym sterują trzy strony modułów.

<figure><img src="../../.gitbook/assets/site-extra-settings-overview-pl.png" alt="Przegląd ustawień z pięcioma grupami, polem wyszukiwania i szybkimi linkami"><figcaption><p>Przegląd Ustawień z pięcioma grupami i szybkimi linkami.</p></figcaption></figure>

W obszarze **Settings** administratorzy konfigurują DocBits dla swojej organizacji: kto może w nim pracować, jak dokumenty są importowane, przetwarzane i eksportowane, jakie wiadomości są wysyłane oraz jak DocBits łączy się z innymi systemami. Ustawienia są przeznaczone dla administratorów. Zmiana wpływa na aktywne dokumenty i innych użytkowników od razu po zapisaniu, dlatego nowe konfiguracje najpierw wypróbuj w organizacji testowej.

## Od czego zacząć?

| Chcę... | Otwórz Settings → | Strona |
|---|---|---|
| Zmienić nazwę firmy, adres lub identyfikatory prawne | Organization & Access → Company Information | [Company Information](global-settings/company-information/README.md) |
| Dodać użytkownika lub zmienić rolę | Organization & Access → Users | [Users](global-settings/groups-users-and-permissions/users/README.md) |
| Ograniczyć, kto widzi które dokumenty | Organization & Access → Groups and Permissions | [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md) |
| Nadać aplikacji kolory mojej firmy | Organization & Access → Appearance | [Appearance](appearance.md) |
| Skonfigurować nowy rodzaj dokumentu (pola, tabele, skrypty) | Document Processing → Document Types | [Document Types](global-settings/document-types/README.md) |
| Odbierać dokumenty e-mailem, przez FTP lub przesyłanie plików | Document Processing → Import | [Import](document-processing/import/README.md) |
| Wysyłać przetworzone dokumenty do ERP | Document Processing → Export | [Export](document-processing/export/README.md) |
| Uzyskać klucz API lub skonfigurować logowanie jednokrotne | System & Administration → Integration & SSO | [Integration](global-settings/integration/README.md) |
| Łączenie z Infor ION lub Vertex Tax | System i administracja → Integracje z rozwiązaniami innych firm | [Integracje z rozwiązaniami innych firm](third-party-integrations.md) |
| Zmienić, kto otrzymuje alerty e-mail | Communication & Notifications → Email Notification | [Email Notification](global-settings/email-notification/README.md) |

Użyj pola wyszukiwania u góry przeglądu Ustawień, aby znaleźć dowolną stronę po nazwie; szybkie linki prowadzą do najczęściej używanych stron.

## Pięć grup

Menu po lewej stronie i przegląd grupują strony według przeznaczenia. Niektóre strony mają podstrony, na przykład Document Types zawiera Classification and Extraction oraz OCR Settings.

## 1. Organization & Access

Zarządzaj profilem firmy i kontroluj, kto ma do czego dostęp.

* **Company Information**: nazwa firmy, adres, NIP i inne identyfikatory prawne. Zobacz [Company Information](global-settings/company-information/README.md).
* **Users**: dodawanie, edytowanie i dezaktywowanie kont użytkowników oraz przypisywanie ról (Admin, System Admin). Zobacz [Users](global-settings/groups-users-and-permissions/users/README.md).
* **Sub-Organizations**: tworzenie podorganizacji i zarządzanie nimi w konfiguracjach z wieloma podmiotami. Zobacz [Sub-Organizations](global-settings/groups-users-and-permissions/sub-organizations/README.md).
* **Groups and Permissions**: definiowanie grup użytkowników i szczegółowych uprawnień każdej grupy. Zobacz [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md).
* **Subscription Plan**: Twój plan, aplikacje, które obejmuje, i jego wykorzystanie. Zobacz [Subscription Plan](global-settings/subscription-plan/README.md).
* **Infrastructure**: komponenty DocBits i region, w którym działa Twoja organizacja. Zobacz [Infrastructure](infrastructure.md).
* **Appearance**: kolory organizacji, promień narożników, gęstość i czcionka; cała aplikacja stosuje ten motyw w trybie jasnym i ciemnym. Zobacz [Appearance](appearance.md).

## 2. Document Processing

Konfiguruj sposób importowania, przetwarzania i eksportowania dokumentów.

* **Documents Expiry**: reguły automatycznego usuwania dokumentów (np. usuwanie po 48 godzinach lub 1 tygodniu). Zobacz [Documents Expiry](document-processing/documents-expiry.md).
* **Document Types**: definiowanie i konfigurowanie typów dokumentów przetwarzanych przez DocBits (Invoices, Orders, Delivery Notes itd.), wraz z polami, kolumnami tabel i skryptami. Zobacz [Document Types](global-settings/document-types/README.md).
  * **Classification and Extraction**: dzielenie dokumentów, format kwot, metody ekstrakcji tabel, reguły klasyfikacji i modele AI. Zobacz [Classification and Extraction](document-processing/classification-and-extraction/README.md).
  * **OCR Settings**: progi jakości OCR, korzystanie z E-Text, wersja AI OCR i zachowanie ekstrakcji tabel. Zobacz [OCR Settings](document-processing/ocr-settings.md).
* **Import**: jak dokumenty trafiają do DocBits: przez e-mail (IMAP/Office 365), FTP lub przesyłanie plików, wraz z typami plików i limitami stron. Zobacz [Import](document-processing/import/README.md).
* **Lookup Master Data**: jak wyodrębnione dane są sprawdzane względem danych podstawowych z Twojego systemu ERP (np. konta dostawców i zamówienia). Zobacz [Master Data Lookup](document-processing/master-data-lookup.md).
  * **List of Values**: predefiniowane listy wartości używane w listach rozwijanych i walidacji danych. Zobacz [List of Values](document-processing/list-of-values.md).
  * **Rule Management**: reguły rozwiązywania konfliktów przy uzgadnianiu faktur z zamówieniami, w tym tolerancje i przepływy zatwierdzania. Zobacz [Rule Manager](document-processing/rule-manager/README.md).
* **E-Documents**: reguły walidacji, routing powiadomień i mapowanie kodów podatkowych dla faktur elektronicznych. Zobacz [E-Documents](document-processing/e-documents/README.md).
* **Export**: jak i gdzie wysyłane są przetworzone dokumenty: przez Webhook, SFTP, SMB lub integracje Infor (IDM, ION, M3). Cele Infor ERP / SAP konfiguruje się tutaj. Zobacz [Export](document-processing/export/README.md).
* **Due Date Calculation**: jak obliczane są terminy płatności faktur i rabatów. Zobacz [Due Date Calculation](document-processing/due-date-calculation.md).
* **Module**: włączanie i wyłączanie opcjonalnych funkcji, takich jak PO Dashboard, Auto Accounting, Supplier Portal, Workflow Builder i QR-Code Extraction. Zobacz [Module](document-processing/module/README.md).
* **Decision Trees**: logika decyzyjna oparta na regułach, budowana w wizualnym projektancie, z wieloma politykami (Unique, First, Priority, Collect i innymi). Zobacz [Decision Trees](document-processing/decision-trees/README.md).

## 3. Communication & Notifications

Kontroluj, jak DocBits komunikuje się z użytkownikami.

* **Email Notification**: alerty e-mail o zdarzeniach przetwarzania dokumentów i zmianach statusu. Zobacz [Email Notification](global-settings/email-notification/README.md).
* **Email Templates**: wielokrotnego użytku szablony e-mail dla powiadomień, uporządkowane według typu dokumentu. Zobacz [E-Mail templates](global-settings/e-mail-templates.md).

## 4. System & Administration

Zarządzaj integracjami, monitoruj aktywność systemu i dbaj o bezpieczeństwo.

* **Integration & SSO**: klucze API dla integracji zewnętrznych i Single Sign-On z dostawcami tożsamości. Zobacz [Integration](global-settings/integration/README.md).
* **[Integracje z rozwiązaniami innych firm](third-party-integrations.md)** – Skonfiguruj połączenia z Infor ION i Vertex Tax i wybierz dane, które DocBits może odczytywać z systemów Infor.
* **Watchdog**: automatyczny import dokumentów z katalogów lokalnych. Zobacz [Watchdog](../setup/watchdog/README.md).
* **Dashboard**: zachowanie pulpitu, takie jak filtry, ustawienia eksportu, uprawnienia do akcji i wyświetlanie statusów. Zobacz [Dashboard](global-settings/dashboard/README.md).
* **Activity & Audit**: zdarzenia systemowe i ścieżki audytu logowań i zmian w całej organizacji. Zobacz [Access Audit](log-settings/access-audit.md) i [Analytics](log-settings/analytics.md).
* **System Licenses**: informacje o licencjach API i ich wykorzystaniu. Zobacz [System Licenses](api-licenses.md).
  * **Cache Management**: automatyczne interwały czyszczenia pamięci podręcznej (TTL). Zobacz [Cache Management](cache-management.md).
  * **Fulltext Search Settings**: wyszukiwanie pełnotekstowe w dokumentach i danych (wymaga modułu Fulltext Search). Zobacz [Fulltext Search Settings](log-settings/fulltext-search-settings.md).

## 5. Supplier Settings

Skonfiguruj Supplier Portal i przepływy związane z dostawcami. Zobacz [Supplier Settings](supplier-setting/README.md).

* **Supplier General Settings**: pola zaproszeń, statusy przepływu (Not Invited, Open, Pending Registration, Approved, Rejected) i ustawienia zatwierdzania.
* **Email Templates**: szablony e-mail do komunikacji z dostawcami.
* **Supplier Layout**: układ i wygląd Supplier Portal.
* **Export Configuration**: sposób eksportu danych dostawców do systemów zewnętrznych.
* **Supplier Group**: grupy kategoryzujące dostawców.
* **User and Supplier Group Mapping**: powiązanie użytkowników wewnętrznych z grupami dostawców w celu kontroli widoczności i dostępu.
