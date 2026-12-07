# Integracja i SSO

Na stronie **Integration & SSO** administratorzy pozwalają innym systemom i dostawcom tożsamości łączyć się z DocBits: **klucze API** dają skryptom, Twojemu ERP lub aplikacjom partnerów dostęp bez logowania użytkownika, a **jednokrotne logowanie (SSO)** pozwala użytkownikom logować się firmowym loginem. Otwórz ją w **Settings → System & Administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-pl.png" alt="Strona Integration and SSO z sekcjami API Key, ID, SSO Service Provider Settings i Identity Service Provider Settings"><figcaption><p>Strona Integration & SSO.</p></figcaption></figure>

| Sekcja na stronie | Do czego służy | Szczegóły |
|---|---|---|
| **API Key** | Tworzenie, nazywanie, edycja, unieważnianie i usuwanie kluczy, których inne systemy używają do wywoływania API DocBits | [Zarządzanie kluczami API](api-key-management.md), [Wywołania API i przykłady](api-calls-and-examples.md) |
| **ID** | Pokazuje **Org ID** oraz **Sub Org ID** suborganizacji, w której pracujesz. Potrzebujesz ich przy kontakcie z pomocą techniczną lub gdy integracja pyta o Twoją organizację | poniżej |
| **SSO Service Provider Settings** | Wartości DocBits (Entity ID, SSO Url, SLO Url, certyfikat, metadane), które przekazujesz swojemu dostawcy tożsamości. Widoczne dla administratorów | [Konfigurowanie jednokrotnego logowania (SSO)](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | Miejsce, w którym wpisujesz Tenant ID i przesyłasz plik XML z metadanymi swojego dostawcy tożsamości. Widoczne dla administratorów | [Konfiguracja dostawcy usług tożsamości](identity-service-provider-configuration.md) |

## ID

| Pole | Opis |
|-------|-------------|
| **Org ID** | Unikalny identyfikator Twojej organizacji. |
| **Sub Org ID** | Identyfikator aktualnie wybranej suborganizacji. Zmienia się po przełączeniu suborganizacji. |

## Zaplanuj integrację

Zanim skonfigurujesz integrację, ustal, które systemy mają wymieniać dane i które przepływy pracy chcesz zautomatyzować. Używaj jednego klucza API na system, aby móc wyłączyć jeden bez zakłócania pozostałych. Zobacz Najlepsze praktyki i [Rozwiązywanie typowych problemów](troubleshooting-common-issues.md).
