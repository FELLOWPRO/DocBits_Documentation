# Suborganizacje

Suborganizacje pozwalają podzielić jedną organizację DocBits na części, na przykład według działu, lokalizacji lub jednostki biznesowej, tak aby użytkownicy i dokumenty były od siebie oddzielone. Używaj ich w konfiguracjach wielojednostkowych, w których każda jednostka ma pracować tylko z własnymi dokumentami. Otwórz je w **Settings → Organization & Access → Sub-Organizations**. Strona jest dostępna tylko dla administratorów.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/sub_organizations/v1/pl.mp4" %}

<figure><img src="../../../../../.gitbook/assets/sub_organizations.png" alt="Lista Sub-Organizations z kolumnami Name, Description i Actions oraz przyciskiem New"><figcaption><p>Settings → Organization & Access → Sub-Organizations.</p></figcaption></figure>

## Suborganizacje czy grupy?

| Użyj… | Gdy chcesz… |
|---|---|
| **Suborganizacje** | Rozdzielić osoby i dokumenty według jednostek firmy. Użytkownik pracuje w danym momencie w jednej suborganizacji i widzi dokumenty tej jednostki. |
| **[Grupy i uprawnienia](../groups-and-permissions/README.md)** | Kontrolować, co użytkownicy mogą robić (przeglądać, edytować, zatwierdzać, usuwać) i do których dokumentów mają dostęp w ramach organizacji. |

Oba mechanizmy można łączyć. Nie twórz suborganizacji wyłącznie po to, aby ograniczyć uprawnienia roli; do tego służy grupa.

## Najważniejsze korzyści

* **Uporządkowana struktura**: grupuj użytkowników i dokumenty według działu, lokalizacji lub jednostki biznesowej.
* **Jasne przypisanie**: użytkownik widzi dokumenty suborganizacji, do której jest przypisany. Suborganizacje nie mają własnych uprawnień; to, co użytkownik może robić, ustawia się w [Grupy i uprawnienia](../groups-and-permissions/README.md).

## Lista suborganizacji

| Kolumna | Opis |
|--------|-------------|
| **Name** | Nazwa suborganizacji. |
| **Description** | Krótki opis przeznaczenia suborganizacji; jeśli pusty, wyświetla się „-". |
| **Actions** | Menu wiersza z pozycjami **Manage users**, **Edit** i **Delete**. |

Użyj paska **Search Sub-Organization**, aby znaleźć suborganizacje według nazwy; lista filtruje się podczas pisania. Kolumny można sortować i zmieniać ich kolejność przeciąganiem; DocBits zapamiętuje kolejność sortowania.

## Tworzenie suborganizacji

1. Kliknij przycisk **+ New** w prawym górnym rogu.
2. Wpisz **Field Name** (nazwa suborganizacji, wymagana) oraz opcjonalnie **Description**.
3. Kliknij **Save**.

Zasady dotyczące nazwy:

* DocBits zapisuje nazwę **wielkimi literami**, niezależnie od tego, co wpiszesz („north" zmienia się w NORTH).
* Formularz akceptuje litery, cyfry, podkreślenia i spacje; inne znaki, takie jak łącznik, są odrzucane.
* Nazwa musi być unikalna w Twojej organizacji; w przeciwnym razie DocBits zgłasza, że suborganizacja o takiej nazwie już istnieje.
* Nazwa może mieć do 80 znaków, a opis do 255.

Utworzenie suborganizacji dodaje tylko nazwę i opis; nie kopiuje ustawień ani dokumentów z innej jednostki.

<figure><img src="../../../../../.gitbook/assets/s150-edit_user_in_sub_organization-pl.png" alt="Okno tworzenia suborganizacji z polami Name i Description"><figcaption><p>Okno tworzenia suborganizacji.</p></figcaption></figure>

## Zarządzanie użytkownikami suborganizacji

Wybierz **Manage users** w menu **Actions** wiersza, aby zobaczyć użytkowników suborganizacji. Okno ma pole wyszukiwania nazwy użytkownika i przycisk **Add User**.

<figure><img src="../../../../../.gitbook/assets/manage_users_in_sub_organization-20261207.png" alt="Lista użytkowników suborganizacji"><figcaption><p>Użytkownicy suborganizacji.</p></figcaption></figure>

Aby dodać użytkownika, wybierz go w oknie **Add user**. Opcja **Remove From Other Sub-Organizations** decyduje, czy użytkownik zostanie jednocześnie usunięty ze swoich pozostałych suborganizacji; pozostaw ją wyłączoną, jeśli użytkownik ma pracować w kilku jednostkach.

<figure><img src="../../../../../.gitbook/assets/add_user_to_sub_organization_modal.png" alt="Okno dodawania użytkownika do suborganizacji z opcją usunięcia go z innych suborganizacji"><figcaption><p>Dodawanie użytkownika do suborganizacji.</p></figcaption></figure>

Aby usunąć użytkownika z suborganizacji, otwórz menu wiersza użytkownika w oknie i wybierz **Delete**. Usuwa to tylko przypisanie; konto użytkownika pozostaje. Same konta użytkowników (nazwa, prawa, stan aktywności) edytuje się na stronie [Użytkownicy](../users/README.md).

## Edycja lub usuwanie suborganizacji

* **Edit** w menu **Actions** wiersza zmienia **Name** i **Description**.
* **Delete** prosi o potwierdzenie, zanim usunie suborganizację. Suborganizacja jest oznaczana jako usunięta i znika z listy, ale nic wraz z nią nie jest przenoszone ani usuwane: przypisania użytkowników, dokumenty i konfiguracja nie są migrowane. Użytkownik, który aktualnie pracuje w usuniętej suborganizacji, zostaje przełączony z powrotem do organizacji głównej. Na tej stronie nie można cofnąć usunięcia, więc przed usunięciem sprawdź, którzy użytkownicy i dokumenty należą do jednostki.

## Opcja „Show Cross Organisation Option"

To ustawienie jest przełącznikiem u góry strony Sub-Organizations. Dotyczy całej organizacji i jest zapisywane natychmiast. Gdy jest włączone, w przełączniku organizacji (wyświetlanym, gdy istnieją suborganizacje) można wybrać **CROSS**, a pulpit pokazuje wtedy dokumenty ze wszystkich suborganizacji w jednym połączonym widoku zamiast tylko jednej.

### Jak korzystać z Cross

1. Przejdź do **Dashboard**.
2. W prawym górnym rogu, gdzie można przełączać suborganizacje, wybierz **CROSS**.
3. Strona zostanie ponownie załadowana i wyświetli dokumenty ze wszystkich suborganizacji.
4. Aby wrócić do widoku pojedynczej suborganizacji, wybierz w przełączniku jedną suborganizację.

<figure><img src="../../../../../.gitbook/assets/cross_org_switcher.png" alt="Przełącznik suborganizacji krzyżowych"><figcaption><p>Wybór opcji Cross w przełączniku organizacji w prawym górnym rogu</p></figcaption></figure>

Jest to przydatne dla administratorów, którzy potrzebują scentralizowanego przeglądu wszystkich dokumentów w organizacji.
