# Aktywacja uprawnień

System uprawnień oparty na grupach włącza się i wyłącza jednym przełącznikiem, **Activate/de-activate Groups & Permissions**, u góry strony **Settings → Organization & Access → Groups and Permissions**. Przełącznik wpływa jednocześnie na wszystkich użytkowników organizacji i zapisuje się natychmiast, więc zmieniaj go świadomie.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Poradnik dotyczący grup i uprawnień: ustawianie ról użytkowników, praw dostępu i zabezpieczanie przestrzeni roboczej
{% endembed %}

| | Włączony | Wyłączony |
|---|---|---|
| Lista grup na stronie | Wyświetlana; możesz tworzyć grupy i ustawiać uprawnienia | Niewyświetlana |
| Dostęp użytkowników | Użytkownicy niebędący administratorami dostają tylko to, na co pozwalają ich grupy; jeśli użytkownik należy do kilku grup, obowiązuje najwyższe uprawnienie dla danej akcji | Uprawnienia grup nie są stosowane; wszyscy użytkownicy mają pełny dostęp |
| Administratorzy organizacji | Nigdy nie są ograniczani | Nigdy nie są ograniczani |

## Włączanie systemu uprawnień

<figure><img src="../../../../../.gitbook/assets/groups-and-permissions-toggle-on-20261207.png" alt="Strona Groups And Permissions z włączonym przełącznikiem aktywacji i listą grup"><figcaption><p>Przełącznik aktywacji u góry strony jest włączony; poniżej wyświetlane są grupy.</p></figcaption></figure>

* Gdy system uprawnień jest włączony, stosowane są prawa dostępu użytkowników i grup.
* Użytkownicy dostają dostęp tylko do tego, na co wyraźnie pozwalają uprawnienia ich grup.
* Administratorzy zarządzają uprawnieniami dla poszczególnych grup i dbają o to, aby dane mogły przeglądać lub edytować tylko osoby uprawnione.

<figure><img src="../../../../../.gitbook/assets/group-permission-matrix-20261207.png" alt="Strona Access Control grupy z kolumnami Access, List, View, Edit, Delete, Mass Update i poziomami zatwierdzania dla każdego typu dokumentu"><figcaption><p>Macierz uprawnień grupy (zobacz <a href="access-control.md">Kontrola Dostępu</a>).</p></figcaption></figure>

{% hint style="warning" %}
Zanim włączysz system w działającej organizacji, najpierw skonfiguruj grupy i ich uprawnienia i przetestuj je na użytkowniku testowym bez uprawnień administratora. Typ dokumentu, którego żadna grupa nie włączyła, nie jest dostępny dla użytkowników niebędących administratorami. Użytkownik niewchodzący do żadnej grupy ma na pulpicie dostęp tylko do dokumentów, które sam przesłał lub które są mu przypisane, więc sprawdź, czy każdy użytkownik należy do właściwej grupy.
{% endhint %}

## Ograniczanie użytkowników do własnych lub przypisanych dokumentów

Nie ma na to osobnego przełącznika. W [Kontroli Dostępu](access-control.md) grupy ustaw zakres akcji, takiej jak **List** lub **View**, na **Owner**, **Assignee** lub **Owner & Assignee**. Członkowie widzą wtedy lub obsługują tylko dokumenty, które sami przesłali albo które są przypisane do nich lub do jednej z ich grup. Dokumenty, których nikt nie przypisał, są dla takich członków niewidoczne, więc sprawdź swój proces przypisywania, zanim użyjesz tych zakresów.

## Wyłączanie systemu uprawnień

* Gdy system uprawnień jest wyłączony, ustawienia grup pozostają zapisane, ale nie są stosowane, a wszyscy użytkownicy mają pełny dostęp.
* Może to być przydatne, gdy tymczasowo wymagana jest otwarta współpraca.
* Rośnie ryzyko wycieku danych lub nieuprawnionego dostępu, ponieważ użytkownicy mogą otwierać wrażliwe informacje, do których nie są uprawnieni.

Włączenie lub wyłączenie systemu uprawnień to ważna decyzja oparta na wymaganiach bezpieczeństwa i sposobie pracy organizacji. Tam, gdzie prywatność i kontrola dostępu są kluczowe, pozostaw system włączony. Wyłączaj go tylko tymczasowo i ostrożnie.

## Powiązane strony

* [Kontrola Dostępu](access-control.md) — macierz uprawnień.
* [Rozwiązywanie problemów](troubleshooting.md) — gdy użytkownicy nie widzą dokumentów lub akcji.

**Jak włączyć uprawnienia grupy?** · [Obsługa i przekazanie](../../../../../practice/50-cases.md#set-9)
