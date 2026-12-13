# Statusy wyłączenia zamówienia zakupu

## **Przegląd**

Ustawienie **PO disable statuses** określa, które statusy linii zamówienia zakupu (PO) są wyłączone z dopasowywania. Linia z wyłączonym statusem jest na ekranie dopasowania wyświetlana jako przekreślona i nie można jej przeciągnąć do dopasowania. Użyj tego ustawienia, aby faktury nie były dopasowywane do linii, które w Twoim procesie są traktowane jako zamknięte, na przykład anulowanych lub usuniętych.

Wyboru dokonuje się osobno dla każdego typu dokumentu. Domyślnie nie jest wybrany żaden status, więc każdą linię można dopasować.

## **Kroki aktywacji**

1. Otwórz **Settings → Document Processing → Document Types**.
2. Znajdź typ dokumentu, który chcesz skonfigurować. Poniższy przykład dotyczy typu **Invoice**. Otwórz jego przycisk koła zębatego (**More settings**).

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-invoice-card-native-en-20261102.png" alt="Karta typu dokumentu Invoice z kołem zębatym More settings"><figcaption><p><em>Ilustracja · angielski</em> — Karta Invoice i jej koło zębate More settings.</p></figcaption></figure>

3. Otwórz sekcję **Purchase Order** i znajdź **PO disable statuses**.

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-field-native-en-20261102.png" alt="Pole PO disable statuses ze strzałką rozwijania i przyciskiem Apply"><figcaption><p><em>Ilustracja · angielski</em> — Pole PO disable statuses i jego przycisk Apply. Domyślnie nie jest wybrany żaden status.</p></figcaption></figure>

### **Jak rozpoznać wyłączone zamówienie zakupu**

Na [ekranie dopasowania zamówień zakupu](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) linia z wyłączonym statusem jest oznaczona przekreśleniem i nie można jej przeciągnąć do dopasowania. Jeśli linii nie da się dopasować, porównaj jej status z listą wyłączonych statusów typu dokumentu.

<figure><img src="../../../../../../.gitbook/assets/po-disabled-row-historical-strike-strokes-masked-20261102.png" alt="Anulowana linia zamówienia zakupu wyświetlana jako przekreślona"><figcaption><p>Linia zamówienia zakupu o statusie Canceled jest przekreślona i nie można jej dopasować. Identyfikatory i liczby są ukryte.</p></figcaption></figure>

### **Jak to skonfigurować**

1. Kliknij pole **PO disable statuses**, aby otworzyć dostępne statusy.
2. Zaznacz pola wyboru statusów, które Twój proces wyłącza z dopasowywania. Odznacz pole, aby usunąć dany status z wyboru.

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-options-native-en-20261102.png" alt="Lista rozwijana PO disable statuses z jedenastoma polami wyboru statusów i przyciskiem Apply"><figcaption><p><em>Ilustracja · angielski</em> — Dostępne statusy z polem wyboru przy każdym oraz przycisk Apply.</p></figcaption></figure>

3. Kliknij **Apply**, aby zapisać wybór dla tego typu dokumentu. Samo otwarcie listy nie zapisuje zmiany.

**Dostępne statusy**

Są to statusy linii zamówienia zakupu przekazywane przez Twój ERP. Zazwyczaj wyłącza się statusy oznaczające, że zamówienia nie można już zafakturować, takie jak Canceled, Deleted lub Closed. Statusy takie jak Open lub Partially Received zwykle pozostawia się włączone, ponieważ faktury są do nich dopasowywane.

* Canceled
* Deleted
* Invoiced
* Open
* Partially Invoiced
* Partially Received
* Received
* Rejected
* Unapproved
* Hold
* Closed
