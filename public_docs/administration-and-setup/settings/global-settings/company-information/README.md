# Informacje o firmie

## Samouczek wideo: Firma, subskrypcja i audyt

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/company-subscription-audit-admin/v2/pl.mp4" %}
Informacje o firmie, plan subskrypcji i dzienniki audytu w DocBits
{% endembed %}

Film pokazuje informacje i preferencje firmy, plan subskrypcji, aktywność logowania oraz dzienniki audytu.

<figure><img src="../../../../.gitbook/assets/company-information-page-20261207-pl.png" alt="Strona Informacje o firmie z sekcjami Informacje o firmie, Preferencje firmy, Domeny e-mail, Kanał wydania, Uwierzytelnianie dwuskładnikowe i Asystenci"><figcaption><p>Ustawienia → Organizacja i dostęp → Informacje o firmie. Po załadowaniu strony otwarta jest tylko pierwsza sekcja.</p></figcaption></figure>

**Informacje o firmie** zawierają dane podstawowe Twojej organizacji oraz kilka przełączników obowiązujących w całej organizacji: sposób dostarczania DocBits, wymóg drugiego składnika logowania oraz dostępność asystentów. Otwórz tę stronę w **Ustawienia → Organizacja i dostęp → Informacje o firmie**. Wybierz nagłówek sekcji, aby ją rozwinąć lub zwinąć; po załadowaniu strony otwarta jest tylko pierwsza sekcja, a ikona linku do dokumentacji w nagłówku każdej sekcji prowadzi do tej strony. Pierwsze dwie sekcje są dostępne dla każdego, kto może otworzyć stronę; Domeny e-mail, Kanał wydań, Uwierzytelnianie dwuskładnikowe i Asystenci są widoczne wyłącznie dla administratorów organizacji. Sekcje z formularzem (Informacje o firmie, Preferencje firmy, Kanał wydań, Uwierzytelnianie dwuskładnikowe) mają własny przycisk **Zapisz**; w sekcjach Domeny e-mail i Asystenci każda czynność zapisuje się natychmiast.

Kolor interfejsu (App-Color) oraz plan subskrypcji **nie** są już częścią tej strony: zobacz sekcję „Powiązane ustawienia” na końcu tej strony.

| Sekcja | Co kontroluje | Gdzie jest opisana |
|---|---|---|
| Informacje o firmie | Nazwa, adres, identyfikatory prawne, dane kontaktowe | poniżej |
| Preferencje firmy | Sposób wyświetlania dat i kwot | [Preferencje firmy](company-preferences.md) |
| Domeny e-mail | Które logowania są automatycznie przypisywane do tej organizacji | poniżej |
| Kanał wydań | Tylko poprawki (Vesta) lub nowe funkcje po każdym wydaniu (Nova) | poniżej |
| Uwierzytelnianie dwuskładnikowe | Wymóg drugiego składnika logowania dla wszystkich członków | [Uwierzytelnianie dwuskładnikowe (administrator)](two-factor-authentication.md) |
| Logowanie tylko za pomocą logowania jednokrotnego (SSO) | Ograniczenie nowych użytkowników SSO do jednokrotnego logowania | [Logowanie tylko przez SSO](sso-only-sign-in.md) |
| Asystenci | Przełączniki asystenta ustawień, asystenta walidacji i narracji głosowej wyjaśnień | [Asystent ustawień](../../settings-assistant/README.md) |

## Informacje o firmie

Ta sekcja zawiera podstawowe dane firmy, pogrupowane w cztery obszary. Wymagane jest tylko pole **Nazwa**; pozostawienie go pustym powoduje wyświetlenie komunikatu „This field is required”.

### Dane identyfikacyjne firmy

* **Nazwa** *(wymagane)*: Prawna nazwa Twojej firmy.

### Adres

* **Ulica + Numer**: Adres ulicy Twojej firmy.
* **Kod pocztowy**: Kod pocztowy.
* **Miasto**: Nazwa miasta.
* **Kraj**: Wybierz swój kraj z listy rozwijanej.

Jeśli wybierzesz **Stany Zjednoczone**, pola adresu zmieniają się na **Miasto**, **Stan** i **Kod ZIP** zamiast **Kodu pocztowego** i **Miasta**.

### Informacje prawne

* **Identyfikator firmy**: Wewnętrzny identyfikator Twojej firmy (podpowiedź przy ikonie **?** brzmi „Internal company identifier”).
* **Numer identyfikacyjny podatnika**: Twój numer identyfikacji podatkowej.
* **ID rejestru handlowego**: Twój numer w rejestrze handlowym.

### Kontakt

* **Oficjalny numer telefonu firmy**: Główny numer telefonu Twojej firmy.
* **E-mail**: Główny adres e-mail używany do oficjalnej komunikacji. DocBits sprawdza format i wyświetla komunikat „Email is invalid”, jeśli wpis nie wygląda jak adres e-mail.

Po wprowadzeniu lub zaktualizowaniu dowolnych pól kliknij **Zapisz**, aby zastosować zmiany. Komunikat potwierdza „Company information updated successfully”. Ikony **?** obok identyfikatorów prawnych pokazują krótkie wskazówki dotyczące pól.

## Domeny poczty e-mail

Administratorzy organizacji mogą otworzyć **Ustawienia → Organizacja i dostęp → Informacje o firmie → Domeny poczty e-mail**, aby zarządzać domenami używanymi do automatycznego przypisywania do organizacji. Gdy ktoś loguje się przez Microsoft lub Google i nie jest jeszcze członkiem żadnej organizacji, DocBits może przypisać go do tej organizacji, jeśli jego adres e-mail używa jednej z wymienionych domen. Domena może należeć tylko do jednej organizacji.

<figure><img src="../../../../.gitbook/assets/company_email_domains_en.png" alt="Rozwinięta sekcja Domeny e-mail z pustą listą domen, polem wprowadzania i przyciskiem Dodaj domenę"><figcaption><p>Sekcja Domeny e-mail (zrzut ekranu w języku angielskim) przed dodaniem domeny. Wprowadź domenę firmy, a następnie wybierz Dodaj domenę.</p></figcaption></figure>

Wprowadź w polu samą domenę, na przykład `example.com`, i wybierz **Dodaj domenę** lub naciśnij Enter. Pierwsza dodana domena staje się domeną główną (oznaczoną plakietką **Primary**). Jeśli na liście jest więcej domen, użyj **Utwórz podstawowy** w innym wierszu, aby zmienić domenę główną, lub ikony kosza (**Usuń domenę**), aby usunąć domenę. Nie ma przycisku Zapisz: każde dodanie, zmiana i usunięcie działa natychmiast. Błędy pojawiają się pod polem wprowadzania: „This is not a valid domain.”, „Public e-mail domains (e.g. gmail.com) cannot be assigned.” oraz „This domain is already assigned to an organisation.”. **Nie przypisano jeszcze domen** oznacza, że ta organizacja nie ma reguły domeny.

Przed dodaniem domeny sprawdź, która organizacja powinna przyjmować nowe logowania. Aby zarządzać istniejącymi członkostwami, przejdź do [Użytkownicy](../groups-users-and-permissions/users/README.md).

## Kanał wydań

Sekcja **Kanał wydań** (tylko dla administratorów organizacji) określa, w jaki sposób ta organizacja otrzymuje aktualizacje DocBits. U góry pokazuje wersję, którą organizacja aktualnie uruchamia („This organisation currently runs API v…”), wraz z plakietką kanału.

<figure><img src="../../../../.gitbook/assets/company-release-channel-20261207-pl.png" alt="Rozwinięta sekcja Kanał wydania z banerem bieżącej wersji oraz opcjami Vesta i Nova"><figcaption><p>Sekcja Kanał wydania z banerem wersji. Vesta dostarcza tylko poprawki, Nova dostarcza nowe funkcje po każdym wydaniu.</p></figcaption></figure>

| Kanał | Otrzymujesz | Wybierz go, gdy |
|---|---|---|
| **Vesta** | Tylko poprawki | Organizacja ma pozostać na sprawdzonej wersji dla maksymalnej stabilności |
| **Nova** | Nowe funkcje po każdym wydaniu | Chcesz otrzymywać nowe funkcje z każdym wydaniem |

Wybierz kanał i kliknij **Zapisz**. Zmiana zaczyna obowiązywać w ciągu minuty, a DocBits przeładowuje aplikację (łącznie z innymi otwartymi kartami), aby używała nowego kanału. Wybór dotyczy całej organizacji, dlatego uzgodnij go z osobami prowadzącymi Twoje procesy w DocBits, zanim go zmienisz. Zawartość każdego wydania znajdziesz w [Informacjach o wydaniach](../../../../overview-and-basics/release-notes/README.md).

{% hint style="warning" %}
W niektórych środowiskach kanał jest zablokowany. Obie opcje są wtedy wyszarzone, przycisk **Zapisz** jest nieaktywny, a sekcja pokazuje komunikat „The release channel is locked for this environment right now. Contact support if you need to switch.”. W takim przypadku skontaktuj się z pomocą techniczną DocBits.
{% endhint %}

Niektóre funkcje wyglądu (motywy organizacji) są dostępne tylko w kanale Nova; zobacz [Wygląd](../../appearance.md).

## Uwierzytelnianie dwuskładnikowe

Sekcja **Uwierzytelnianie dwuskładnikowe** pozwala administratorowi organizacji wymagać od każdego członka potwierdzenia logowania hasłem drugim składnikiem. Logowania przez jednokrotne logowanie (SSO) są z tego wymogu wyłączone, ponieważ dostawca tożsamości już wymusza MFA. Panel **Wykorzystanie MFA** pokazuje, ilu członków korzysta już z drugiego składnika. Włączenie wymogu blokuje logowanie hasłem członkom bez drugiego składnika, dopóki go nie skonfigurują; przy następnym logowaniu zostaną poprowadzeni przez rejestrację. Najpierw przeczytaj [Uwierzytelnianie dwuskładnikowe (administrator)](two-factor-authentication.md).

## Asystenci

Sekcja **Asystenci** (tylko dla administratorów organizacji) zawiera trzy przełączniki. Każdy przełącznik zapisuje się natychmiast po zmianie i wyświetla komunikat potwierdzający; nie ma przycisku Zapisz.

| Przełącznik | Co robi | Domyślnie |
|---|---|---|
| **Asystent ustawień** (*Enable the settings assistant*) | Czat w obszarze ustawień, który odczytuje konfigurację Twojej organizacji i odpowiada na pytania o nią. Zmiana jest wprowadzana dopiero po potwierdzeniu podglądu przez administratora. | Wyłączony |
| **Asystent walidacji** (*Enable the validation assistant*) | Czat w walidacji dokumentu, który wyjaśnia, które pola blokują otwarty dokument i dlaczego. Może z niego korzystać każdy użytkownik, który może otworzyć dokument; nie może zmieniać ustawień ani wartości. | Wyłączony |
| **Narracja głosowa wyjaśnień** (*Voice-over for explainer videos*) | Pozwala, aby wyjaśnienia asystenta walidacji były odtwarzane z narracją głosową. Gdy wyłączona, wyjaśnienia są odtwarzane bez dźwięku, z napisami. | Włączona, ale przełącznik można zmienić tylko wtedy, gdy asystent walidacji jest włączony („Enable the validation assistant to change this preference.”) |

Zobacz [Asystent ustawień](../../settings-assistant/README.md).

<figure><img src="../../../../.gitbook/assets/company-assistants-20261207-pl.png" alt="Rozwinięta sekcja Asystenci z przełącznikami Asystent ustawień, Asystent walidacji i Lektor w filmach objaśniających"><figcaption><p>Sekcja Asystenci z trzema przełącznikami.</p></figcaption></figure>

## Powiązane ustawienia

* **Preferencje firmy** (wzór daty i format kwot): [Preferencje firmy](company-preferences.md).
* **App-Color** (kolor podstawowy interfejsu) należy do **Ustawienia → Organizacja i dostęp → Wygląd**: [Definiowanie koloru aplikacji](defining-app-color-in-company-settings.md) oraz [Wygląd](../../appearance.md).
* **Plan subskrypcji i zużycie** mają własną stronę w **Ustawienia → Plan subskrypcji** (`/settings/subscriptions`): [Plan subskrypcji](../subscription-plan/README.md).

**Która organizacja jest aktywna?** · [Obsługa i przekazanie](../../../../practice/50-cases.md#set-9)
