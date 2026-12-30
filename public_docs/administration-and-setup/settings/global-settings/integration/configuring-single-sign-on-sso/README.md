# Konfigurowanie jednokrotnego logowania (SSO)

Dzięki jednokrotnemu logowaniu użytkownicy logują się do DocBits firmowym loginem zamiast osobnym hasłem DocBits. DocBits działa jako dostawca usług SAML (SP); Twój dostawca tożsamości (IdP) potwierdza tożsamość użytkownika. Konfigurujesz obie strony: przekazujesz swojemu IdP wartości DocBits, a DocBits metadane swojego IdP.

Potrzebujesz dostępu administratora do DocBits i do dostawcy tożsamości. Sekcje SSO widzą tylko administratorzy DocBits.

{% hint style="warning" %}
Zachowaj dostępne dotychczasowe logowanie administratora, dopóki użytkownik testowy nie zaloguje się pomyślnie przez SSO. Błędna konfiguracja może uniemożliwić użytkownikom logowanie.
{% endhint %}

{% hint style="success" %}
**Zalecane:** pozwól, aby poprowadził Cię asystent. Pokazuje każdą wartość, sprawdza plik dostawcy, czeka na logowanie testowe i pomaga zabezpieczyć logowanie: [Konfigurowanie SSO za pomocą Settings Assistant](set-up-sso-with-the-assistant.md).
{% endhint %}

## Wybierz swojego dostawcę tożsamości

| Twój dostawca tożsamości | Przewodnik |
|---|---|
| Microsoft Entra ID | [SSO Microsoft Entra](sso-configuration/azure-sso.md) |
| Infor Ming.le Portal V1 (z Infor ERP / SAP lub starszym interfejsem M3) | [Infor Ming.le Portal V1](sso-configuration/v1.md) |
| Infor OS Portal V2 (nowszy portal Infor) | [Infor OS Portal V2](sso-configuration/v2.md) |
| Inny dostawca tożsamości SAML 2.0 | Postępuj według ogólnych kroków poniżej i [Konfiguracja dostawcy usług tożsamości](../identity-service-provider-configuration.md) |

Jeśli nie masz pewności, czy Twój tenant Infor używa Ming.le Portal V1, czy nowszego Infor OS Portal V2, zapytaj przed rozpoczęciem administratora Infor.

## Otwórz ustawienia SSO

Zaloguj się do DocBits jako administrator i otwórz **Settings → System & Administration → Integration & SSO**. Strona ma dwie sekcje SSO: **SSO Service Provider Settings** (wartości DocBits dla Twojego IdP) oraz **Identity Service Provider Settings** (tu przesyłasz metadane swojego IdP).

<figure><img src="../../../../../.gitbook/assets/dbdc-340-infor-v2-sso-settings-pl.png" alt="SSO Service Provider Settings z polami tylko do odczytu Entity ID, SLO Url i SSO Url oraz przyciskami Download Certificate i Download Metadata"><figcaption><p>SSO Service Provider Settings. Użyj wartości własnej organizacji.</p></figcaption></figure>

## Ogólne kroki

1. **Odczytaj wartości dostawcy usług DocBits.** DocBits pokazuje **Entity ID**, **SSO Url** i **SLO Url** jako wartości tylko do odczytu. Skopiuj je lub użyj metadanych SP podczas konfigurowania aplikacji DocBits u swojego IdP. Nie wpisuj wartości zastępczych w te pola DocBits. **Entity ID** identyfikuje dostawcę usług; **SSO Url** to punkt końcowy odbierający odpowiedź SAML (adres Reply lub ACS); **SLO Url** to punkt końcowy jednokrotnego wylogowania. Nie myl adresów SSO i SLO.
2. **Pobierz certyfikat i metadane, jeśli Twój IdP ich potrzebuje.** **Download Certificate** i **Download Metadata** opisują DocBits jako dostawcę usług. Są odrębne od metadanych IdP, które przesyłasz do DocBits w kroku 4.
3. **Skonfiguruj IdP.** U swojego IdP skonfiguruj DocBits na podstawie wartości z kroku 1 lub pobranych metadanych SP. Użyj Tenant ID z DocBits, jeśli Twój dostawca tego wymaga.
4. **Prześlij metadane swojego IdP do DocBits.** Wyeksportuj metadane SAML XML skonfigurowanej aplikacji ze swojego IdP. W **Identity Service Provider Settings** wpisz **Tenant ID**, wybierz plik XML w **Upload file** i kliknij **Configure**. Nie przesyłaj w jego miejsce pobranych metadanych SP DocBits.
5. **Przetestuj.** Sprawdź, czy użytkownik testowy może zalogować się do DocBits przez IdP. Jednokrotne wylogowanie testuj tylko wtedy, gdy zarówno Twój IdP, jak i DocBits je obsługują i jest skonfigurowane po obu stronach. Samo wylogowanie z DocBits nie wylogowuje użytkownika ze wszystkich innych połączonych aplikacji.

## Zalecenia

* **Zachowaj działające logowanie administratora** podczas konfigurowania i testowania SSO i przetestuj je na jednym przypisanym użytkowniku, zanim przełączysz wszystkich.
* **Ogranicz użytkowników do SSO**, gdy już działa, jeśli nie mają dłużej używać hasła DocBits. Zobacz [Logowanie tylko przez SSO](../../company-information/sso-only-sign-in.md).
* **Pilnuj ważności certyfikatu i metadanych** u dostawcy tożsamości. Po odnowieniu certyfikatu wyeksportuj nowe metadane i zaimportuj je ponownie w Identity Service Provider Settings.
* **Traktuj certyfikaty i metadane jako poufne** i przechowuj je w miejscu dostępnym tylko dla administratorów.
* **Zapisuj zmiany** w ustawieniach SSO (kto, kiedy, jaki plik metadanych), aby w razie potrzeby wrócić do poprzedniej konfiguracji.

## Powiązane strony

* [Konfiguracja dostawcy usług tożsamości](../identity-service-provider-configuration.md)
* [Rozwiązywanie typowych problemów](../troubleshooting-common-issues.md)
