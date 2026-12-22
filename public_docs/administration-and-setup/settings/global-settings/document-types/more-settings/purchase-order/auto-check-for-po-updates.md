# Automatyczne sprawdzanie aktualizacji PO

Zamówienia zakupu zmieniają się w Twoim ERP po tym, jak DocBits je wczytał: dodawane są linie, korygowane ilości lub ceny, albo inne faktury zużywają część zamówienia. **Auto check for PO updates** zapewnia, że osoby dopasowujące fakturę pracują z aktualnymi danymi zamówienia zakupu, a nie z nieaktualną kopią.

## Gdzie to znaleźć

**Settings → Document Processing → Document Types**, wybierz ikonę koła zębatego (**More Settings**) na karcie typu dokumentu, otwórz sekcję **Purchase Order** i włącz **Auto check for PO updates**.

<div align="center" data-full-width="false"><figure><img src="../../../../../../.gitbook/assets/image (411).png" alt="Przełącznik Auto check for PO updates włączony, ze strzałką wskazującą na niego"><figcaption><p>Przełącznik <strong>Auto check for PO updates</strong> w sekcji Purchase Order.</p></figcaption></figure></div>

## Co się dzieje po włączeniu

Za każdym razem, gdy użytkownik otwiera ekran **Purchase Order Matching** dla dokumentu, DocBits porównuje dane zamówienia zakupu zapisane w dokumencie z aktualnymi danymi zamówienia zakupu. Zamówienie zakupu jest uznawane za **zaktualizowane**, gdy:

* liczba linii jest inna, lub
* linia została zmieniona od momentu wczytania albo jej obliczona cena jednostkowa jest inna.

Zużyta ilość linii (ile z każdej linii jest już dopasowane do innych dokumentów) jest odświeżana po cichu i nie jest traktowana jako aktualizacja.

Dla zaktualizowanego zamówienia zakupu obok ikony odświeżania przy numerze zamówienia pojawia się **ikona informacji**. Ikona informuje użytkownika, że przed podjęciem decyzji zamówienie zakupu należy odświeżyć.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (414).png" alt="Numer zamówienia zakupu ze strzałką wskazującą ikonę informacji obok ikony odświeżania"><figcaption><p>Ikona informacji obok ikony odświeżania oznacza zaktualizowane zamówienie zakupu.</p></figcaption></figure></div>

Aby wczytać aktualne dane, kliknij **ikonę odświeżania** obok numeru zamówienia zakupu.

<div align="left"><figure><img src="../../../../../../.gitbook/assets/image (415).png" alt="Numer zamówienia zakupu ze strzałką wskazującą ikonę odświeżania"><figcaption><p>Kliknij ikonę odświeżania, aby wczytać aktualne dane zamówienia zakupu.</p></figcaption></figure></div>

## Odświeżanie automatyczne

Gdy **Auto check for PO updates** jest włączone, poniżej pojawia się drugi przełącznik, **Auto update PO data**. Przy włączonym **Auto update PO data** DocBits samodzielnie odświeża zaktualizowane zamówienia zakupu i ponownie uruchamia automatyczne dopasowanie zamówienia zakupu, więc użytkownicy nie muszą klikać ikony odświeżania. Dopóki zamówienie zakupu czeka na odświeżenie, automatyczny eksport dokumentu jest wstrzymany.

## Kiedy z tego korzystać

* Włącz, jeśli zamówienia zakupu w Twoim ERP często zmieniają się między otrzymaniem faktury a dopasowaniem.
* Pozostaw wyłączone, jeśli zamówienia zakupu są stabilne. Sprawdzanie dodaje pobranie aktualnych danych zamówienia zakupu przy każdym otwarciu ekranu dopasowania.

{% hint style="warning" %}
Odświeżenie zastępuje dane zamówienia zakupu w dokumencie aktualnymi danymi z ERP. Po odświeżeniu sprawdź wynik dopasowania, zwłaszcza gdy **Auto update PO data** jest włączone.
{% endhint %}

**Powiązane instrukcje** · [Zasady Dopasowywania Zamówień Zakupu](purchase-order-matching-rules.md) · [Jednoznaczny punkt odniesienia tolerancji i porównania PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
