# Role Admin i System Admin

DocBits ma dwie role administratorskie, ustawiane dla każdego użytkownika na stronie [Users](README.md) (**Settings → Organization & Access → Users**): **Admin** i **System Admin**. Ta strona wyjaśnia różnicę, aby właściwa rola trafiła na właściwe konto.

## Admin a System Admin

Brzmią podobnie, ale pełnią różne zadania.

### Admin — osoba zarządzająca Twoją organizacją

**Admin** to prawdziwa osoba w Twoim zespole, która może zarządzać DocBits. Administratorzy mogą:

* Otwierać wszystkie obszary **Settings** i zmieniać sposób działania organizacji.
* Dodawać nowych użytkowników, edytować ich, włączać i wyłączać oraz decydować, kto jeszcze zostanie Admin.
* Konfigurować grupy, uprawnienia, integracje i przepływy pracy.

Możesz mieć **tylu administratorów, ilu potrzebujesz**, i w każdej chwili nadawać lub odbierać rolę Admin dowolnemu użytkownikowi. Większość administratorów w Twoim zespole to ten typ.

### System Admin — konto, którego DocBits używa do samodzielnej pracy

**System Admin** to **jedno specjalne konto na organizację**, którego DocBits używa do działań wykonywanych **automatycznie, bez klikania przez kogokolwiek** — na przykład gdy dokumenty są importowane z poczty e-mail, eksportowane do innego systemu lub przekazywane w tle przez połączoną usługę.

Pomyśl o nim jak o koncie „robota" organizacji. Gdy system robi coś samodzielnie, robi to **jako System Admin**, dzięki czemu automatyczna aktywność jest łatwa do rozpoznania i nie miesza się z pracą prawdziwych członków zespołu.

System Admin jest wyjątkowy pod trzema względami:

* **Zawsze jest też Admin.** Wybór System Admin automatycznie nadaje temu kontu także pełne prawa Admin.
* **W organizacji jest tylko jeden.** Gdy System Admin już istnieje, nie możesz oznaczyć jako System Admin innego użytkownika.
* **Możesz go ustawić przy dodawaniu użytkownika lub później.** Zaznacz **System Admin** w oknie **Add User** lub **Edit User**. Jeśli organizacja ma już System Admin, DocBits odmawia drugiego; najpierw odznacz pole u obecnego System Admin. Nie możesz zmienić statusu System Admin własnego konta.

> **Zalecenie:** Utwórz do tego celu dedykowane konto — na przykład `system@your-company.com` — i oznacz je jako System Admin. Dzięki temu wszystko, co DocBits robi automatycznie, wyraźnie pojawia się w dziennikach i historii dokumentów jako **System Admin**, oddzielnie od Twoich prawdziwych użytkowników.

### W skrócie

| | Admin | System Admin |
|---|---|---|
| Pełny dostęp do zarządzania organizacją | Tak | Tak |
| Ile możesz mieć | Tyle, ile potrzebujesz | Tylko jednego |
| Można zmienić po utworzeniu użytkownika | Tak, w dowolnej chwili | Tak, w oknie Edit User (nie dla własnego konta) |
| Używany do automatycznych działań w tle | Nie | Tak |
| Zawsze ma prawa Admin | — | Tak |

## Zalecenia

* **Utrzymuj małą liczbę administratorów.** Nadawaj prawa Admin tylko osobom, które naprawdę zarządzają organizacją. Administratorzy mogą otwierać wszystkie ustawienia, więc każdy dodatkowy Admin to dodatkowe ryzyko. Od czasu do czasu przeglądaj kolumnę **Admin** na stronie Users.
* **Chroń konta administratorów drugim składnikiem.** Użyj [uwierzytelniania dwuskładnikowego](../../company-information/two-factor-authentication.md), aby samo skradzione hasło nie wystarczyło.
* **Używaj jednego dedykowanego konta System Admin** (na przykład `system@your-company.com`) i nie używaj go do codziennej pracy.
* **Przeglądaj, co robili administratorzy.** [Access Audit](../../../log-settings/access-audit.md) rejestruje akcje Create, Update i Delete w Twojej organizacji; karta **Sign-ins** w [Activity & Audit](login-analytics.md) pokazuje, kiedy ludzie się logowali i które próby się nie powiodły.
