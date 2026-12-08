# Logowania (Activity & Audit)

Karta **Sign-ins** pokazuje administratorom, kiedy osoby logowały się do DocBits, w jaki sposób to robiły i które próby się nie powiodły. Zastępuje dawną stronę Login Analytics; stary adres `/settings/login-analytics` otwiera tę kartę.

> **Dostęp:** Otwórz **Settings → System & Administration → Activity & Audit** na koncie administratora i wybierz kartę **Sign-ins**. Do sprawdzenia ostatniego logowania pojedynczego użytkownika wystarczy strona [Users](README.md).

<figure><img src="../../../../../.gitbook/assets/users-signins-20261207-pl.png" alt="Strona Aktywność i audyt z otwartą kartą Logowania, wykresem Logowania dziennie i tabelą logowań; nazwy użytkowników są zastępcze"><figcaption><p>Karta <strong>Sign-ins</strong> (Logowania) z wykresem i tabelą. Nazwy użytkowników są zastępcze.</p></figcaption></figure>

## Wyszukiwanie logowań

| Element | Co robi |
|---|---|
| **Search** | Znajduje logowania danej osoby. Wpisz co najmniej dwa znaki. |
| **Period** | Ogranicza listę do ostatnich 7, 30 lub 90 dni (domyślnie: 30). Dłuższe okresy są oferowane tylko wtedy, gdy środowisko przechowuje tak długą historię. |
| **Result** | Pokazuje tylko **Successful** lub tylko **Failed**; bez wyboru wyświetlane są oba. |
| **Refresh** | Ładuje listę ponownie. |

## Wykres i podsumowanie

Nad tabelą wykres pokazuje udane i nieudane logowania w wybranym okresie wraz ze zdaniem podsumowującym okres (liczba logowań i różnych osób). Jeśli istnieją nieudane próby, zdanie zawiera do nich link, dzięki czemu możesz przefiltrować listę jednym kliknięciem.

## Tabela

| Kolumna | Znaczenie |
|---|---|
| **User** | Osoba, która się logowała. |
| **When** | Data i godzina próby. |
| **Method** | Sposób logowania: hasło, SAML, Microsoft, Google lub inny. |
| **Result** | **Successful** lub **Failed**. Powtarzające się z rzędu nieudane próby są pokazywane jako jeden wpis z ich liczbą. |
| **Reason** | W przypadku nieudanych prób powód, na przykład błędne hasło. |
| **Browser · Device** | Przeglądarka i rodzaj urządzenia (komputer, tablet lub telefon). |

Kolumny User, When, Method i Result można sortować, klikając nagłówek. Tabela pokazuje 10, 25 lub 50 wpisów na stronę.

Konta i ich prawa zmienia się na stronie [Users](README.md). Informacje o tym, kto utworzył, zmienił lub usunął zasoby, znajdziesz w [Access Audit](../../../log-settings/access-audit.md).
