# Modyfikowanie szczegółów użytkownika

Ta strona służy do zmiany danych lub praw użytkownika, wyłączenia konta, gdy ktoś odchodzi, oraz trwałego usunięcia użytkownika. Potrzebujesz praw administratora. Otwórz **Settings → Organization & Access → Users**.

<figure><img src="../../../../../.gitbook/assets/users-row-menu-20261207-pl.png" alt="Lista użytkowników z otwartym menu Akcje wiersza z pozycjami Redagować i Usuwać"><figcaption><p>Settings → Organization &#x26; Access → Users. Kliknij wiersz, aby otworzyć użytkownika, albo użyj menu Akcje wiersza z pozycjami <strong>Redagować</strong> (Edit) i <strong>Usuwać</strong> (Delete).</p></figcaption></figure>

## Edycja użytkownika

1. Otwórz **Settings → Organization & Access → Users**.
2. Znajdź użytkownika (jeśli lista jest długa, użyj paska **Search**, który przeszukuje nazwę i adres e-mail) i wybierz **Edit** w menu wiersza albo kliknij wiersz i użyj **Edit** na stronie szczegółów.
3. Zmień pola w oknie **Edit User**:

   | Pole | Co robi |
   |---|---|
   | **First Name**, **Last Name** | Imię i nazwisko użytkownika wyświetlane w DocBits. Nazwisko jest wymagane. |
   | **E-Mail** | Tylko do odczytu. Adresu e-mail nie można zmienić. |
   | **Password** i **Confirm Password** | Opcjonalne. Wypełnij je tylko wtedy, gdy chcesz ustawić użytkownikowi nowe hasło. Hasło musi mieć co najmniej 8 znaków, w tym małą literę, wielką literę, cyfrę i znak specjalny; okno pokazuje, które zasady są spełnione, i ostrzega, gdy oba wpisy się nie zgadzają. Nowe hasło ustawione tutaj kończy bieżące sesje użytkownika. |
   | **Account Active** | Wyłącz, aby zablokować użytkownikowi logowanie bez usuwania konta. |
   | **Można się zalogować tylko za pomocą logowania jednokrotnego (SSO)** | Ogranicza użytkownika do dostawcy tożsamości i wyłącza logowanie hasłem. Zobacz [Logowanie tylko przez SSO](../../company-information/sso-only-sign-in.md). |
   | **Admin** | Nadaje prawa administratora: dostęp do wszystkich ustawień i zarządzania użytkownikami. Zaznaczenie **System Admin** ustawia je automatycznie. |
   | **System Admin** | Jedyne konto, którego DocBits używa do automatycznych działań. Jeśli organizacja ma już takie konto, DocBits odmawia drugiego. Nie możesz tego zmienić dla własnego konta. Zobacz [Uprawnienia administratora](admin-privileges.md#admin-vs-system-admin). |

   <figure><img src="../../../../../.gitbook/assets/prior-u002-pl.png" alt="Okno Edit User z polami nazwy, e-maila, hasła, Account Active i ról"><figcaption><p>Okno Edit User.</p></figcaption></figure>

4. Kliknij **Save**.

Zmiana roli wpływa na to, co użytkownik może robić w Settings. Jeśli nadajesz lub odbierasz prawa **Admin**, sprawdź potem, czy użytkownik nadal może wykonywać swoją pracę. To, które dokumenty użytkownik widzi, jest kontrolowane osobno przez [Grupy i uprawnienia](../groups-and-permissions/README.md).

## Strona szczegółów użytkownika

Kliknij wiersz, aby otworzyć stronę szczegółów. Pokazuje ona nazwę, plakietkę **Active** lub **Inactive**, adres e-mail i ostatnie logowanie oraz oferuje przyciski **Resend set-password email**, **Edit** i **Delete User**. Poniżej karty pokazują informacje o koncie (data utworzenia, firma, rola, czy użytkownik jest Admin lub System Admin), grupy i suborganizacje, do których użytkownik należy, oraz ostatnią aktywność (ostatnie logowanie, kto ostatnio edytował konto, historia logowań).

<figure><img src="../../../../../.gitbook/assets/users-detail-20261207-pl.png" alt="Strona szczegółów użytkownika z przyciskami Wyślij ponownie e-mail z ustawieniem hasła, Redagować i Usuń użytkownika oraz kartami Informacje o koncie, Dostęp i członkostwo i Ostatnia aktywność; nazwa i adres e-mail są zastępcze"><figcaption><p>Strona szczegółów użytkownika. Nazwa, adres e-mail i adresy IP są zastępcze.</p></figcaption></figure>

**Resend set-password email** wysyła nowy link po potwierdzeniu. Link jest ważny 24 godziny; wcześniejszy link pozostaje ważny. DocBits pozwala na jeden e-mail na użytkownika i minutę i nie wysyła go dla dezaktywowanych kont.

## Dezaktywuj użytkownika zamiast usuwać

Gdy ktoś odchodzi z firmy lub jest nieobecny przez dłuższy czas, wyłącz **Account Active**. Użytkownik nie może się już logować, a konto pozostaje na liście (z odznaczonym polem **Active**), więc możesz je później włączyć ponownie. Przynależność do suborganizacji jest zachowywana. Preferuj to zamiast usuwania.

## Usuwanie użytkownika

Usunięcie jest trwałe i usuwa użytkownika z Twojej organizacji oraz ze wszystkich jej suborganizacji. Nie możesz usunąć własnego konta. DocBits ostrzega: *This will permanently remove the user and all assigned permissions. This action cannot be undone.*

1. Przed usunięciem sprawdź, jakie zadania lub dokumenty są przypisane do użytkownika, i przekaż je koledze, aby nic nie zostało niedokończone.
2. Wybierz **Delete** w menu wiersza użytkownika (lub **Delete User** na stronie szczegółów).
3. Potwierdź przyciskiem **Delete User**.

<figure><img src="../../../../../.gitbook/assets/users-delete-dialog-20261207-pl.png" alt="Okno potwierdzenia Delete User z ostrzeżeniem, że użytkownik i wszystkie przypisane uprawnienia zostaną trwale usunięte, oraz przyciskami Anulować i Delete User"><figcaption><p>Okno potwierdzenia. Jeśli nie masz pewności, wybierz <strong>Anulować</strong> (Cancel).</p></figcaption></figure>
