# Walidacja kwoty całkowitej

**Total Amount Validation** określa, jak rygorystycznie DocBits porównuje **obliczoną** kwotę całkowitą dokumentu z **wyodrębnioną** kwotą całkowitą. Jeśli obie różnią się o więcej, niż dozwolono, pole jest oznaczane na czerwono na ekranie walidacji. Użyj tego ustawienia, aby akceptować drobne różnice zaokrągleń albo wymagać dokładnej zgodności.

Ustawienie dotyczy jednego typu dokumentu naraz. Karta jest wyświetlana tylko dla tych typów dokumentów: **Invoice**, **Order Confirmation**, **Credit Note** i **Customer Orders**.

## Otwieranie ustawienia

1. Otwórz **Settings → Document Processing → Document Types**.
2. Na karcie typu dokumentu wybierz ikonę koła zębatego (**More Settings**).
3. Rozwiń **Total Amount Validation**. Jej podtytuł brzmi *Check of the calculated against the extracted total amount*.

## Przełącznik tolerancji

Karta zawiera jeden przełącznik, **Allow a tolerance for the total amount**. Ma on trzy stany:

| Stan | Skutek |
| --- | --- |
| Nigdy nie zapisano dla tego typu dokumentu | Karta pokazuje informację, że obowiązuje domyślna tolerancja zaokrągleń organizacji. Tak wygląda typ dokumentu, zanim ktokolwiek użyje przełącznika. |
| **Off** (zapisane) | Każda różnica między obliczoną a wyodrębnioną sumą oznacza pole na czerwono, nawet różnica 0,01. |
| **On** | Akceptowane są różnice do ustawionego maksimum. |

Aby wymagać dokładnej zgodności dla typu dokumentu, który nigdy nie był zapisywany, włącz tolerancję i wyłącz ją ponownie.

Gdy przełącznik jest włączony, pojawiają się dwa pola:

| Pole | Znaczenie |
| --- | --- |
| **Max. difference** | Największa akceptowana różnica. Wpisz liczbę 0 lub większą. Domyślnie **0.1**. |
| Jednostka | **Value** dla kwoty bezwzględnej lub **%** dla procentu obliczonej sumy. Procent musi mieścić się między 0 a 100. |

Każda zmiana jest zapisywana od razu, z komunikatem *Saved Successfully!*.

{% hint style="info" %}
Tolerancja sprawia, że kontrola jest łagodniejsza. Utrzymuj ją tak małą, jak pozwala Twój proces, ponieważ większa tolerancja pozwala przejść niezauważonym rzeczywistym błędom ekstrakcji w sumie.
{% endhint %}

## Powiązane strony

* [More Settings](README.md)
* [Własne reguły walidacji](../custom-validation-rules.md)
