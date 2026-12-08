# Zapisywanie i stosowanie zmian

Zmiany wprowadzone w Layout Builderze zaczynają obowiązywać dopiero po ich zapisaniu. Zapis przypisuje układ do typu dokumentu, dzięki czemu nowe dokumenty z niego korzystają.

## Zapisywanie zmian

Po edycji układu wybierz **Zapisz** w prawym górnym rogu nagłówka albo naciśnij **Ctrl+S** (**Cmd+S** na Macu).

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-saved-20261207-pl.png" alt="Kreator układów: po lewej nazwa układu, Typ dokumentu i Typ układu, po prawej przyciski z ikonami Automatyczne generowanie szablonu, Cofnij, Ponów, Edit JSON, Copy JSON, Ustawienia układu oraz wyszarzony przycisk Zapisz"><figcaption><p>Nagłówek Layout Buildera bez zmian: przycisk <strong>Zapisz</strong> jest wyszarzony.</p></figcaption></figure>

Podczas pracy nagłówek pokazuje stan Twoich zmian:

- **Zapisz** jest wyszarzone, dopóki układ nie został zmieniony — nie ma czego zapisywać.
- Komunikat **Niezapisane zmiany** pojawia się, gdy tylko zmodyfikujesz układ, także gdy zmienisz jego nazwę. **Zapisz** jest wtedy dostępne.

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-unsaved-20261207-pl.png" alt="Nagłówek Kreatora układów z komunikatem Niezapisane zmiany obok przycisków z ikonami, z dostępnym przyciskiem Cofnij i aktywnym przyciskiem Zapisz"><figcaption><p>Komunikat <strong>Niezapisane zmiany</strong> jest widoczny, dopóki układ nie zostanie zapisany.</p></figcaption></figure>

Po udanym zapisie komunikat zastępuje godzina ostatniego zapisu.

Układ **System default** nie może być zmieniany. Jego nagłówek pokazuje komunikat „This is a system default layout and cannot be edited.” i nie ma przycisku **Zapisz**. [Sklonuj](README.md) układ na karcie **Layouts** i edytuj kopię.

### Sprawdzenie przed zapisem

Zanim układ zostanie zapisany, DocBits go sprawdza. Jeśli coś jest nie tak, okno dialogowe wymienia każdy problem, a wybranie wpisu przenosi do elementu na obszarze roboczym:

- układ **nie ma nazwy** (każdy układ jej potrzebuje — zmień ją ołówkiem obok nazwy),
- **pole jest użyte dwukrotnie** w układzie,
- **grupa jest pusta**,
- pole w układzie **nie istnieje już** w [ustawieniach pól](../fields/configuring-field-properties-1.md) typu dokumentu, na przykład dlatego, że zmieniono jego nazwę.

W ostatnim przypadku okno oferuje **Remove missing fields** oraz **Remove missing fields (and save)**. Oba usuwają dotknięte elementy z układu; następnie możesz umieścić pole ponownie pod jego nową nazwą. Pozostałe problemy popraw na obszarze roboczym i ponownie wybierz **Zapisz**. Układy z dwukrotnie użytą nazwą pola są również odrzucane komunikatem wskazującym to pole.

### Opuszczanie z niezapisanymi zmianami

Jeśli spróbujesz opuścić Layout Builder z niezapisanymi zmianami, DocBits zapyta **Odrzucić zmiany?**. Wybierz **Anuluj**, aby zostać i zapisać, albo **OK**, aby wyjść bez zapisywania. To samo pytanie pojawia się przy zmianie typu dokumentu, typu układu lub — w kreatorze opartym na pochodzeniu — pochodzenia. Jeśli zamkniesz kartę przeglądarki, ostrzega Cię sama przeglądarka.

<figure><img src="../../../../../.gitbook/assets/layout-builder-save-leave-prompt-pl.png" alt="Okno dialogowe z prośbą o potwierdzenie wyjścia z Layout Buildera z niezapisanymi zmianami"><figcaption>Potwierdzenie wyświetlane przy wyjściu z niezapisanymi zmianami.</figcaption></figure>

## Pozostałe akcje w nagłówku

Pozostałe akcje dotyczące układu to osobne przyciski z ikonami obok **Zapisz**; najedź na ikonę, aby zobaczyć jej nazwę:

- **Undo** i **Redo** — cofają i ponawiają Twoje zmiany w kreatorze. **Ctrl+Z** cofa, **Ctrl+Shift+Z** (lub **Ctrl+Y**) ponawia; na Macu użyj **Cmd** zamiast **Ctrl**. W polu tekstowym obowiązuje własne cofanie przeglądarki.
- **Edit JSON** (w układzie tylko do odczytu: **View JSON**) — pokazuje lub pozwala edytować surową definicję układu w formacie JSON. Korzystaj z tego tylko wtedy, gdy znasz format układu.
- **Copy JSON** – kopiuje definicję układu do schowka.
- **Layout settings** — otwiera ogólne ustawienia układu, zob. niżej.
- **Auto generate template** — tworzy układ automatycznie na podstawie pól typu dokumentu. Dostępne tylko w układach Field Validation.
- **Apply Default layout to Origins** i **Use default template** — wyświetlane tylko wtedy, gdy **Manage Layouts** jest wyłączone dla typu dokumentu (kreator oparty na pochodzeniu, zob. [Układy według pochodzenia](../../../../setup/document-types/origin-layouts.md)). **Apply Default layout to Origins** kopiuje układ domyślny do układów wybranych pochodzeń; **Use default template** po potwierdzeniu resetuje bieżący układ do domyślnego. Oba zastępują widoczne rozmieszczenie, więc najpierw sprawdź typ dokumentu i układ albo wcześniej sklonuj układ.

{% hint style="warning" %}
**Auto generate template** i **Use default template** zastępują rozmieszczenie w kreatorze. Sprawdź wynik, zanim wybierzesz **Zapisz**.
{% endhint %}

### Layout settings

**Layout settings** (w interfejsie: **Ustawienia układu**) otwiera małe okno z polami wyboru dla całego układu:

- **Show Tab Index** (**Pokaż indeks kart**) — pokazuje numer indeksu tabulacji na polach w kreatorze, abyś mógł sprawdzić kolejność tabulacji. To pomoc wyświetlania podczas edycji.
- **Auto generate tab index** (**Automatyczne generowanie indeksu kart**) — indeksy tabulacji są przypisywane polom wejściowym automatycznie, w kolejności kolejnej.
- **Disable Extraction** (**Wyłącz ekstrakcję**) — ukrywa szare pole potwierdzenia ekstrakcji na ekranie walidacji pól.
- **Validation time spent counter** (**Licznik czasu spędzonego na walidacji**) — pokazuje licznik czasu spędzonego na widoku walidacji.

<figure><img src="../../../../../.gitbook/assets/layout-builder-settings-dialog-20261207-pl.png" alt="Okno Ustawienia układu z czterema polami wyboru: Pokaż indeks kart, Automatyczne generowanie indeksu kart, Wyłącz ekstrakcję i Licznik czasu spędzonego na walidacji"><figcaption><p>Okno <strong>Ustawienia układu</strong>.</p></figcaption></figure>

Pamiętaj, aby po zmianie ustawienia wybrać **Zapisz**.

## Stosowanie zmian

Układ nie jest kopiowany na dokument. DocBits wybiera układ dla dokumentu przy każdym jego otwarciu i ponownie po zapisaniu, sprawdzając [reguły wyboru](layout-selection-rules.md) względem bieżących wartości dokumentu:

- Po zapisaniu zaktualizowany układ jest używany przez każdy dokument, który reguły do niego przypisują, zarówno nowy, jak i już przetworzony.
- Aby zmienić, jaki układ otrzymuje dokument, zmień reguły wyboru, a nie układ.

## Testowanie zmian

Po zapisaniu otwórz dokument tego typu i sprawdź, czy pola i grupy wyglądają zgodnie z oczekiwaniami. Jeśli czegoś brakuje, wróć do Layout Buildera, popraw układ i zapisz ponownie.
