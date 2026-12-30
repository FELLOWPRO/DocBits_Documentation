# Ekran dopasowywania zamówień zakupu

[Sprawdź fakturę w 5 minut](../../../practice/invoice-check.md) · [Diagnostyka według objawów](../../../practice/diagnosis.md) · [Status dokumentów](../dashboard/document-status.md)

**Rozbieżność z zamówieniem** · Sprawdź numer, dostawcę i jednostkę. Z kwoty 118 EUR po dopasowaniu 50 EUR pozostaje 68 EUR. [Starszy konsultant · różnice w zamówieniu](../../../practice/50-cases.md#chat-4)

Użyj **PO Matching**, aby porównać pozycje zamówienia zakupu wczytane dla dokumentu z jego wyodrębnionymi pozycjami faktury. Dane zamówienia zakupu mogą pochodzić z integracji ERP lub innego skonfigurowanego importu. Ekran pokazuje dokument obok obu tabel, dzięki czemu przed zapisaniem lub eksportem możesz sprawdzić liczby, ilości, ceny i różnice.

## Dopasuj pozycje faktury do zamówienia zakupu

Przewodnik zaczyna się od rozpoznanego numeru zamówienia zakupu i trzech dopasowanych pozycji faktury. Następnie pokazuje wyszukiwanie ręczne jako wyjątek, celowo błędne połączenie, dopasowanie częściowe, dopasowanie automatyczne i zapis. Sprawdź wynik po ponownym wczytaniu; zapisanie dopasowania samo nie zatwierdza ani nie eksportuje faktury.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/pl.mp4" %}

[Obejrzyj film z napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/pl.html)

{% hint style="info" %}
Nagranie wykorzystuje syntetyczne dane testowe z trzema wyodrębnionymi pozycjami faktury i odpowiadającym im zamówieniem zakupu. Papier, pudła archiwizacyjne i dostawa dają łącznie 118 EUR netto. Pełne dopasowanie pokazuje 118 EUR dopasowanych i brak otwartej kwoty.
{% endhint %}

<figure><img src="../../../.gitbook/assets/po-practice-v4-full-pl.png" alt="Pełne dopasowanie: wszystkie trzy pozycje faktury są połączone, dopasowano 118 EUR i otwarte pozostaje 0 EUR."><figcaption><p>Pełne dopasowanie: wszystkie trzy pozycje faktury są połączone, dopasowano 118 EUR i otwarte pozostaje 0 EUR.</p></figcaption></figure>

## Znajdź i sprawdź zamówienie zakupu

1. Otwórz fakturę w **PO Matching**. Gdy numer zamówienia zakupu zostanie rozpoznany, DocBits wczytuje odpowiednie zamówienie. Wyszukuj ręcznie, gdy numeru brakuje lub gdy musisz sprawdzić inne zamówienie.
2. Wybierz ikonę filtra obok pola wyszukiwania, aby ustawić **Keyword**, **Supplier**, **Status**, **Order Status**, daty, zakres kwot, sortowanie i liczbę wyświetlanych rekordów. Wybierz **More**, aby dodać kolejne kryteria. Wybierz **Apply**, aby wyszukać, lub **Clear**, aby zresetować filtry.
3. Wybierz numer zamówienia zakupu nad tabelą, aby sprawdzić jego pozycje. Ikona odświeżania obok numeru ponownie wczytuje dane tego zamówienia. Ponowne wczytanie może zależeć od skonfigurowanej integracji.
4. Porównaj każdą pozycję zamówienia zakupu z fakturą i jej wyodrębnioną tabelą. Znak **+** otwiera istniejące szczegóły dopasowania; sam nie łączy pozycji z fakturą.

<figure><img src="../../../.gitbook/assets/po-practice-v4-search-pl.png" alt="Wyszukiwanie ręczne pokazuje trzy pozycje testowego zamówienia zakupu. Używaj filtrów w razie potrzeby; rozpoznany numer zamówienia nie wymaga drugiego wyszukiwania."><figcaption><p>Wyszukiwanie ręczne pokazuje trzy pozycje testowego zamówienia zakupu. Używaj filtrów w razie potrzeby; rozpoznany numer zamówienia nie wymaga drugiego wyszukiwania.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/po-practice-v4-partial-pl.png" alt="Dopasowanie częściowe: papier odpowiada 50 EUR dopasowanym; 68 EUR pozostaje otwarte. Dopasowanie częściowe nie oznacza stałego progu pięćdziesięciu procent."><figcaption><p>Dopasowanie częściowe: papier odpowiada 50 EUR dopasowanym; 68 EUR pozostaje otwarte. Dopasowanie częściowe nie oznacza stałego progu pięćdziesięciu procent.</p></figcaption></figure>

## Dopasuj pozycje i sprawdź wynik

Gdy obie tabele zawierają pozycje, połącz pozycję faktury z odpowiednią pozycją zamówienia zakupu, przeciągając ją, albo użyj akcji dopasowania z menu kontekstowego pozycji. **Auto Match** próbuje połączyć kwalifikujące się pozycje według reguł Twojej organizacji. Sprawdź wynik przed zapisaniem: sama zgodność numeru artykułu nie dowodzi, że ilość, cena lub warunki dostawy są zgodne. Opis paska narzędzi, sterowania kolumnami i akcji ręcznych znajdziesz w [Narzędziach dopasowywania zamówień zakupu](purchase-order-matching-tools.md), a akcje klawiaturowe w [Skrótach klawiaturowych](keyboard-shortcuts.md).

Jeśli dokument nie został dopasowany, odczytaj powód wyświetlony nad obszarem zamówienia zakupu. Może on mówić, że brakuje numeru PO, zamówienie nie zostało znalezione, jego pozycje są niedostępne albo faktura nie ma wyodrębnionych pozycji. Popraw dokument lub konfigurację wskazaną przez ten powód. Administrator może sprawdzić [reguły dopasowywania](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md) i [wyodrębnianie tabel](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md), gdy nie pojawiają się żadne pozycje faktury.

Typowe komunikaty i kolejne kroki:

| Co widzisz | Co sprawdzić |
| --- | --- |
| Brak numeru zamówienia zakupu | Wpisz lub popraw numer PO na dokumencie, a następnie zapisz. |
| Nie znaleziono zamówienia zakupu | Sprawdź numer i to, czy zamówienie zostało zaimportowane do tej organizacji. |
| Zamówienie znaleziono, ale nie jest połączone | Wypróbuj **Auto Match** albo po sprawdzeniu obu tabel połącz pozycje ręcznie. |
| Żadna pozycja zamówienia nie pasuje | Porównaj wartości z faktury z zamówieniem i sprawdź Matching history. |
| Brak pozycji faktury | Sprawdź [wyodrębnianie tabel](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) przed próbą dopasowania. |
| Brak otwartych pozycji zamówienia | Sprawdź [statusy zużytych pozycji](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) i wykluczone statusy. |

{% hint style="warning" %}
Zapisanie może ponownie uruchomić dopasowywanie po zmienionym lub nowo wykrytym numerze PO. Po zapisaniu sprawdź wyświetlony wynik. Jeśli dopasowania nie można zapisać, odczytaj błąd wyświetlony na ekranie i poproś administratora o sprawdzenie [reguł transformacji](../../../administration-and-setup/settings/global-settings/document-types/transformation-rules/README.md) i [reguł dopasowywania](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md).
{% endhint %}

Użyj **Matching history** (ikona zegara, jeśli pozwalają na to Twoje uprawnienia), aby sprawdzić, jak rozstrzygnięto wcześniejsze dopasowanie. To widok tylko do odczytu. Możesz przejrzeć, które reguły zostały uruchomione i dlaczego kandydat nie został dopasowany; otwarcie historii nie eksportuje dokumentu.

### Więcej niż jedna pozycja na dopasowanie

Pojedyncza pozycja faktury może odpowiadać kilku pozycjom zamówienia lub odwrotnie, jeśli pozwalają na to Twoje reguły dopasowywania. Otwórz szczegóły **+** przy pozycji, aby sprawdzić istniejące dopasowanie wielokrotne. Sprawdź łączną ilość i cenę, a nie tylko jedną pozycję. Pusty panel szczegółów oznacza, że nie ma dopasowania wielokrotnego do sprawdzenia. Zmianę połączeń opisuje [Narzędzia dopasowywania zamówień zakupu](purchase-order-matching-tools.md).

### Ilości, różnice i rabaty

W zależności od konfiguracji dopasowywanie może porównywać zamówioną, otrzymaną lub pozostałą ilość do dostawy, a także cenę jednostkową, numer artykułu i inne zmapowane pola. Różnica może zostać zaakceptowana, jeśli typ dokumentu ma skonfigurowaną tolerancję. Przed jej zaakceptowaniem sprawdź wyświetloną rozbieżność. Te przypadki wyjaśniają [ustawienia tolerancji](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) i [wskazówki dotyczące rabatów](../review-quote-details/discounts.md).

Obszar sum, gdy jest dostępny, pomaga uzgodnić kwotę netto z faktury z dopasowanymi pozycjami i opłatami. Jeśli pozostaje **Unsettled amount**, przed eksportem sprawdź wartości poszczególnych pozycji i ewentualny [element kosztowy](../../../administration-and-setup/settings/document-processing/classification-and-extraction/table-extraction-for-costing-element.md).

## Sprawdź sumy i zapisz

Przejrzyj podgląd faktury po prawej i porównaj sumy pozycji oraz ewentualne opłaty. Pełne wyjaśnienie akcji na górnym pasku narzędzi znajdziesz w [Narzędziach dopasowywania zamówień zakupu](purchase-order-matching-tools.md). Po zmianie dopasowań wybierz **Save**. **Export** wybierz dopiero po sprawdzeniu dokumentu i wyniku dopasowania; strzałka obok Export pokazuje dodatkowe skonfigurowane opcje eksportu. Twoja organizacja może mieć inne akcje eksportu.

Pasek narzędzi podglądu pozwala przechodzić między stronami dokumentu, powiększać, pobierać oryginał i otwierać większy widok. Użyj go, aby zweryfikować, że numer zamówienia zakupu i wartości pozycji naprawdę występują na fakturze. Jeśli opuścisz ekran z niezapisanymi zmianami dopasowań, mogą one zostać utracone.

Dostępne porównania i wartości tolerancji zależą od ustawień typu dokumentu. Przeczytaj [Reguły PO Matching](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md), [Ustawienia tolerancji](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md), [Wyłączone statusy](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-disable-statuses.md) i [Status zużytej pozycji PO](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) — ustawienia administracyjne. W sprawie pozycji wiele-do-jednej zobacz [Rabaty](../review-quote-details/discounts.md) i [Narzędzia dopasowywania](purchase-order-matching-tools.md).
