# Dziennik zmian

**Dziennik zmian** rejestruje każdą zmianę ustawień walidacji. Należy do strony [Walidacja e-faktur](./). Widzą go tylko administratorzy organizacji.

Otwórz zakładkę **Dziennik zmian** obok **Zasady i polityka**. Użyj jej, aby sprawdzić, kto i kiedy zmienił ustawienie, na przykład gdy faktury nagle zaczynają być blokowane.

Dwa filtry zawężają listę: **Filter by rule** i **User**. Filtrują tylko załadowaną stronę (50 wpisów), a nie cały dziennik.

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-change-log-pl-20261104.png" alt="Fragment dziennika zmian. Dane użytkowników są ukryte."><figcaption><p>Fragment dziennika zmian. Dane użytkowników są ukryte.</p></figcaption></figure>

| Kolumna | Co pokazuje |
| ------- | ----------- |
| **When** | Czas zmiany. |
| **Who** | Użytkownik, który dokonał zmiany. |
| **Rule** | Ustawienie lub reguła, która się zmieniła. Ustawienia typu dokumentu są pokazane z kluczem technicznym. |
| **From → To** | Stara i nowa wartość. |
| **Action** | Rodzaj zmiany, na przykład **Level changed** lub **Override removed**. |

Lista pokazuje 50 wpisów na stronie.

Każda zmiana w tabeli [Walidacja dla każdego typu dokumentu](validation-per-document-type.md) tworzy wpis po jej potwierdzeniu.
