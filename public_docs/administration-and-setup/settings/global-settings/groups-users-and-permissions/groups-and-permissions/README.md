# Grupy i Uprawnienia

Groups and Permissions określają, co użytkownicy mogą robić w DocBits i które dokumenty mogą widzieć. Użytkowników zbierasz w **grupy** (na przykład ACCOUNTS_PAYABLE lub PROCUREMENT) i nadajesz każdej grupie własne prawa dla każdego typu dokumentu i pola. Użytkownik dziedziczy prawa każdej grupy, do której należy; jeśli kilka grup przyznaje różne poziomy dla tej samej akcji, obowiązuje najwyższy. Administratorzy organizacji nigdy nie są ograniczani przez grupy.

Typowe zastosowanie: zespół Accounts Payable ma widzieć i edytować faktury, ale nie usuwać ich, a zespół zakupów ma widzieć tylko zamówienia zakupu. Tworzysz jedną grupę na zespół, dodajesz użytkowników i ustawiasz uprawnienia raz, zamiast konfigurować każdą osobę osobno.

Otwórz ją w **Settings → Organization & Access → Groups and Permissions**.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Poradnik dotyczący grup i uprawnień: ustawianie ról użytkowników, praw dostępu i zabezpieczanie przestrzeni roboczej
{% endembed %}

<figure><img src="../../../../../.gitbook/assets/prior-t009-pl.png" alt="Strona Groups and Permissions z nawigatorem grup po lewej i szczegółami wybranej grupy po prawej"><figcaption><p>Nawigator grup (po lewej) i szczegóły wybranej grupy (po prawej).</p></figcaption></figure>

## Włączanie i wyłączanie systemu

Przełącznik **Activate/de-activate Groups & Permissions** u góry strony włącza lub wyłącza cały system oparty na grupach. Przełącznik zapisuje się natychmiast; nie ma przycisku **Save**. Gdy jest wyłączony, lista grup nie jest wyświetlana, ustawienia grup pozostają zapisane, ale nie są stosowane, a wszyscy użytkownicy mają pełny dostęp. Co się zmienia oraz jakie ryzyko niesie wyłączenie, opisano w [Aktywacja uprawnień](activating-permissions.md).

## Nawigator grup

Strona jest podzielona na dwa panele. Lewy panel to nawigator grup:

| Element | Opis |
|---------|------|
| **Search Group** | Filtruje listę grup według nazwy i opisu podczas pisania. |
| **+ New** | Tworzy nową grupę. Zobacz [Utwórz lub edytuj grupę](#utworz-lub-edytuj-grupe). |
| **Group entry** | Wybiera grupę i otwiera jej szczegóły w prawym panelu. Dopóki żadna grupa nie jest wybrana, prawy panel pokazuje *Select a group to view details*. |

Każdy wpis grupy ma menu **⋮** (więcej akcji). Panel szczegółów po prawej oferuje te same akcje jako przyciski z ikonami (edycja, zarządzanie kontrolą dostępu, usuwanie) oraz przycisk zamknięcia.

| Akcja | Opis |
|-------|------|
| **Edit** | Zmienia nazwę i opis grupy. |
| **Manage Access Control** | Otwiera macierz uprawnień grupy, w której ustawia się uprawnienia na poziomie typu dokumentu i pola. Zobacz [Kontrola Dostępu](access-control.md). |
| **Delete** | Usuwa grupę po potwierdzeniu. |

## Utwórz lub edytuj grupę

1. Kliknij **+ New** w nawigatorze grup. Aby zmienić istniejącą grupę, otwórz jej menu **⋮** i wybierz **Edit**.
2. Wpisz **Group Name** (wymagane, do 80 znaków) i opcjonalnie **Description**. Nazwa może zawierać tylko litery, cyfry i podkreślenia; spacje i znaki specjalne są niedozwolone, więc użyj nazwy takiej jak ACCOUNTS_PAYABLE.
3. Kliknij **Save**. Nowa grupa pojawi się w nawigatorze.
4. Wybierz grupę, a następnie dodaj jej użytkowników na karcie **Group Members**: wybierz **Add User**, wskaż użytkownika i kliknij **Save**. Opcja **Usuń z innych grup** (Remove From Other Groups) usuwa użytkownika jednocześnie ze wszystkich innych grup; pozostaw ją wyłączoną (domyślnie), jeśli użytkownik ma zachować swoje inne grupy. Lista członków ma własne wyszukiwanie. Aby usunąć członka, użyj akcji usuwania w jego wierszu; działa natychmiast.
5. Otwórz **⋮ → Manage Access Control** i ustaw, co grupa może robić dla każdego typu dokumentu i pola (zobacz [Kontrola Dostępu](access-control.md)).

<figure><img src="../../../../../.gitbook/assets/group-create-dialog-error-20261207-pl.png" alt="Okno Utwórz nową grupę z nazwą zawierającą spację i wykrzyknik oraz komunikatem Spacje i znaki specjalne nie są dozwolone"><figcaption><p>Nazwa grupy może zawierać tylko litery, cyfry i podkreślenia. Wszystko inne jest odrzucane komunikatem. Niektóre nazwy grup w tle są zastępcze.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/group-add-user-dialog-20261207-pl.png" alt="Okno Dodaj użytkownika dla grupy z polem Wybierz użytkownika i opcją Usuń z innych grup"><figcaption><p>Dodawanie użytkownika do grupy. Opcja <strong>Usuń z innych grup</strong> (Remove From Other Groups) jest domyślnie ustawiona na <strong>NIE</strong>.</p></figcaption></figure>

Jeśli użytkownik nie widzi dokumentu lub akcji, które powinien, zobacz [Rozwiązywanie problemów](troubleshooting.md).

## Dostęp do kart menu

Administratorzy widzą w panelu szczegółów grupy sekcję **Menu tabs**. Określa ona, które karty menu mogą widzieć członkowie tej grupy:

* Zaznacz kartę, aby przyznać ją tej grupie.
* Odznacz kartę, aby ją tej grupie odebrać.
* Każde kliknięcie jest zapisywane natychmiast; krótki komunikat to potwierdza.

Każda grupa jest konfigurowana osobno, więc dwie grupy mogą widzieć różne karty menu. Lista zawiera tylko karty, które administrator może przekazać grupie, obecnie **Analytics dashboard**.

{% hint style="info" %}
**Puste = tylko administratorzy organizacji.** Jeśli dla grupy nie zaznaczono żadnej karty, członkowie tej grupy nie widzą żadnej z kart objętych ograniczeniem; dostęp do nich zachowują tylko administratorzy organizacji.
{% endhint %}

<figure><img src="../../../../../.gitbook/assets/settings-roles-menu-tabs-en-20261010.png" alt="Szczegóły grupy z sekcją Menu tabs"><figcaption><p><em>Ilustracja · angielski</em> — Wybranie grupy otwiera jej szczegóły, w tym sekcję <strong>Menu tabs</strong>.</p></figcaption></figure>
