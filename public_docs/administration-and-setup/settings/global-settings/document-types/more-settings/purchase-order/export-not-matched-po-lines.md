# Eksport niepasujących linii PO

Domyślnie eksportowane są tylko linie zamówienia zakupu dopasowane do linii dokumentu. Włącz **Export Not Matched PO Lines**, gdy eksport ma zawierać **wszystkie** linie zamówienia zakupu, także linie, których dostawca nie potwierdził ani nie zafakturował. Opcja nie tworzy dodatkowych dopasowań. Jej włączenie oznacza, że niedopasowane linie są również wysyłane do eksportu do Infor ERP / SAP, dlatego przed włączeniem sprawdź proces po stronie odbiorcy.

## Gdzie to znaleźć

Przejdź do **Settings → Document Processing → Document Types**, wybierz ikonę koła zębatego (**More Settings**) na karcie typu dokumentu, otwórz sekcję **Purchase Order** i włącz **Export Not Matched PO Lines**.

<figure><img src="../../../../../../.gitbook/assets/image (39).png" alt="Ustawienie Export not matched PO lines jako przełącznik w pozycji wyłączonej, ze strzałką wskazującą na niego"><figcaption><p>Przełącznik <strong>Export Not Matched PO Lines</strong> (pokazany jako wyłączony).</p></figcaption></figure>

## Jak to działa

* **Gdy wyłączone**, eksportowane są tylko linie zamówienia zakupu dopasowane do linii dokumentu.
* **Gdy włączone**, eksportowane są wszystkie linie zamówienia zakupu, nawet jeśli nie są dopasowane.

## Przykład

Zamówienie zakupu ma trzy linie, ale dostawca przesyła potwierdzenie zamówienia tylko z jedną linią, a Ty dopasowujesz tę linię do linii zamówienia zakupu. Pozostałe dwie linie zamówienia zakupu są:

* **wyłączone z eksportu**, jeśli ustawienie jest wyłączone,
* **uwzględnione w eksporcie**, jeśli ustawienie jest włączone.

<figure><picture><source srcset="../../../../../../.gitbook/assets/intro-process-03-po-export-pl-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../../.gitbook/assets/intro-process-03-po-export-pl-light-20261029.png" alt="Zrozumienie zakresu eksportu dzięki trzem wierszom zamówienia"></picture><figcaption><p>Zakres eksportu przy trzech liniach zamówienia zakupu, z których jedna jest dopasowana.</p></figcaption></figure>

**Powiązane instrukcje** · [Zasady Dopasowywania Zamówień Zakupu](purchase-order-matching-rules.md) · [Jednoznaczny punkt odniesienia tolerancji i porównania PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
