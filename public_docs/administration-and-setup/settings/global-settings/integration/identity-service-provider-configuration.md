# Konfiguracja dostawcy usług tożsamości (Identity Service Provider)

Ustawienia **Identity Service Provider Settings** informują DocBits, który dostawca tożsamości (IdP) loguje Twoich użytkowników. Skonfiguruj je po zarejestrowaniu DocBits u swojego IdP, ponieważ plik metadanych IdP potrzebny tutaj jest dostępny dopiero wtedy. Sekcja dotyczy każdego dostawcy SAML, na przykład Microsoft Entra ID lub Infor OS Portal.

**Gdzie:** Settings → System & Administration → Integration & SSO → Identity Service Provider Settings. Potrzebujesz dostępu administratora.

<figure><img src="../../../../.gitbook/assets/image (199).png" alt="Identity Service Provider Settings z polem Tenant ID, wierszem Upload file z przyciskiem Import i przyciskiem Configure"><figcaption><p>Identity Service Provider Settings: Tenant ID, plik metadanych i Configure.</p></figcaption></figure>

## Pola

| Pole | Co wpisać |
| --- | --- |
| **Tenant ID** | Identyfikator tenanta Twojego dostawcy tożsamości, na przykład Microsoft tenant ID lub tenant ID Infor. |
| **Upload file** | Metadane SAML XML wyeksportowane z Twojego dostawcy tożsamości. Użyj **Import**, aby wybrać plik. |
| **Configure** | Przesyła plik razem z Tenant ID i zapisuje konfigurację. |

## Kroki

1. Zarejestruj DocBits u swojego dostawcy tożsamości za pomocą wartości z **SSO Service Provider Settings** (Entity ID, SSO Url, SLO Url lub pobrane metadane dostawcy usług).
2. Wyeksportuj metadane SAML XML dostawcy tożsamości.
3. W DocBits wpisz **Tenant ID**, wybierz plik XML przyciskiem **Import** i wybierz **Configure**. Samo Tenant ID nie wystarcza; wybierz plik, zanim klikniesz **Configure**.
4. Przetestuj logowanie na jednym przypisanym użytkowniku.

Nie przesyłaj tutaj metadanych dostawcy usług DocBits. Opisują one DocBits, a nie Twojego dostawcę tożsamości.

{% hint style="warning" %}
Błędny Tenant ID lub plik metadanych może uniemożliwić użytkownikom logowanie przez SSO. Zachowaj otwartą sesję administratora podczas konfigurowania i testowania oraz przetestuj na jednym użytkowniku, zanim poinformujesz wszystkich.
{% endhint %}

Pełne procedury znajdziesz w [SSO Microsoft Entra](configuring-single-sign-on-sso/sso-configuration/azure-sso.md) i [Infor OS Portal V2](configuring-single-sign-on-sso/sso-configuration/v2.md). Uwagi ogólne są w [Konfigurowanie jednokrotnego logowania (SSO)](configuring-single-sign-on-sso/README.md) i [Rozwiązywanie typowych problemów](troubleshooting-common-issues.md).
