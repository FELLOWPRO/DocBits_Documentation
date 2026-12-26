# Konfigurowanie właściwości pól

**Layout Builder** steruje tym, jak pole wygląda w układzie dokumentu: jego etykietą, szerokością i zachowaniem podczas edycji dokumentu. Jest oddzielny od [ustawień pól](../fields/configuring-field-properties-1.md) typu dokumentu, w których konfiguruje się wartości wymagane, walidację, OCR i dopasowanie.

Panel **Properties** po prawej stronie kreatora jest zawsze otwarty i podąża za tym, co zaznaczysz, więc możesz przechodzić przez układ i dostosowywać pole po polu, nie opuszczając ekranu.

## Wybierz pole, które chcesz zmienić

1. Przejdź do **Ustawienia → Typy dokumentów** i wybierz **Layouts** na karcie typu dokumentu.
2. Wybierz **Edit** przy układzie, który chcesz zmienić. Layout Builder otworzy się na karcie **Fields**.
3. Zaznacz pole na obszarze roboczym albo wiersz na karcie **Structure** lub **Fields**. Pole zostanie podświetlone na obszarze roboczym, a panel **Properties** je pokaże: etykietę, a bezpośrednio pod nagłówkiem nazwę techniczną pola z ikoną kopiowania.

<figure><img src="../../../../../.gitbook/assets/s150-image-146-pl.png" alt="Pole Rechnungsnummer jest wybrane. Po prawej panel Eigenschaften pokazuje nazwę techniczną pola oraz sekcje Darstellung, Verhalten, Werte und Listen i Automatisierung; w sekcji Darstellung opcja Element Width in Percentage ma wartość 50 z ustawieniami wstępnymi 25, 33, 50, 66, 75 i 100."><figcaption><p>Panel Properties pokazuje wybrane pole wraz z jego nazwą techniczną.</p></figcaption></figure>

Przeczytaj nazwę techniczną pola, zanim zmienisz opcję. Dwa pola mogą mieć tę samą etykietę, na przykład dwa pola o nazwie **Delivery date**, i odróżnia je tylko nazwa techniczna.

## Sekcje panelu Properties

Panel grupuje opcje w zwijane sekcje. Wyświetlane są tylko sekcje, które dotyczą zaznaczonego elementu — element tekstowy nie ma na przykład sekcji **Behaviour**. Wybierz nagłówek sekcji, aby ją otworzyć lub zamknąć.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-display-en-20261102.png" alt="Panel Properties pola Invoice number z otwartą sekcją Display, w której widać Label, Field Name, Display Label On Left, Element Width in Percentage z ustawieniami wstępnymi od 25 do 100 oraz Is Textarea, a także z otwartą sekcją Behaviour, w której widać Readonly, Hidden i Tab index"><figcaption><p><strong>Display</strong> i <strong>Behaviour</strong> zaznaczonego pola.</p></figcaption></figure>

| Sekcja | Opcje | Co zmienia |
| --- | --- | --- |
| **Display** | **Label**, **Field Name**, **Display Label On Left**, **Element Width in Percentage**, **Is Textarea** | Tekst wyświetlany dla pola, nazwę, pod jaką aplikacja je zapisuje, położenie etykiety, szerokość w wierszu oraz to, czy pole wejściowe przyjmuje wiele wierszy. |
| **Behaviour** | **Readonly**, **Hidden**, **Tab index** | Czy pole można edytować, czy jest ukryte w tym układzie oraz jego pozycję przy poruszaniu się po formularzu klawiszem Tab. |
| **Values & lists** | **Select AI modeltype**, **Select list of values**, **Field length**, **Banned keywords** | Z jakiego modelu AI i jakiej listy wartości może korzystać pole, maksymalną liczbę znaków oraz słowa, których pole nie może przyjmować. |
| **Automation** | **Run workflow on change**, **Run script on Change** | Uruchamiają workflow lub skrypt, gdy tylko zmieni się wartość pola. Najpierw skonfiguruj workflow lub skrypt. |

**Element Width in Percentage** przyjmuje liczbę; ustawienia wstępne **25**, **33**, **50**, **66**, **75** i **100** obok niej ustawiają ją jednym kliknięciem. Pole o wartości **50** wypełnia połowę swojego wiersza; dwa pola o wartości **50** mieszczą się obok siebie.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-values-automation-en-20261102.png" alt="Panel Properties przewinięty do sekcji Behaviour, Values & lists i Automation: Readonly, Hidden i Tab index, następnie Select AI modeltype, Select list of values, Field length i Banned keywords, a potem Run workflow on change i Run script on Change"><figcaption><p><strong>Values & lists</strong> i <strong>Automation</strong> dla tego samego pola.</p></figcaption></figure>

**Banned keywords** przyjmuje listę rozdzieloną przecinkami, na przykład `_, *`. **Field length** ogranicza liczbę znaków, które przyjmuje pole.

### Opcje zależne od elementu

Niektóre opcje pojawiają się tylko dla określonych elementów:

| Element | Opcja | Co robi |
| --- | --- | --- |
| Pole z włączoną opcją **Display Label On Left** | **Label Width in Percentage** | Część wiersza zajmowana przez etykietę, od 3 do 100. |
| Pole tekstowe | **Enforce list of values** (po wybraniu listy wartości) | Akceptowane są tylko wartości z wybranej listy. |
| Check Box | **Field group**, **Field threshold** | Grupa i próg, do których należy pole wyboru. |
| Button | **Select Button Type** | Co robi przycisk. Przyciski w układach zatwierdzania mają też **Select Button Appearance**. |
| Przycisk Save and go back to Dashboard | **Enforce validation** | Waliduje dokument, zanim przycisk go zapisze. |
| Horizontal Separator | **Color**, **Size** | Kolor i grubość (od 1 do 10) linii. |
| Extracted Tables | **Column Header Prefix** | Tekst umieszczany przed nagłówkami kolumn. |
| Group | **Is Sticky Group**, **Is Hidden Group**, skrót grupy | Grupa przyklejona jest oznaczana jako przyklejony obszar ekranu walidacji. Grupa ukryta jest pomijana w układzie. Skrótem definiujesz kombinację klawiszy dla grupy; jeśli jest już używana, kreator to zgłosi, a **Shift+K** pokazuje istniejące skróty. |
| Group | **Borders & spacing**: **Active Right Border**, **Active Bottom Border** | Które obramowania grupy są rysowane. |
| Horizontal Separator | **Borders & spacing**: **Space From Top**, **Space From Bottom** | Odstęp nad linią i pod nią. |
| Table Of Checkboxes, Extracted Table | Sekcja **Table** | Ustawienia wybranej tabeli, wiersza lub kolumny. |
| Button | **Translation Key** | Tłumaczenie etykiety, zob. [Layout Builder](../../../../setup/document-types/layout-builder.md). |

Jeśli pole jest oznaczone jako ukryte w [ustawieniach pól](../fields/configuring-field-properties-1.md), użytkownicy go nie widzą, nawet gdy jest częścią układu; panel **Properties** informuje o tym i oferuje przycisk **Make visible**.


## Ukrywanie grupy

Całą grupę, na przykład **Invoice Details**, można ukryć na ekranie walidacji. Zaznacz grupę na obszarze roboczym lub na karcie **Structure** i włącz **Is Hidden Group** w panelu **Properties**. Nowe grupy są domyślnie widoczne.

Ukryta grupa jest pomijana tylko na ekranie walidacji. Jej pola zachowują wartości i są nadal walidowane oraz eksportowane.

Aby zamiast tego ukryć lub pokazać grupę dla pojedynczego dokumentu, użyj funkcji skryptu [`set_group_is_hidden()`](../script/scripting-in-docbits/field-functions.md#set_group_is_hidden). Ustawienie w skrypcie nadpisuje przełącznik dla tego dokumentu: skrypt może pokazać grupę ukrytą w układzie albo ukryć grupę widoczną w układzie.

## Zapisz zmianę

Każda zmiana jest od razu widoczna na obszarze roboczym i pozostaje niezapisana, dopóki nie wybierzesz **Save** w nagłówku kreatora. Pozostałe akcje nagłówka, w tym generowanie szablonów i szablony domyślne, opisuje [Zapisywanie i stosowanie zmian](save-and-apply-changes.md).

Walidacja, OCR, dopasowanie i wartości wymagane nie są częścią tego panelu. Skonfiguruj je w ustawieniach pól typu dokumentu, opisanych w [Konfigurowanie właściwości pól](../fields/configuring-field-properties-1.md). Przegląd całego ekranu znajdziesz w [Poruszanie się po Layout Builderze](navigating-the-layout-manager.md).

Nazwy techniczne pól i skonfigurowane nazwy pochodzeń nie są tłumaczone automatycznie. Zapisz tylko zamierzone zmiany i przetestuj powstały ekran walidacji na reprezentatywnych dokumentach. Informacje o progach walidacji i rozpoznawania typu dokumentu znajdziesz w [Ustawianie walidacji i wyniku dopasowania](../fields/setting-validation-and-match-score.md).
