# Statusy wyłączenia zamówienia zakupu

## **Przegląd**

Ustawienie **Statusy wyłączania PO** określa, które statusy linii zamówienia zakupu (PO) są wyłączone z dopasowywania. Linia z wyłączonym statusem jest na ekranie dopasowania wyświetlana jako przekreślona i nie można jej przeciągnąć do dopasowania. Użyj tego ustawienia, aby faktury nie były dopasowywane do linii, które w Twoim procesie są traktowane jako zamknięte, na przykład anulowanych lub usuniętych.

Wyboru dokonuje się osobno dla każdego typu dokumentu. Domyślnie nie jest wybrany żaden status, więc każdą linię można dopasować.

## **Kroki aktywacji**

1. Otwórz **Ustawienia → Typy dokumentów**.
2. Na karcie **Faktura** kliknij ikonę koła zębatego **Więcej ustawień** w prawym górnym rogu.

<figure><img src="../../../../../../.gitbook/assets/doc-type-invoice-0101-pl.png" alt="Karta „Faktura” z ikoną koła zębatego „Więcej ustawień” w prawym górnym rogu" width="800"><figcaption><p>Ikona koła zębatego otwiera ustawienia tego typu dokumentu.</p></figcaption></figure>

3. Otwórz sekcję **Zamówienie zakupu** i znajdź **Statusy wyłączania PO**.

<figure><img src="../../../../../../.gitbook/assets/doc-type-field-0101-pl.png" alt="Pole „Statusy wyłączania PO” z przyciskiem „Zastosuj”" width="800"><figcaption><p>Wybierz statusy, które chcesz wykluczyć z dopasowywania.</p></figcaption></figure>

### **Jak rozpoznać wyłączone zamówienie zakupu**

Na [ekranie dopasowania zamówień zakupu](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) linia z wyłączonym statusem jest oznaczona przekreśleniem i nie można jej przeciągnąć do dopasowania. Jeśli linii nie da się dopasować, porównaj jej status z listą wyłączonych statusów typu dokumentu.

<figure><img src="../../../../../../.gitbook/assets/po-disabled-row-historical-strike-strokes-masked-20261102.png" alt="Anulowana linia zamówienia zakupu wyświetlana jako przekreślona"><figcaption><p>Linia zamówienia zakupu o statusie Canceled jest przekreślona i nie można jej dopasować. Identyfikatory i liczby są ukryte.</p></figcaption></figure>

### **Jak to skonfigurować**

1. Kliknij pole **Statusy wyłączania PO**, aby otworzyć dostępne statusy.
2. Zaznacz pola wyboru statusów, które Twój proces wyłącza z dopasowywania. Odznacz pole, aby usunąć dany status z wyboru.

<figure><img src="../../../../../../.gitbook/assets/doc-type-options-0101-pl.png" alt="Lista „Statusy wyłączania PO” z jedenastoma statusami bez zaznaczeń" width="290"><figcaption><p>Zaznacz tylko statusy do wykluczenia i potwierdź przyciskiem „Zastosuj”.</p></figcaption></figure>

3. Kliknij **Zastosuj**, aby zapisać wybór dla tego typu dokumentu. Samo otwarcie listy nie zapisuje zmiany.

**Dostępne statusy**

Są to statusy linii zamówienia zakupu przekazywane przez Twój ERP. Zazwyczaj wyłącza się statusy oznaczające, że zamówienia nie można już zafakturować, takie jak „Odwołany”, „Usunięto” lub „Zamknięte”. Statusy takie jak „Otwarte” lub „Częściowo otrzymano” zwykle pozostawia się włączone, ponieważ faktury są do nich dopasowywane. Etykieta „Trzymać” oznacza wstrzymanie pozycji (Hold).

* Odwołany
* Usunięto
* Fakturowany
* Otwarte
* Częściowo zafakturowane
* Częściowo otrzymano
* Otrzymane
* Odrzucony
* Niezatwierdzony
* Trzymać
* Zamknięte
