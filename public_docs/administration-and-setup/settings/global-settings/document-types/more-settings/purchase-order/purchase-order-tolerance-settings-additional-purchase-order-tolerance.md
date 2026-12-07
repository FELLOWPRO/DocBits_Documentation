# Ustawienia tolerancji zamówienia zakupu / Dodatkowa tolerancja zamówienia zakupu

Tolerancje decydują, jak bardzo faktura może odbiegać od zamówienia zakupu, zanim DocBits oznaczy niezgodność. Małe różnice, na przykład różnica zaokrąglenia w cenie jednostkowej lub nieco wyższy koszt transportu, mogą wtedy zostać zaakceptowane bez pracy ręcznej. Ta strona opisuje tolerancje ustawiane w ustawieniach typu dokumentu: **PO Tolerance Setting** (ilość i cena jednostkowa) oraz **Additional PO Tolerance Setting** (transport, opłaty i podatek).

## Kiedy te tolerancje obowiązują

Wartości te są używane, gdy przełącznik **PO Tolerance Setting** jest włączony. Wtedy tolerancje ceny jednostkowej i ilości pochodzą z ustawień typu dokumentu na tej stronie, a nie z zestawu zasad. W przeciwnym razie obowiązuje tolerancja zasad dopasowywania. Zobacz [Zasady dopasowywania zamówień zakupu](purchase-order-matching-rules.md), gdzie na diagramie zasad pojawia się też uwaga, gdy używane są ustawienia typu dokumentu.

### **Ustawienie do konfigurowania tolerancji zamówienia zakupu**

Przejdź do **Settings → Document Processing → Document Types**, wybierz ikonę koła zębatego (**More Settings**) na karcie typu dokumentu, otwórz sekcję **Purchase Order** i znajdź **PO Tolerance Setting**.

#### **Jak to działa**

Po włączeniu to ustawienie pozwala zdefiniować tolerancje dla **Ilości** i/lub **Ceny jednostkowej**. Tolerancje te mogą być ustawione jako procent lub jako wartość stała. Oznacza to, że faktura może odbiegać od zamówienia zakupu (PO) w określonym zakresie tolerancji, nie będąc oznaczoną jako niezgodność, co zapewnia elastyczność przy jednoczesnym zapewnieniu płynności przetwarzania.

{% hint style="info" %}
Tolerancje działają w obie strony: wartość faktury może być wyższa lub niższa niż wartość PO w dozwolonym zakresie.
{% endhint %}

#### **Jak to ustawić**

* **Włącz ustawienie:**
  * Włącz ustawienie tolerancji PO za pomocą przycisku przełącznika.
* **Skonfiguruj tolerancje:**
  * Pojawią się dwa pola:
    * Jedno pole dla **Kwoty tolerancji ilości**.
    * Jedno pole dla **Kwoty tolerancji ceny jednostkowej**.
  * Za każdym polem znajduje się menu rozwijane, w którym można wybrać typ tolerancji:
    * **Procent:** procent wartości zamówienia zakupu. Strona przyjmuje procent od 1 do 100 i poza tym zakresem pokazuje błąd.
    * **Wartość:** stała kwota, o którą wartość może się różnić. Dla ilości jest to liczba jednostek, dla ceny jednostkowej kwota w walucie zamówienia zakupu.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-tolerance-pl.png" alt="Blok PO Tolerance Setting z tolerancją ilości i ceny jednostkowej"><figcaption><p>Tolerancja ilości i ceny jednostkowej, każda z kwotą i typem (procent lub wartość).</p></figcaption></figure>

#### **Przykładowy scenariusz:**

* Załóżmy, że **Tolerancja ceny jednostkowej** jest ustawiona na **5%**.
* Zamówienie zakupu zawiera dwie pozycje:
  * **Pozycja 1:** Cena jednostkowa = **5,00**
  * **Pozycja 2:** Cena jednostkowa = **2,00**
* Na fakturze:
  * **Pozycja 1:** Cena jednostkowa została dostosowana do **4,80** (**w ramach** tolerancji 5%).
  * **Pozycja 2:** Cena jednostkowa została dostosowana do **2,20** (**poza** tolerancją 5%).
* **Wynik:**
  * Pozycja 1 **nie jest oznaczona** jako niezgodność, ponieważ 4,80 mieści się w 5% od 5,00.
  * Pozycja 2 **jest oznaczona** jako niezgodność, ponieważ 2,20 przekracza dozwolone odchylenie 5% od 2,00. Użytkownik musi podjąć działania w celu rozwiązania niezgodności przed dalszym przetwarzaniem faktury.

<figure><img src="../../../../../../.gitbook/assets/image (408).png" alt="Tabela pozycji porównująca ilości i ceny jednostkowe z PO i faktury, z podświetloną drugą pozycją (2,00 wobec 2,20)"><figcaption><p>Druga pozycja jest podświetlona, ponieważ 2,20 przekracza tolerancję.</p></figcaption></figure>

### Ustawienie do konfigurowania dodatkowych ustawień tolerancji zamówienia zakupu

Przejdź do **Settings → Document Processing → Document Types**, wybierz ikonę koła zębatego (**More Settings**) na karcie typu dokumentu, otwórz sekcję **Purchase Order** i znajdź **Additional PO Tolerance Setting**.

#### **Jak to działa**

Po włączeniu to ustawienie pozwala zdefiniować tolerancje dla **Transportu**, **Opłat** i/lub **Podatku**. Tolerancje te mogą być ustawione jako procent lub jako wartość stała, co umożliwia niewielkie różnice faktur w stosunku do wartości PO bez oznaczania ich jako niezgodności. Przy tolerancji transportu 5 % koszt transportu 10,40 na fakturze jest na przykład akceptowany względem 10,00 na zamówieniu zakupu, natomiast 10,60 zostanie oznaczone.

{% hint style="info" %}
Podobnie jak standardowe ustawienia tolerancji, te tolerancje obowiązują w obie strony.
{% endhint %}

#### **Jak to ustawić**

* **Włącz ustawienie:**
  * Włącz dodatkowe ustawienie tolerancji PO za pomocą przycisku przełącznika.
* **Skonfiguruj tolerancje:**
  * Pojawią się trzy pola:
    * Po jednym polu dla kwot tolerancji dla **Transportu**, **Opłat** i **Podatku**.
  * Każde pole ma towarzyszące menu rozwijane, w którym można wybrać typ tolerancji:
    * **Procent:** Tolerancja jest definiowana jako procent.
    * **Wartość:** Tolerancja jest definiowana jako stała kwota.

<figure><img src="../../../../../../.gitbook/assets/image (409).png" alt="Włączone Additional PO Tolerance Setting z tolerancją transportu, opłat i podatku ustawioną na 5 procent"><figcaption><p>Tolerancja transportu, opłat i podatku, każda ustawiona na 5 procent.</p></figcaption></figure>
