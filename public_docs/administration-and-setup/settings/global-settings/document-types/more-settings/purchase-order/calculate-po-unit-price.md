# Oblicz cenę jednostkową zamówienia

## **Przegląd**

Normalnie DocBits porównuje cenę z faktury z ceną jednostkową dostarczoną wraz z zamówieniem zakupu. Przy tym ustawieniu DocBits zamiast tego oblicza cenę jednostkową każdej pozycji zamówienia zakupu na podstawie kwoty netto i ilości tej pozycji. Jest to przydatne, gdy cena jednostkowa w zamówieniu zakupu (w Infor ERP / SAP) różni się od ceny na fakturze, na przykład dlatego, że w zamówieniu zakupu rabat jest zastosowany do ceny jednostkowej, a na fakturze do kwoty netto.

## **Kroki aktywacji**

1.  Przejdź do **Settings → Document Processing → Document Types**.

2.  Wybierz żądany typ dokumentu i kliknij **More Settings**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u044-pl.png" alt="Dostęp do dodatkowych ustawień typu dokumentu Faktura."><figcaption><p>Dostęp do dodatkowych ustawień typu dokumentu Faktura.</p></figcaption></figure>
3.  W sekcji **Purchase Order** włącz opcję **Calculate PO Unit Price**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u045-pl.png" alt="Sekcja Purchase Order w More Settings z opcją Calculate PO Unit Price"><figcaption><p>Opcja <strong>Calculate PO Unit Price</strong> w sekcji Purchase Order.</p></figcaption></figure>

## Jak obliczana jest cena

Po aktywowaniu ustawienia cena jednostkowa pozycji zamówienia zakupu jest obliczana jako:

**`Unit Price = Line Amount ÷ Quantity × Unit Price Per`**

gdzie **kwota pozycji** jest wybierana w następujący sposób:

| Pozycja zamówienia zakupu zawiera                                                             | Użyta kwota pozycji                    |
| ---------------------------------------------------------------------------------------------- | -------------------------------------- |
| **kwotę netto** większą od 0 i nieprzekraczającą sumy pozycji                                  | kwota netto                            |
| brak kwoty netto albo kwotę netto większą od sumy pozycji                                      | **suma** pozycji                       |
| brak kwoty dodatniej albo brak dodatniej ilości                                                | nic nie jest obliczane, cena PO pozostaje |

Dlaczego kwota netto ma pierwszeństwo: ERP przesyła kwotę netto pozycji i dodaje **podatki oraz opłaty** w sumie pozycji. Podzielenie sumy z podatkiem przez ilość daje cenę jednostkową brutto, a każda faktura wyceniona netto pojawiałaby się wtedy jako _cena jednostkowa poniżej dopasowania_, mimo że jest poprawna. Poniższy przykład pokazuje różnicę.

Kwota netto **większa** od sumy pozycji nie może być kwotą netto, dlatego w tym przypadku używana jest suma.

**Unit Price Per** to ilość, do której odnosi się cena, na przykład 100, gdy cena jest podana za 100 sztuk. Wartość 0 lub pusta liczy się jako 1.

{% hint style="info" %}
Obliczona cena jest zapisywana razem z danymi zamówienia zakupu w dokumencie i jest **przeliczana przy każdym dopasowaniu dokumentu** (Auto PO Match, dopasowanie ręczne, dopasowanie przy zapisie). Dokument dopasowany przed zmianą ustawienia przejmie więc nową cenę przy następnym dopasowaniu — ponowne wczytanie zamówienia zakupu nie jest potrzebne.
{% endhint %}

## Przykład obliczenia

Pozycja zamówienia zakupu z ilością 9, kwotą netto 879,84 i sumą pozycji 954,63 (z 8,5% podatku), przy Unit Price Per = 1:

| Podstawa kwoty | Obliczenie | Cena jednostkowa |
| --- | --- | --- |
| Kwota netto pozycji | 879,84 ÷ 9 × 1 | 97,76 |
| Suma z podatkiem 8,5% | 954,63 ÷ 9 × 1 | 106,07 |

Porównanie z fakturą wycenioną netto wymaga w tym przykładzie ceny jednostkowej netto 97,76.

## Powiązane ustawienia

* [Reguły dopasowywania zamówień zakupu](purchase-order-matching-rules.md) — reguły porównują **efektywną** cenę jednostkową, która jest tą obliczoną ceną, gdy ustawienie jest włączone.
* [Ustawienia tolerancji zamówienia zakupu](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) — o ile cena faktury może różnić się od ceny obliczonej.
