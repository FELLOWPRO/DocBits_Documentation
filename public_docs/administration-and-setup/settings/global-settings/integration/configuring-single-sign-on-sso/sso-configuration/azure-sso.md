---
description: Logowanie do DocBits przez Microsoft Entra ID z jednokrotnym logowaniem SAML.
---

# SSO Microsoft Entra

Skorzystaj z tego przewodnika, jeśli Twoja organizacja chce, aby użytkownicy logowali się do DocBits przez Microsoft Entra ID. Potrzebujesz administratora zarówno DocBits, jak i tenanta Microsoft Entra. Przed zmianą logowania dla wszystkich przetestuj je na jednym przypisanym użytkowniku.

## 1. Pobierz dane dostawcy usług DocBits

W DocBits otwórz **Settings → System & Administration → Integration & SSO**. W **SSO Service Provider Settings** wybierz **Download Metadata**, aby pobrać plik XML z metadanymi dostawcy usług. Zawiera on Entity ID, adres Assertion Consumer Service (ACS) i adres jednokrotnego wylogowania potrzebne do konfiguracji w Entra. **Download Certificate** udostępnia certyfikat DocBits, jeśli Twój dostawca tożsamości o niego prosi. Użyj pliku z własnej organizacji i środowiska; obraz ukrywa wartości specyficzne dla organizacji.

Przyciski kopiowania obok **Entity ID**, **SSO Url** i **SLO Url** kopiują wyświetlane wartości. Zanim ich użyjesz, porównaj każdy pełny adres z pobranym plikiem XML. Jeśli wartość się różni, użyj odpowiedniej wartości z metadanych i zgłoś rozbieżność. Zachowaj pełny schemat, host i ścieżkę, w tym ewentualny prefiks ścieżki.

<figure><img src="../../../../../../.gitbook/assets/dbdc-340-infor-v2-sso-settings-pl.png" alt="Ustawienia SSO w DocBits z Entity ID, adresami SSO i SLO oraz przyciskami pobierania metadanych i certyfikatu"><figcaption><p>Ustawienia SSO w DocBits: sprawdź wartości dostawcy usług albo pobierz jego metadane i certyfikat; plik XML dostawcy tożsamości wybierasz i konfigurujesz w sekcji Identity Service Provider Settings poniżej. Wartości specyficzne dla organizacji są ukryte.</p></figcaption></figure>

## 2. Utwórz aplikację Microsoft Entra

W [centrum administracyjnym Microsoft Entra](https://entra.microsoft.com/) utwórz **Enterprise application**, używając **New application → Create your own application** i opcji spoza galerii. Otwórz **Single sign-on → SAML**. W **Basic SAML Configuration** użyj Entity ID z metadanych DocBits (`EntityDescriptor` → `entityID`) jako **Identifier (Entity ID)** w Microsoft. Użyj adresu ACS (`AssertionConsumerService` → `Location`) jako **Reply URL (ACS URL)**. Ustaw adres wylogowania z `SingleLogoutService` → `Location`, jeśli wymaga tego Twoja konfiguracja. Ewentualny dodatkowy adres logowania i wymagania dotyczące oświadczeń (claims) uzgodnij z administratorem tożsamości.

Przypisz użytkownika testowego lub grupę w **Users and groups**. [Aktualny przewodnik Microsoft po konfiguracji SAML i przypisywaniu użytkowników](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso) pokazuje kroki w portalu Entra i wyjaśnia te pola. Zrzuty ekranu portalu Entra utrzymuje Microsoft.

## 3. Zaimportuj metadane Microsoft do DocBits

W konfiguracji SAML aplikacji Entra pobierz **Federation Metadata XML**. Microsoft opisuje ten plik w [przewodniku po metadanych federacji](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso-rpsts#download-metadata-and-certificates-from-microsoft-entra). Wróć w DocBits do **Settings → System & Administration → Integration & SSO → Identity Service Provider Settings**. Wpisz **Tenant ID** Microsoft. W wierszu **Upload file** użyj **Import**, aby wybrać plik Federation Metadata XML, a następnie wybierz **Configure**, aby go przesłać i zapisać. Wybierz plik XML przed kliknięciem **Configure**; samo Tenant ID nie wystarcza. Podczas testowania SSO zachowaj dostępne działające logowanie administratora.

## 4. Przetestuj logowanie

Poproś przypisanego użytkownika testowego o rozpoczęcie nowej sesji przeglądarki i zalogowanie się przez skonfigurowane konto Microsoft. Sprawdź, czy użytkownik trafia do właściwej organizacji DocBits i ma oczekiwany dostęp. Jeśli logowanie się nie powiedzie, porównaj w obu systemach Entity ID, adres ACS, tenanta, przypisania, oświadczenia i metadane, zanim zmienisz konfigurację.

**Powiązane instrukcje** · [Konfigurowanie logowania jednokrotnego (SSO)](../README.md) · [Połącz DocBits z Infor SSO](../../../../../../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md)
