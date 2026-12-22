# Mapa numerów pozycji dostawcy

## Przegląd

**Supplier Item Number Map** to tabela przypisań między Twoimi wewnętrznymi numerami pozycji a numerami pozycji, których dostawca używa dla tego samego produktu. DocBits wykorzystuje te przypisania podczas dopasowywania zamówień zakupu, dzięki czemu linię faktury z numerem pozycji dostawcy można dopasować do linii zamówienia zakupu z Twoim numerem pozycji. Jako administrator możesz przeglądać tabelę i usuwać nieprawidłowe przypisania.

## Gdzie to znaleźć

Przejdź do **Settings → Document Processing → Document Types**, wybierz ikonę koła zębatego (**More Settings**) na karcie typu dokumentu i przewiń do karty **Supplier Item Number Map** na końcu strony, pod ustawieniami Purchase Order.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-pl.png" alt="Tabela Supplier Item Number Map"><figcaption><p>Supplier Item Number Map w ustawieniach typu dokumentu.</p></figcaption></figure>

## Tabela

| Kolumna | Znaczenie |
| --- | --- |
| **Supplier ID** | Identyfikator dostawcy. |
| **Item Number** | Twój wewnętrzny numer pozycji. |
| **Supplier Item Number** | Numer pozycji, którego dostawca używa dla tego samego produktu. |
| **Action** | Usunięcie przypisania (ikona kosza). |

Użyj pola wyszukiwania nad tabelą (**Search by column**), aby znaleźć wpis według ID dostawcy, numeru pozycji lub numeru pozycji dostawcy.

## Usuwanie nieprawidłowego przypisania

1. Znajdź wpis za pomocą pola wyszukiwania.
2. Kliknij ikonę kosza w kolumnie **Action**.
3. Potwierdź komunikat.

Tabeli nie można edytować w miejscu. Usuń przypisanie, gdy jest błędne, ponieważ nieprawidłowe przypisanie może prowadzić do dopasowania linii do niewłaściwej pozycji. Sprawdzaj tabelę, gdy dostawca zmienia numerację swoich pozycji.

{% hint style="warning" %}
Usunięcia wpisu nie można cofnąć z poziomu tej tabeli. Przed potwierdzeniem sprawdź ID dostawcy i oba numery pozycji.
{% endhint %}

**Powiązane instrukcje** · [Zasady Dopasowywania Zamówień Zakupu](purchase-order-matching-rules.md) · [Jednoznaczny punkt odniesienia tolerancji i porównania PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
