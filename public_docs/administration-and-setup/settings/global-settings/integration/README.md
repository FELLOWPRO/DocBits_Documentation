# Integracja i SSO

Strona **Integration & SSO** to miejsce, w którym administratorzy pozwalają innym systemom i dostawcom tożsamości łączyć się z DocBits: **API keys** dają skryptom, Państwa ERP lub aplikacjom partnerskim dostęp bez logowania użytkownika, a **single sign-on (SSO)** pozwala użytkownikom zalogować się przy użyciu logowania firmowego. Otwiera się ją w **Settings → System & Administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-en.png" alt="Integration and SSO page with the sections API Key, ID, SSO Service Provider Settings and Identity Service Provider Settings"><figcaption><p>Strona Integration & SSO.</p></figcaption></figure>

| Sekcja na stronie | Do czego służy | Szczegóły |
|---|---|---|
| **API Key** | Tworzenie, nazywanie, edytowanie, unieważnianie i usuwanie kluczy, których inne systemy używają do wywoływania API DocBits | [Zarządzanie API keys](api-key-management.md), [Wywołania API i przykłady](api-calls-and-examples.md) |
| **ID** | Pokazuje **Org ID** i **Sub Org ID** podorganizacji, w której Państwo pracują. Są one potrzebne przy kontakcie z pomocą techniczną lub gdy integracja pyta o organizację | poniżej |
| **SSO Service Provider Settings** | Wartości DocBits (Entity ID, SSO Url, SLO Url, certyfikat, metadane), które przekazują Państwo swojemu dostawcy tożsamości. Widoczne dla administratorów | [Konfiguracja Single Sign-On (SSO)](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | Miejsce, w którym wpisuje się Tenant ID i przesyła plik XML metadanych dostawcy tożsamości. Widoczne dla administratorów | [Konfiguracja Identity Service Provider](identity-service-provider-configuration.md) |

## ID

| Pole | Opis |
|-------|-------------|
| **Org ID** | Unikalny identyfikator Państwa organizacji. |
| **Sub Org ID** | ID podorganizacji, która jest obecnie wybrana. Zmienia się po przełączeniu podorganizacji. |

## Planowanie integracji

Przed skonfigurowaniem integracji ustal, które systemy mają wymieniać dane i które workflow chcą Państwo zautomatyzować. Używaj jednego API key na system, aby można było wyłączyć jeden bez zakłócania pozostałych. Zobacz [Zarządzanie API keys](api-key-management.md) i [Rozwiązywanie typowych problemów](troubleshooting-common-issues.md).
