# Użytkownicy

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/users/v1/pl.mp4" %}

<figure><img src="../../../../../.gitbook/assets/users-list-20261207-pl.png" alt="Lista użytkowników w Settings z kolumnami Nazwa, E-Mail, Ostatnie Logowanie, Administracja, Administrator Systemu, Aktywny i Akcje; nazwy i adresy e-mail są zastępcze"><figcaption><p>Settings → Organization &#x26; Access → Users. Nazwy i adresy e-mail są zastępcze.</p></figcaption></figure>

Strona Users to miejsce, w którym administratorzy zarządzają osobami pracującymi w Twojej organizacji DocBits: dodają użytkownika, nadają lub odbierają prawa administratora i wyłączają konta, gdy ktoś odchodzi. Otwórz ją w **Settings → Organization & Access → Users**. To, kto widzi które dokumenty, nie jest tu ustalane, lecz w [Grupy i uprawnienia](../groups-and-permissions/README.md).

## Lista użytkowników

Tabela użytkowników zawiera następujące kolumny:

| Kolumna | Opis |
|--------|-------------|
| **Name** | Pełne imię i nazwisko użytkownika. |
| **E-Mail** | Adres e-mail użytkownika, używany jako identyfikator logowania. |
| **Last Login** | Data i godzina ostatniego logowania użytkownika. Kolumny nie można sortować. |
| **Admin** | Pole wyboru dla praw administratora. Administratorzy mają dostęp do wszystkich ustawień i mogą zarządzać innymi użytkownikami. Możesz je zaznaczać i odznaczać bezpośrednio na liście; zmiana jest zapisywana **natychmiast**, bez pytania o potwierdzenie (krótki komunikat ją potwierdza). |
| **System Admin** | Pole wyboru wskazujące jedynego System Admin organizacji — konto, którego DocBits używa do automatycznych działań w tle (takich jak zautomatyzowane importy i eksporty). System Admin ma zawsze także prawa Admin. Na liście tylko do odczytu. Różnicę między Admin a System Admin opisuje [Uprawnienia administratora](admin-privileges.md#admin-vs-system-admin). |
| **Active** | Pokazuje, czy konto użytkownika jest obecnie aktywne (na liście tylko do odczytu). Nieaktywni użytkownicy nie mogą się logować. Zmień to za pomocą **Account Active** w oknie edycji. |
| **Actions** | Menu wiersza z pozycjami **Edit** i **Delete**. Kliknięcie wiersza otwiera stronę szczegółów użytkownika, która oferuje także **Resend set-password email**. Zobacz [Modyfikowanie danych użytkownika](modifying-user-details.md). |

Użyj paska **Search** u góry, aby znaleźć użytkowników według imienia, nazwiska lub adresu e-mail (nie według ID). Lista aktualizuje się po krótkiej przerwie w pisaniu albo od razu po naciśnięciu Enter. Pozostałe kolumny można sortować, klikając nagłówek, i zmieniać ich kolejność przeciąganiem; DocBits zapamiętuje kolejność w Twojej przeglądarce. Lista nie ma stronicowania.

## Historia logowań

Sama strona Users pokazuje tylko datę ostatniego logowania. Pełną historię udanych i nieudanych logowań znajdziesz w **Settings → System & Administration → Activity & Audit** na karcie **Sign-ins**. Zobacz [Logowania (Activity & Audit)](login-analytics.md).

## Dodawanie nowego użytkownika

1. Kliknij przycisk **Add User** w prawym górnym rogu.
2. Wypełnij okno:
   * **First Name** i **Last Name**: pełne imię i nazwisko użytkownika. Nazwisko jest wymagane.
   * **E-Mail**: używany jako identyfikator logowania i do powiadomień. Musi to być prawidłowy adres e-mail i nie można go później zmienić. Jeśli adres jest już używany, DocBits pokazuje błąd.
   * **Admin** i **System Admin**: zaznacz **Admin**, aby nadać prawa administratora. Pozostaw oba pola niezaznaczone dla standardowego użytkownika. Zaznaczenie **System Admin** nadaje także prawa Admin.
3. Kliknij **Save**, aby utworzyć konto użytkownika. Nowy użytkownik otrzymuje e-mail z linkiem do ustawienia pierwszego hasła na stronie Set Password. Jeśli e-mail nie dotrze, otwórz użytkownika i użyj **Resend set-password email**. Zobacz [Uzyskiwanie dostępu i logowanie](../../../../../end-user-and-partner-section/end-user-section/getting-access-and-signing-in.md#first-password-for-admin-created-accounts).

<figure><img src="../../../../../.gitbook/assets/users-add-dialog-20261207-pl.png" alt="Okno Dodaj użytkownika z polami Imię, Nazwisko i E-mail oraz opcjami Administracja i Administrator systemu"><figcaption><p>Okno dodawania użytkownika (<strong>Add User</strong>).</p></figcaption></figure>

Nie ma pola na nazwę użytkownika ani hasło: użytkownik loguje się adresem e-mail i ustawia hasło przez link z e-maila.

> **Uwaga:** Każda organizacja może mieć tylko jednego System Admin, a jego wybór automatycznie nadaje także prawa Admin. Możesz go też ustawić lub usunąć później w oknie **Edit User**, ale nie dla własnego konta. Zobacz [Uprawnienia administratora](admin-privileges.md#admin-vs-system-admin), aby dowiedzieć się, kiedy go użyć.

## Następne kroki

* Zmień lub usuń użytkownika: [Modyfikowanie danych użytkownika](modifying-user-details.md).
* Zdecyduj, co użytkownik może widzieć i robić: [Grupy i uprawnienia](../groups-and-permissions/README.md).
* Poznaj role: [Uprawnienia administratora](admin-privileges.md).
