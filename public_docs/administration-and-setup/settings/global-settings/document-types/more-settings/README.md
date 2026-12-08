# Więcej ustawień

## Przegląd

Sekcja **Więcej ustawień** zawiera opcje, które należą do jednego typu dokumentu, na przykład do typu Faktura. Ustawienie, które tu włączysz, obowiązuje tylko dla tego typu dokumentu. Strona składa się ze zwijanych kart, po jednej na temat. Otwórz kartę, aby zobaczyć jej ustawienia.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-overview-20261207-pl.png" alt="Strona Więcej ustawień typu dokumentu Faktura z jedenastoma zwiniętymi kartami: Zamówienie zakupu, Zarządzaj układami, Niestandardowe reguły walidacji, Zasady transformacji, Zatwierdzenie i odrzucenie, Weryfikacja podatkowa Vertex, Walidacja e-faktury, Ekstrakcja tabeli, Walidacja kwoty całkowitej, Ustawienia eksportu i Wykrywanie duplikatów"><figcaption><p>Karty strony Więcej ustawień, wszystkie zwinięte.</p></figcaption></figure>

## Jak uzyskać dostęp

1. Przejdź do **Ustawienia** → **Przetwarzanie dokumentów** → **Typy dokumentów**.
2. Na karcie typu dokumentu wybierz **ikonę zębatki** (**Więcej ustawień**).

Ścieżka nawigacji u góry strony pokazuje drogę do **Więcej ustawień**. To, które karty widzisz, zależy od typu dokumentu: **Weryfikacja podatkowa Vertex** i **Walidacja e-faktury** pojawiają się tylko dla Faktury, **Total Amount Validation** dla Faktury, Potwierdzenia zamówienia, Noty kredytowej i Zamówień klienta, a dodatkowe przełączniki **Wykrywania duplikatów** tylko dla Faktury. Linki **Zarządzaj regułami walidacji** i **Zarządzaj regułami transformacji** pojawiają się tylko wtedy, gdy odpowiedni przełącznik jest włączony. Asystent ustawień po prawej stronie strony wyjaśnia ustawienia otwartej karty.

| Karta | Co tam ustawiasz |
| ----- | ---------------- |
| Zamówienie zakupu | Dopasowanie PO, tolerancje, eksport linii PO, numery pozycji dostawcy |
| Zarządzaj układami | Przełącznik przeglądu Zarządzaj układami |
| Niestandardowe reguły walidacji | Własne reguły walidacji dla tego typu dokumentu |
| Zasady transformacji | Reguły, które odczytują wartość, zmieniają ją w krokach i zapisują z powrotem |
| Zatwierdzenie i odrzucenie | Proces zatwierdzania oraz formularze przeglądu i odrzucenia |
| [Weryfikacja podatkowa Vertex](vertex-tax-verification.md) | Projektowanie formularza weryfikacji podatku Vertex |
| Walidacja e-faktury | Walidacja faktur XRechnung, ZUGFeRD i Factur-X |
| Ekstrakcja tabeli | Pomijanie walidacji wyodrębnionych tabel |
| [Total Amount Validation](total-amount-validation.md) | Tolerancja przy sprawdzaniu kwoty całkowitej |
| Ustawienia eksportu | Kilka konfiguracji eksportu, format PDF, alternatywny eksport |
| Wykrywanie duplikatów | Wykrywanie i blokowanie duplikatów dokumentów |

## Zamówienie zakupu

Karta **Zamówienie zakupu** (**Dopasowanie i walidacja zamówień**) określa, jak dokumenty tego typu są dopasowywane do zamówień zakupu.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-card-20261207-pl.png" alt="Otwarta karta Zamówienie zakupu z przełącznikami Zamówienie zakupu, Serwer dopasowania PO z linkiem Konfiguruj reguły dopasowywania zamówień, Tabela PO w kreatorze układów, Automatyczne sprawdzanie aktualizacji zamówień, Tylko pasujące linie PO, Zezwalaj na przedpłatę przed odbiorem towaru oraz ustawieniami tolerancji poniżej"><figcaption><p>Karta Zamówienie zakupu z jej opcjami.</p></figcaption></figure>

* [**Zamówienie zakupu**](purchase-order/purchase-order.md): Przełącza, czy dokument jest przetwarzany na ekranie dopasowania zamówienia zakupu. Możesz również określić, na podstawie jakiej ilości odbywa się dopasowanie.
* [**Serwer dopasowania PO**](purchase-order/purchase-order-matching-rules.md): Dopasowuje za pomocą konfigurowalnego zestawu reguł. **Konfiguruj reguły dopasowywania zamówień** otwiera [stronę reguł](purchase-order/purchase-order-matching-rules.md).
* [**Tabela PO w kreatorze układów**](purchase-order/po-table-in-layout-builder.md): Umożliwia dodanie tabel zamówień zakupu w kreatorze układów dla dostosowanych układów dokumentów.
* [**Automatyczne sprawdzanie aktualizacji zamówień**](purchase-order/auto-check-for-po-updates.md): Pokazuje wizualny wskaźnik na ekranie dopasowania zamówienia zakupu, gdy zamówienie zakupu zostało zaktualizowane, zachęcając użytkowników do odświeżenia.
* **Automatyczna aktualizacja danych PO**: Automatycznie aktualizuje dane PO, gdy dostępne są nowe dane. To ustawienie należy do opcji **Automatyczne sprawdzanie aktualizacji zamówień**.
* [**Status zużytej linii zamówienia**](purchase-order/consumed-po-line-status.md): Stosuje kolorowe oznaczenia dla linii zamówienia zakupu na ekranie dopasowania.
* [**Oblicz cenę jednostkową zamówienia**](purchase-order/calculate-po-unit-price.md): Oblicza jednostkową cenę PO na podstawie kwoty netto i ilości, zamiast ją wyodrębniać.
* [**Tylko dopasowywalne linie PO**](purchase-order/purchase-order.md): Ładuje tylko te linie zamówienia zakupu, które można jeszcze dopasować. Użytkownicy mogą pokazać wszystkie linie na ekranie dopasowania PO. Przełącznik pojawia się, gdy włączone są **Zamówienie zakupu** i **PO match server side**, i nie ma efektu, gdy włączone jest **Eksportuj niepasujące wiersze zamówienia** lub **Zezwalaj na przedpłatę przed przyjęciem towaru**, ponieważ wymagają one wszystkich linii zamówienia.
* [**Zezwalaj na przedpłatę przed przyjęciem towaru**](purchase-order/purchase-order.md#przedpłata-przed-przyjęciem-towaru): Dopasowuje fakturę do zamówionej, a nie przyjętej ilości. Pojawia się tylko dla Faktury, przy włączonym **Zamówienie zakupu** i dopasowywanej ilości **Received Quantity**.
* [**Eksportuj ilość w podstawowej jednostce miary**](purchase-order/export-quantity-in-base-unit-of-measure.md): Przelicza eksportowaną ilość i cenę jednostkową dopasowanych linii na podstawową jednostkę miary linii zamówienia zakupu.
* [**Eksportuj niepasujące wiersze zamówienia**](purchase-order/export-not-matched-po-lines.md): Po wyłączeniu eksportowane są tylko dopasowane linie. Po włączeniu eksportowane są wszystkie linie zamówienia zakupu, nawet jeśli nie są dopasowane.
* **Ignoruj już dopasowane linie**: Pomija linie, które zostały już dopasowane podczas nowego procesu dopasowania.
* [**Aktualizacja dokumentu Status zamówienia zakupu**](purchase-order/update-document-purchase-order-status.md): Aktualizuje kolumnę Status PO na tablicy rozdzielczej za każdym razem, gdy zmienia się status zamówienia zakupu.
* [**Zezwalaj na automatyczny eksport dla niepasujących wierszy zamówienia zakupu**, **Automatyczne dopasowanie i eksport widoczne dla** oraz **Użyj wierszy kwoty netto dla dopasowanej kwoty całkowitej widocznej dla**](purchase-order/auto-match-and-export-options.md): Określają, kto widzi skróty Automatyczne dopasowanie i eksport oraz które dokumenty mogą być eksportowane automatycznie.

### Zobacz reguły dopasowania jako diagram

DocBits potrafi narysować aktywny zestaw reguł dopasowania PO jako schemat blokowy, dzięki czemu widzisz, w jakiej kolejności reguły są próbowane i gdzie dopasowanie się kończy. Włącz **Serwer dopasowania PO**, kliknij **Konfiguruj reguły dopasowywania zamówień**, a następnie **Rule set as a diagram**. Schemat, jego etapy i przykład opisuje strona [Zasady Dopasowywania Zamówień Zakupu](purchase-order/purchase-order-matching-rules.md#zestaw-reguł-w-formie-diagramu). Ścieżkę, którą przeszedł pojedynczy dokument, znajdziesz w [Touchless Intelligence: Diagnoza dopasowania PO](../../../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Ustawienie tolerancji PO

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-tolerance-pl.png" alt="Blok Ustawienie tolerancji PO z tolerancją ilości i ceny jednostkowej"><figcaption><p>Tolerancja dla ilości i ceny jednostkowej.</p></figcaption></figure>

[**Ustawienie tolerancji PO**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) jest przełącznikiem. Gdy jest włączony, możesz ustawić poziomy tolerancji dla ilości i ceny jednostkowej, tak aby drobne niezgodności nie były oznaczane jako rozbieżności. Dla każdej wartości wybierasz wielkość i jednostkę: wartość bezwzględną (**Wartość**) lub procent (**%**). Procent musi mieścić się między 1 a 100. Blok zawiera także [**Dodatkowe ustawienie tolerancji PO**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md#ustawienie-do-konfigurowania-dodatkowych-ustawień-tolerancji-zamówienia-zakupu) dla frachtu, opłat i podatków oraz [**Statusy wyłączania PO**](purchase-order/purchase-order-disable-statuses.md).

{% hint style="info" %}
Gdy przełącznik **Ustawienie tolerancji PO** jest włączony, tolerancje ceny jednostkowej i ilości pochodzą z tych ustawień typu dokumentu, a nie z zestawu reguł. Diagram reguł na [stronie reguł dopasowywania PO](purchase-order/purchase-order-matching-rules.md) pokazuje w takim przypadku uwagę.
{% endhint %}

### Mapa numerów pozycji dostawcy

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-pl.png" alt="Tabela Mapa numerów pozycji dostawcy"><figcaption><p>Mapa numerów pozycji dostawcy.</p></figcaption></figure>

[**Mapa numerów pozycji dostawcy**](purchase-order/supplier-item-number-map-admin-documentation.md) mapuje numery pozycji dostawcy na Twoje wewnętrzne numery pozycji, dzięki czemu linie są dopasowywane nawet wtedy, gdy dostawca używa własnych numerów. Wyszukuj według kolumny, aby znaleźć wpis.

## Zarządzaj układami, Niestandardowe reguły walidacji i Zasady transformacji

Bezpośrednio pod kartą Zamówienie zakupu znajdują się trzy karty:

* **Zarządzaj układami** włącza przegląd Zarządzaj układami dla tego typu dokumentu. Zobacz [Layout Manager](../layout-manager/README.md).
* **Niestandardowe reguły walidacji** włącza Twoje własne reguły walidacji. **Zarządzaj regułami walidacji** je otwiera. Zobacz [Niestandardowe reguły walidacji](../custom-validation-rules.md).
* **Zasady transformacji** włącza reguły transformacji. **Zarządzaj regułami transformacji** je otwiera. Zobacz [Zasady transformacji](../transformation-rules/).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-rule-toggles-pl.png" alt="Karty Zarządzaj układami, Niestandardowe reguły walidacji i Zasady transformacji"><figcaption><p>Trzy karty z ich przełącznikami.</p></figcaption></figure>

## Zatwierdzenie i odrzucenie

Karta **Zatwierdzenie i odrzucenie** zawiera proces zatwierdzania oraz formularze, które użytkownicy widzą podczas przeglądu lub odrzucania dokumentu.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-approval-20261207-pl.png" alt="Otwarta karta Zatwierdzenie i odrzucenie z włączonym przełącznikiem Zatwierdź przed eksportem oraz opcjami Zatwierdź przed eksportem V2, Drugie zatwierdzenie, Pieczęć zatwierdzenia, Historia zatwierdzeń, Formularz przeglądu projektu i Zaprojektuj formularz odrzucenia"><figcaption><p>Karta Zatwierdzenie &#x26; odrzucenie z włączonym przełącznikiem Zatwierdź przed eksportem.</p></figcaption></figure>

* **Zatwierdź przed eksportem**: Dokumenty muszą być zatwierdzone, zanim będzie można je wyeksportować. dopóki tak się nie stanie, czekają na recenzenta. **Formularz zatwierdzenia projektu** otwiera **Kreator układów** dla ekranu zatwierdzenia. Zanim to włączysz, upewnij się, że istnieją recenzenci i uprawnienia.
* **Zatwierdź przed eksportem V2**: Aktywuje Aprobata V2, która obsługuje pola dynamiczne zamiast statycznych. Pojawia się tylko wtedy, gdy włączone jest **Zatwierdź przed eksportem**.
* **Drugie zatwierdzenie**: Dodaje dodatkową warstwę zatwierdzenia.
* [**Pieczęć zatwierdzenia**](approval/approval-stamp.md): Dodaje stempel do dokumentu, gdy jest on zatwierdzony.
* [**Historia zatwierdzeń**](approval/approval-history.md): Pokazuje historię zatwierdzeń na ekranie zatwierdzenia i w walidacji pól.
* **Formularz przeglądu projektu**: Konfiguruje układ formularza przeglądu za pomocą **Kreatora układów**.
* **Formularz odrzucenia projektu**: Konfiguruje układ formularza odrzucenia za pomocą **Kreatora układów**.

Informacje o **Kreatorze układów** znajdziesz w [Layout Manager](../layout-manager/README.md).

## Weryfikacja podatkowa Vertex

Karta **Weryfikacja podatkowa Vertex** zawiera przycisk **Weryfikacja podatkowa Design Vertex**. Otwiera on Kreator układów dla formularza, który użytkownicy widzą, gdy DocBits porównuje podatek dostawcy z podatkiem obliczonym przez Vertex. Przełącznik **Vertex Tax Integration** znajduje się w **Settings → Third-party integrations → Vertex Tax** (karta **Vertex Tax Integration** w **Settings → Module → Order & Finance** tylko do niego odsyła). Integrację, wyzwalacz **Before Export** lub **Before Approval**, tolerancję i ekran wyniku weryfikacji opisuje strona [Weryfikacja podatkowa Vertex](vertex-tax-verification.md).

## Walidacja e-faktury

Karta **Walidacja e-faktury** włącza walidację przychodzących e-faktur i pozwala zdecydować, czy dostawca jest powiadamiany o odrzuceniu faktury. Używaj jej, gdy otrzymujesz e-faktury i chcesz wychwytywać nieprawidłowe przy wpłynięciu; powiadamianie dostawcy jest opcjonalne, więc przed włączeniem sprawdź, czy Twoi dostawcy powinni otrzymywać takie wiadomości. Zobacz [Walidacja e-faktury](../../../document-processing/e-documents/validation-rules/README.md).

## Ekstrakcja tabeli

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-table-extraction-pl.png" alt="Karta Ekstrakcja tabeli"><figcaption><p>Karta Ekstrakcja tabeli.</p></figcaption></figure>

* **Pomiń walidację tabeli**: Pomija standardową walidację danych tabeli. Po włączeniu przełącznika tabela jest nadal sprawdzana, ale wynik jest zawsze traktowany jako prawidłowy, więc wyodrębnione linie tabeli nigdy nie są zgłaszane jako nieprawidłowe. DocBits nie staje się dzięki temu szybszy. Pominięcie walidacji obniża ochronę przed błędnie wyodrębnionymi liniami, więc używaj tej opcji tylko dla typów dokumentów, w których zawartość tabeli jest sprawdzana gdzie indziej.

## Total Amount Validation

Karta **Walidacja kwoty całkowitej** określa, jak ściśle obliczona kwota całkowita dokumentu jest porównywana z wyodrębnioną: dokładna zgodność albo tolerancja jako kwota lub procent. Karta jest wyświetlana dla Faktury, Potwierdzenia zamówienia, Noty kredytowej i Zamówień klienta. Zobacz [Total Amount Validation](total-amount-validation.md).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-total-amount-20261207-pl.png" alt="Otwarta karta Walidacja kwoty całkowitej z włączonym przełącznikiem Dopuść tolerancję dla całkowitej kwoty oraz polami Maksymalna różnica i Jednostka"><figcaption><p>Karta Walidacja kwoty całkowitej z włączoną tolerancją.</p></figcaption></figure>

## Ustawienia eksportu

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-export-20261207-pl.png" alt="Otwarta karta Ustawienia eksportu z opcjami Wielokrotny eksport, Eksportuj format PDF z listą Format pliku eksportowego oraz Alternatywny eksport"><figcaption><p>Karta Ustawienia eksportu.</p></figcaption></figure>

* **Wielokrotny eksport**: Umożliwia więcej niż jedną konfigurację eksportu dla typu dokumentu. Domyślnie jest wyłączone; bez niego druga konfiguracja eksportu dla tego samego typu dokumentu jest odrzucana. Używaj go świadomie: kilka konfiguracji eksportujących do tego samego ERP może powodować podwójne księgowania.
* **Eksportuj format PDF**: **Format pliku eksportowego** określa format PDF używany podczas eksportu dokumentów, na przykład **Oryginalny dokument**.
* [**Alternatywny eksport**](purchase-order/alternate-export.md): Konfiguruje alternatywny eksport dla wybranego statusu dokumentu. Wybierz **Status** oraz **Eksportuj konfigurację**, która jest dla niego uruchamiana, a następnie włącz ustawienie.

## Wykrywanie duplikatów

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-duplicate-detection-pl.png" alt="Karta Wykrywanie duplikatów"><figcaption><p>Karta Wykrywanie duplikatów.</p></figcaption></figure>

Karta zawiera **Wykrywanie duplikatów dokumentów** z polami, które decydują, co jest duplikatem, oraz z przedziałem czasu, w którym dokumenty są porównywane, a także opcje **Wykrywanie duplikatów faktur**, **Blokuj eksport duplikatów dokumentów** i **Zignoruj linię wolną od podatku**. Wszystkie trzy mają etykietę **Zalecony**. **Zignoruj linię wolną od podatku** jest domyślnie włączone. Informacje o obsłudze oznaczonego dokumentu znajdziesz w [Wykrywanie duplikatów](duplicate-document-handling.md).
