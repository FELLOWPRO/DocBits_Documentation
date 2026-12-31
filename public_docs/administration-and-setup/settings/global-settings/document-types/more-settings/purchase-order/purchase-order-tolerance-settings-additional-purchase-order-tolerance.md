# Ustawienia tolerancji zamówienia zakupu / Dodatkowa tolerancja zamówienia zakupu

Tolerancje decydują, jak bardzo faktura może odbiegać od zamówienia zakupu, zanim DocBits oznaczy niezgodność. Małe różnice, na przykład różnica zaokrąglenia ceny jednostkowej lub nieco wyższy koszt transportu, mogą wtedy zostać zaakceptowane bez pracy ręcznej. Ta strona opisuje tolerancje ustawiane w ustawieniach typu dokumentu: **Ustawienie tolerancji PO** (ilość i cena jednostkowa) oraz **Additional PO Tolerance Setting** (transport, opłaty i podatek).

## Kiedy te tolerancje obowiązują

Wartości te są używane, gdy przełącznik **Ustawienie tolerancji PO** jest włączony. Wtedy tolerancje ceny jednostkowej i ilości pochodzą z ustawień typu dokumentu na tej stronie, a nie z zestawu zasad. W przeciwnym razie obowiązuje tolerancja zasad dopasowywania. Zobacz [Zasady dopasowywania zamówień zakupu](purchase-order-matching-rules.md), gdzie na diagramie zasad pojawia się też uwaga, gdy używane są ustawienia typu dokumentu.

## **Ustawienie do konfigurowania tolerancji zamówienia zakupu**

Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, wybierz ikonę koła zębatego (**More Settings**) na karcie typu dokumentu, otwórz sekcję **Purchase Order** i znajdź **Ustawienie tolerancji PO**.

### **Jak to działa**

Po włączeniu to ustawienie pozwala zdefiniować tolerancje dla **Quantity** i/lub **Unit Price**. Tolerancje te można ustawić jako procent lub jako wartość stałą. Oznacza to, że faktura może odbiegać od zamówienia zakupu (PO) w określonym zakresie tolerancji bez oznaczenia jej jako niezgodność, co zapewnia elastyczność i płynne przetwarzanie.

{% hint style="info" %}
Tolerancje działają w obu kierunkach: wartość faktury może być wyższa lub niższa niż wartość PO w dozwolonym zakresie.
{% endhint %}

### **Jak to ustawić**

1. **Włącz ustawienie:**
   * Włącz opcję **Ustawienie tolerancji PO**.
2. **Skonfiguruj tolerancje:**
   * Pojawią się dwa pola:
     * Jedno pole dla **Quantity Tolerance Amount**.
     * Jedno pole dla **Unit Price Tolerance Amount**.
   * Za każdym polem znajduje się menu rozwijane, w którym można wybrać typ tolerancji:
     * **Percent:** procent wartości zamówienia zakupu. Strona przyjmuje procent od 1 do 100 i poza tym zakresem wyświetla błąd.
     * **Value:** stała kwota, o którą wartość może się różnić. Dla ilości jest to liczba jednostek, dla ceny jednostkowej kwota w walucie zamówienia zakupu.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-pl.png" alt="Tolerancja ilości wynosi 0,5 jednostki, a tolerancja ceny jednostkowej wynosi 1%"><figcaption><p>W tym przykładzie dla ilości dopuszczalne jest odchylenie o stałą wartość 0,5. Dla ceny jednostkowej margines wynosi 1%.</p></figcaption></figure>

### **Przykładowy scenariusz:**

* Załóżmy, że **tolerancja ceny jednostkowej** jest ustawiona na **5%**.
* Zamówienie zakupu zawiera dwie pozycje:
  * **Pozycja 1:** Cena jednostkowa = **5.00**
  * **Pozycja 2:** Cena jednostkowa = **2.00**
* Na fakturze:
  * **Pozycja 1:** Cena jednostkowa została dostosowana do **4.80** (**w ramach** tolerancji 5%).
  * **Pozycja 2:** Cena jednostkowa została dostosowana do **2.20** (**poza** tolerancją 5%).
* **Wynik:**
  * Pozycja 1 **nie jest oznaczona** jako niezgodność, ponieważ 4.80 mieści się w granicach 5% od 5.00.
  * Pozycja 2 **jest oznaczona** jako niezgodność, ponieważ 2.20 przekracza dozwolone odchylenie 5% od 2.00. Użytkownik musi teraz podjąć działania w celu rozwiązania niezgodności, zanim faktura będzie mogła być dalej przetwarzana.

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Line items table comparing PO and invoice quantities and unit prices with the second line (2.00 vs 2.20) highlighted"><figcaption><p>Druga pozycja jest podświetlona, ponieważ 2.20 przekracza tolerancję.</p></figcaption></figure>

## Ustawienie do konfigurowania dodatkowych ustawień tolerancji zamówienia zakupu

Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, wybierz ikonę koła zębatego (**More Settings**) na karcie typu dokumentu, otwórz sekcję **Purchase Order** i znajdź **Additional PO Tolerance Setting**.

### **Jak to działa**

Po włączeniu to ustawienie pozwala zdefiniować tolerancje dla **Freight**, **Charges** i/lub **Tax**. Tolerancje te można ustawić jako procent lub jako wartość stałą, co umożliwia nieznaczne odchylenie faktur od wartości PO bez oznaczania ich jako niezgodności. Przy tolerancji transportu 5 % koszt transportu 10.40 na fakturze jest na przykład akceptowany względem 10.00 na zamówieniu zakupu, natomiast 10.60 zostaje oznaczony.

{% hint style="info" %}
Podobnie jak standardowe ustawienia tolerancji, te tolerancje obowiązują w obu kierunkach.
{% endhint %}

### **Jak to ustawić**

1. **Włącz ustawienie:**
   * Włącz Additional PO Tolerance Setting za pomocą przycisku przełącznika.
2. **Skonfiguruj tolerancje:**
   * Pojawią się trzy pola:
     * Po jednym polu dla kwot tolerancji dla **Freight**, **Charges** i **Tax**.
   * Każde pole ma towarzyszące menu rozwijane, w którym można wybrać typ tolerancji:
     * **Percent:** Tolerancja jest definiowana jako procent.
     * **Value:** Tolerancja jest definiowana jako stała kwota.

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Additional PO Tolerance Setting enabled with Freight, Charges and Tax Tolerance each set to 5 percent"><figcaption><p>Tolerancja transportu, opłat i podatku, każda ustawiona na 5 procent.</p></figcaption></figure>
