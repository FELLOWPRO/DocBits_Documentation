# Logowanie tylko przez SSO

## Przegląd

Możesz ograniczyć wybranych użytkowników do **jednokrotnego logowania (SSO)**. Taki użytkownik loguje się przez dostawcę tożsamości Twojej organizacji i nie może już używać hasła DocBits, klucza dostępu ani logowania przez Microsoft, Google lub LinkedIn.

Decydujesz o tym osobno dla każdego użytkownika. Pozostali zachowują dotychczasowe sposoby logowania, dzięki czemu co najmniej jeden administrator może wejść do DocBits, gdy dostawca tożsamości jest niedostępny.

## Zanim zaczniesz

* Skonfiguruj SAML dla swojej organizacji i przetestuj go z jednym użytkownikiem. Zobacz [Konfigurowanie jednokrotnego logowania (SSO)](../integration/configuring-single-sign-on-sso/README.md). Bez konfiguracji SAML DocBits odrzuca ograniczenie.
* Wolisz prowadzenie krok po kroku? Asystent przeprowadzi Cię przez konfigurację i może przełączyć wielu użytkowników naraz: [Konfigurowanie SSO za pomocą Settings Assistant](../integration/configuring-single-sign-on-sso/set-up-sso-with-the-assistant.md).
* Zachowaj co najmniej jednego administratora, który może logować się bez SSO. DocBits nie pozwala ograniczyć ostatniego.
* Nie możesz ograniczyć własnego konta ani użytkownika, który należy także do innej organizacji. Podorganizacje Twojej organizacji nie są traktowane jako inna organizacja.

## Ograniczanie użytkownika do SSO

1. Przejdź do **Ustawienia → Organizacja i dostęp → Użytkownicy**.
2. Znajdź użytkownika i wybierz **Edytuj** w menu wiersza.
3. Zaznacz **Można się zalogować tylko za pomocą logowania jednokrotnego (SSO)** i kliknij **Zapisz**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-dialog-20261223-pl.png" alt="Okno Edytuj użytkownika z zaznaczoną opcją logowania tylko przez SSO"><figcaption><p>Okno Edytuj użytkownika z zaznaczoną opcją logowania tylko przez SSO.</p></figcaption></figure>

{% hint style="warning" %}
Zapisanie kończy bieżące sesje użytkownika. Użytkownik musi zalogować się ponownie przez dostawcę tożsamości.
{% endhint %}

Lista użytkowników oznacza ograniczonych użytkowników etykietą **Tylko SSO**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-list-20261223-pl.png" alt="Lista użytkowników z etykietą Tylko SSO obok nazwy użytkownika"><figcaption><p>Etykieta <strong>Tylko SSO</strong> na liście użytkowników.</p></figcaption></figure>

Aby znieść ograniczenie, odznacz opcję i zapisz. Użytkownik może wtedy ponownie logować się hasłem.

## Automatyczne ograniczanie nowych użytkowników

DocBits może utworzyć konto, gdy ktoś po raz pierwszy loguje się przez dostawcę tożsamości. Aby od początku ograniczyć te nowe konta do SSO:

1. Przejdź do **Ustawienia → Organizacja i dostęp → Informacje o firmie**.
2. Otwórz sekcję **Logowanie tylko za pomocą logowania jednokrotnego (SSO)**.
3. Włącz **Nowi użytkownicy, którzy logują się za pomocą logowania jednokrotnego (SSO), mogą korzystać wyłącznie z logowania jednokrotnego (SSO)** i kliknij **Zapisz**.

<figure><img src="../../../../.gitbook/assets/company-sso-policy-20261223-pl.png" alt="Sekcja logowania tylko przez SSO z przełącznikiem dla nowych użytkowników"><figcaption><p>Sekcja logowania tylko przez SSO na stronie Informacje o firmie.</p></figcaption></figure>

Przełącznik nie zmienia istniejących użytkowników.

## Co widzą ograniczeni użytkownicy

* Na stronie logowania klikają **Zaloguj się za pomocą SSO** i podają służbowy adres e-mail. DocBits przekierowuje ich do Twojego dostawcy tożsamości.
* Jeśli spróbują zalogować się hasłem, DocBits poinformuje ich, że mają użyć SSO.
* Jeśli poproszą o zresetowanie hasła, otrzymają zamiast tego wiadomość e-mail z linkiem do logowania SSO.

## Powiązane strony

* [Modyfikowanie szczegółów użytkownika](../groups-users-and-permissions/users/modifying-user-details.md)
* [Uwierzytelnianie dwuskładnikowe (administrator)](two-factor-authentication.md)
