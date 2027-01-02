# Połączenie skrzynki Microsoft 365 z własną aplikacją Entra (Tenant)

Skorzystaj z tego przewodnika, aby połączyć należącą do organizacji skrzynkę Microsoft 365 za pomocą aplikacji Microsoft Entra, którą sam rejestrujesz i kontrolujesz (**OAuth Office365 - Tenant**). Różni się to od standardowej opcji **OAuth Office365**, w której użytkownik loguje się kodem urządzenia i nie potrzebuje własnej aplikacji Entra; zobacz [Import](README.md#dodawanie-nowego-polaczenia-oauth-office365). Administrator potrzebuje dostępu do właściwego tenanta Entra i odpowiedniej organizacji DocBits. Przed włączeniem importu uzgodnij skrzynkę, miejsce docelowe dokumentów i właściciela poświadczeń.

## 1. Przygotuj aplikację Entra <a href="#register-app-on-azure-a-d" id="register-app-on-azure-a-d"></a>

W [centrum administracyjnym Microsoft Entra](https://entra.microsoft.com/) otwórz w odpowiednim tenancie **Identity → Applications → App registrations → New registration**. Wybierz rozpoznawalną nazwę i typ konta zatwierdzony przez administratora tożsamości. Aplikacja używana tylko w Twojej organizacji zwykle korzysta z opcji konta jednego tenanta (single-tenant). Zapisz jej **Directory (tenant) ID** i **Application (client) ID**. Kroki w portalu wykonaj według [aktualnej instrukcji rejestracji Microsoft](https://learn.microsoft.com/en-us/graph/auth-register-app-v2).

Formularz tenanta w DocBits wymaga klucza tajnego klienta (client secret). W sekcji **Certificates & secrets** utwórz klucz zgodnie z zatwierdzoną polityką wygasania i zapisz jego **Value**, dopóki jest dostępna. Przechowuj ją bezpiecznie i przypisz odpowiedzialność za rotację przed wygaśnięciem. Wpisz tę wartość w polu **Client App Value** w DocBits. Nie umieszczaj kluczy tajnych na zrzutach ekranu, w zgłoszeniach ani w dokumentacji.

Dla tej konfiguracji opartej na kluczu tajnym pozostaw przepływy klienta publicznego (public-client) wyłączone, chyba że administrator tożsamości ustalił odrębny wymóg. [Wskazówki Microsoft dotyczące typów klientów](https://learn.microsoft.com/en-us/entra/identity-platform/msal-client-applications) wyjaśniają, dlaczego aplikacje klienta publicznego nie mogą bezpiecznie przechowywać kluczy tajnych aplikacji.

## 2. Zatwierdź uprawnienie i zakres skrzynek

Poproś administratora Microsoft 365 o zatwierdzenie operacji pocztowych i zakresu skrzynek dla tej aplikacji. **Uprawnienie aplikacji Mail.ReadWrite** w Microsoft Graph pozwala na dostęp do poczty i jej zmiany bez zalogowanego użytkownika i wymaga zgody administratora. Mail.ReadWrite nie daje uprawnienia do wysyłania poczty; funkcje wysyłania wymagają odrębnego przeglądu uprawnień.

{% hint style="warning" %}
Nieograniczone uprawnienie aplikacji Mail.ReadWrite obejmuje skrzynki w całej organizacji. Ogranicz je do właściwej skrzynki, zanim włączysz źródło.
{% endhint %}

Zobacz [dokumentację uprawnień Microsoft Graph](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite).

Ograniczony dostęp do skrzynek przejrzyj z administratorem Exchange, korzystając z [RBAC for Applications](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac). Uprawnienia Entra i uprawnienia Exchange RBAC łączą się: samo dodanie ograniczonego uprawnienia RBAC nie zawęża istniejącego uprawnienia Entra dla całego tenanta. Poproś administratora o potwierdzenie faktycznego dostępu do właściwej skrzynki przed włączeniem źródła.

## 3. Skonfiguruj połączenie tenanta w DocBits

Otwórz **Ustawienia** → **Przetwarzanie dokumentów** → **Import** → **Importowanie wiadomości e-mail** w odpowiedniej organizacji DocBits i wybierz **Nowy**.

<figure><img src="../../../../.gitbook/assets/import-email-list-20261207-pl.png" alt="Karta Importowanie wiadomości e-mail z przyciskiem Nowy, przyciskiem dziennika importu i listą połączeń"><figcaption><p>Karta <strong>Importowanie wiadomości e-mail</strong>: <strong>Nowy</strong> uruchamia kreatora połączenia. Nazwy skrzynek i adresy to przykładowe wartości.</p></figcaption></figure>

W polu **Protokół** wybierz **OAuth Office365 - Tenant**. W sekcji **Trasowanie dokumentów** wskaż, dokąd mają trafiać dokumenty. Następnie w sekcji **Konfiguracja dzierżawy platformy Azure** wpisz dane od administratora. W tym formularzu „najemca” oznacza dzierżawę Microsoft Entra.

| Pole DocBits | Wpisz |
| --- | --- |
| ID najemcy | Directory (tenant) ID właściwego tenanta Entra. |
| Identyfikator aplikacji klienckiej | Application (client) ID zarejestrowanej aplikacji. |
| Wartość aplikacji klienckiej | Wartość (Value) klucza tajnego klienta z tej rejestracji. |
| Typ najemcy | Środowisko chmurowe tenanta, na przykład Handlowy (Commercial) lub GCC High. Wybierz wartość odpowiadającą Twojej chmurze Microsoft 365; lista rozwijana w DocBits zawiera dostępne typy. |

<figure><img src="../../../../.gitbook/assets/o365-tenant-wizard-pl-20270102.png" alt="Formularz OAuth Office365 - Tenant z trzema pustymi polami poświadczeń i przyciskami „Test połączenia” oraz „Zapisz”."><figcaption><p>Na przykładzie dokumenty trafiają do DocBits, a pole „Typ najemcy” ma wartość „Handlowy”. Wszystkie trzy pola poświadczeń są puste.</p></figcaption></figure>

Przed zapisaniem wybierz **Test połączenia**. DocBits użyje podanych poświadczeń, aby połączyć się z usługą. Jeśli test się powiedzie, wybierz **Zapisz**. Sam test nie potwierdza jeszcze importu wiadomości ani dokumentów. Jeśli tylko przeglądasz formularz, wybierz **Anuluj** lub zamknij okno.

## 4. Zweryfikuj zapisane źródło

W autoryzowanym wdrożeniu użyj wyznaczonej skrzynki testowej i nieszkodliwego załącznika. Po zapisaniu źródła wyślij wiadomość testową na tę skrzynkę, sprawdź listę Email Import i logi importu oraz potwierdź, że dokument trafia do wybranego miejsca docelowego. W razie potrzeby przejrzyj z administratorem opcje skrzynek współdzielonych i przenoszenia wiadomości. Zapisz trasę, skrzynkę i właściciela wygasania klucza tajnego w wewnętrznej instrukcji bez samego klucza.
