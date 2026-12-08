# Dokumenty elektroniczne

DocBits waliduje przychodzące faktury elektroniczne (e-faktury) według oficjalnych standardów — **XRechnung**, **ZUGFeRD** i **Factur-X** — oraz kieruje wykryte problemy do właściwego odbiorcy. Standardy te opisują ustrukturyzowane dane wewnątrz pliku faktury, dzięki czemu fakturę można przetwarzać bez ręcznego wprowadzania danych. Grupa ustawień **Dokumenty elektroniczne** (**Ustawienia → Przetwarzanie dokumentów → Dokumenty elektroniczne**) zawiera następujące strony:

* [**Walidacja e-faktur**](validation-rules/) — wybierz, które wersje i profile e-faktur akceptujesz, oraz ustaw poziom ważności każdej reguły walidacji dla swojej organizacji.
* [**Raport walidacyjny**](validation-rules/validation-report.md) — co widzi użytkownik, gdy faktura nie przejdzie walidacji: wyniki prostym językiem, następny krok i możliwość odrzucenia dokumentu.
* [**Walidacja dla każdego typu dokumentu**](validation-rules/validation-per-document-type.md) — dla administratorów: włącz walidację i ustaw, czy blokuje dokument, osobno dla każdego typu dokumentu, wraz z dziennikiem zmian.
* [**Routing powiadomień**](notification-routing.md) — w menu bocznym widoczny jako **Akcje**; zdecyduj, które wyniki są przekazywane do którego odbiorcy (automatycznego agenta) w celu dalszej obsługi.
* [**Mapowanie kodów podatkowych**](tax-code-mapping.md) — przed eksportem zmapuj kategorie VAT z e-faktur na kody podatkowe Twojego ERP.

Razem pozwalają one zdecydować, **co jest uznawane za problem** na przychodzącej e-fakturze i **kto się nim zajmuje**.

## Włączanie lub wyłączanie walidacji e-faktur

Strony Dokumentów elektronicznych działają dopiero po **włączeniu walidacji e-faktur dla danego typu dokumentu**. Przełącznik główny znajduje się przy samym typie dokumentu.

Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, wybierz ikonę koła zębatego (**More Settings**) na karcie **Faktura** i otwórz kartę **Walidacja e-faktur**.

<figure><img src="../../../../.gitbook/assets/einvoice-enable-toggle-pl.png" alt="Przełączniki walidacji e-faktur przy typie dokumentu Faktura"><figcaption><p>Włącz lub wyłącz walidację e-faktur dla każdego typu dokumentu, z opcjonalnym powiadomieniem dostawcy</p></figcaption></figure>

* **Waliduj przychodzące e-faktury** — przełącznik główny. Gdy jest **włączony**, każda przesłana faktura jest sprawdzana według oficjalnych reguł XRechnung (zestaw reguł KoSIT), wymagań formatu PDF/A-3 dla osadzonego pliku faktury oraz kontroli numeru IBAN i numeru VAT, z poziomami ważności ustawionymi na stronie [Walidacja e-faktur](validation-rules/). Nieprawidłowe faktury są blokowane. Gdy jest **wyłączony**, faktury całkowicie pomijają walidację e-faktur, a strony Walidacja e-faktur i Routing powiadomień nie mają żadnego efektu.
* **Powiadom dostawcę o odrzuceniu** — pojawia się po włączeniu walidacji. Gdy jest **włączony**, odrzucona faktura wyzwala e-mail do dostawcy z listą brakujących lub nieprawidłowych pól, aby mógł wystawić ją ponownie. To, kto otrzymuje i obsługuje każdy wynik, konfiguruje się na stronie [Routing powiadomień](notification-routing.md).

> Opisany tu przełącznik jest dostępny dla typu dokumentu **Faktura**. Tabela [Walidacja dla każdego typu dokumentu](validation-rules/validation-per-document-type.md) na stronie Walidacja e-faktur pokazuje status walidacji dla każdego typu dokumentu i pozwala administratorom zdecydować także, czy nieudana kontrola blokuje dokument.

Możesz też przejść tutaj bezpośrednio za pomocą **globalnego szybkiego wyszukiwania**: naciśnij <kbd>Cmd</kbd> + <kbd>K</kbd> (<kbd>Ctrl</kbd> + <kbd>K</kbd> w systemach Windows i Linux) w dowolnym miejscu DocBits i wpisz _e-invoice_.

<figure><img src="../../../../.gitbook/assets/einvoice-quicksearch-pl.png" alt="Globalne szybkie wyszukiwanie przechodzi do Walidacji e-faktur"><figcaption><p>Wpisz „e-invoice" w szybkim wyszukiwaniu, aby przejść bezpośrednio do przełącznika.</p></figcaption></figure>

Informacje o konwersji podatków dla ERP znajdziesz w artykule [Mapowanie kategorii VAT e-faktur na kody podatkowe ERP](tax-code-mapping.md).
