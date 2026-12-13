# Rozwiązywanie problemów z kontrolą dostępu i uprawnieniami

Skorzystaj z tej strony, gdy użytkownicy zgłaszają nieoczekiwane ograniczenia, takie jak brakujące dokumenty, pola, których nie można edytować, lub odrzucone akcje. Przejdź najpierw przez krótką tabelę, a potem przez listę kontrolną.

## Krótka tabela

| Co zgłasza użytkownik | Co sprawdzić najpierw |
|---|---|
| „Nie widzę żadnych dokumentów danego typu" | Typ dokumentu jest **Enabled** dla jednej z grup użytkownika, a **List** i **View** nie mają ustawienia **No Access** ([krok 3](#3-przejrzyj-uprawnienia-dostepu-grupy)) |
| „Widzę niektóre dokumenty, ale nie inne" | Zakres **Owner** lub **Assignee** dla **List**/**View** oraz to, czy dokument jest przypisany do użytkownika ([krok 5](#5-sprawdz-przypisania-dokumentow)) |
| „Nie mogę edytować pola" | Poziom pola to **Read Only** lub **No Access** ([krok 4](#4-potwierdz-uprawnienia-na-poziomie-pol)) |
| „Nie mogę zatwierdzać" | Ustawione jest **First/Second Approval**, a także przyznane są **Edit** i **View** ([Kontrola Dostępu](access-control.md#zatwierdzanie-wymaga-rowniez-edycji)) |
| „Nic nie jest nikomu ograniczone" | Przełącznik Groups & Permissions jest wyłączony albo użytkownik jest administratorem ([krok 1](#1-sprawdz-czy-groups-permissions-jest-wlaczone)) |

## 1. Sprawdź, czy Groups & Permissions jest włączone

Kontrola Dostępu jest stosowana tylko wtedy, gdy system grup jest włączony.

* Otwórz **Settings → Organization & Access → Groups and Permissions**.
* Upewnij się, że przełącznik **Activate/de-activate Groups & Permissions** u góry jest włączony.
* Jeśli jest wyłączony, uprawnienia grup nie są stosowane. Pamiętaj też, że **administratorzy organizacji zawsze omijają Kontrolę Dostępu**, więc testuj na użytkowniku bez uprawnień administratora.

## 2. Sprawdź przypisania do grup

* Na **Settings → Organization & Access → Groups and Permissions** wybierz grupę w nawigatorze.
* Potwierdź, że użytkownik jest członkiem oczekiwanej grupy.
* Użytkownik niewchodzący do żadnej grupy ma dostęp tylko do dokumentów, które sam przesłał lub które są mu przypisane. Jeśli użytkownik należy do kilku grup, obowiązuje najwyższe uprawnienie dla danej akcji.

## 3. Przejrzyj uprawnienia dostępu grupy

Dostęp jest przyznawany według typu dokumentu i akcji.

* Otwórz menu **⋮** grupy i wybierz **Manage Access Control**.
* Sprawdź typ dokumentu (na przykład Invoice lub Purchase Order): czy jego plakietka **Access** pokazuje **ENABLED**? Nowe typy dokumentów zaczynają jako **Disabled** z **No Access**.
* Sprawdź akcje **List**, **View**, **Edit**, **Delete**, **Mass Update**, **First Approval** i **Second Approval**.
* Sprawdź zakres każdej akcji: **No Access**, **Everyone**, **Owner**, **Assignee** lub **Owner & Assignee**. Zakres **Owner** lub **Assignee** działa tylko dla dokumentów, które użytkownik przesłał lub które są mu przypisane.

## 4. Potwierdź uprawnienia na poziomie pól

* W Kontroli Dostępu grupy kliknij wiersz typu dokumentu i otwórz panel **Field Permissions**.
* Sprawdź, czy pole ma ustawienie **Read/Write**, **Read Only**, **Approval** czy **No Access**. Dostosuj je do roli użytkownika.

## 5. Sprawdź przypisania dokumentów

Jeśli akcja ma zakres **Owner**, **Assignee** lub **Owner & Assignee**, użytkownicy widzą lub obsługują tylko dokumenty, które przesłali albo które są przypisane do nich lub do jednej z ich grup. Otwórz dokument jako administrator i sprawdź lub zmień przypisanie w widoku szczegółów dokumentu. Zobacz [Aktywacja uprawnień](activating-permissions.md#ograniczanie-uzytkownikow-do-wlasnych-lub-przypisanych-dokumentow).

## 6. Porównaj z użytkownikiem, u którego wszystko działa

Zaloguj się jako użytkownik z grupy o potwierdzonym dostępie i porównaj, które dokumenty i akcje są dostępne. Pokaże to, czy problem dotyczy jednego użytkownika, jednej grupy, czy całej organizacji.

## 7. Zmieniaj uprawnienia ostrożnie

Jeśli uprawnienia zostały niedawno zmienione lub użytkownicy przeszli między grupami, sprawdź, czy ustawienia Kontroli Dostępu nadal odpowiadają nowej strukturze grup.

{% hint style="warning" %}
Nie eksperymentuj z szerokimi uprawnieniami w działającej grupie. Utwórz grupę testową i użytkownika testowego do wypróbowania zmian albo użyj organizacji testowej, ponieważ grupa z szerokimi uprawnieniami daje jej członkom dostęp do prawdziwych dokumentów.
{% endhint %}

**Dlaczego mogę czytać, ale nie zatwierdzać?** · [Połączenia i dostęp](../../../../../practice/50-cases.md#set-4)
