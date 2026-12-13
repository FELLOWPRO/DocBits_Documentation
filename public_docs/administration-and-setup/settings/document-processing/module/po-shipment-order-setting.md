# Ustawienia zamówienia wysyłki PO

## **Przegląd**

Sekcja **Zamówienie wysyłki PO** zawiera szczegółowe informacje dotyczące statusu dostawy i faktur dla dopasowanych pozycji zamówienia zakupu. Pomaga, gdy zamówienie zakupu jest dostarczane i fakturowane w kilku częściach: widzisz dla każdej pozycji, ile zostało wysłane, ile zafakturowane i ile pozostaje jeszcze do zafakturowania. Ta sekcja pojawia się w ramach ekranu **Dopasowanie zamówienia zakupu**, gdy funkcja jest włączona.

## **Jak włączyć**

Aby aktywować tę funkcję:

1. Przejdź do **Ustawienia** → **Moduł** → **Zamówienia i finanse** (grupa na pasku bocznym **Przetwarzanie dokumentów**). Tę stronę mogą otworzyć tylko administratorzy.
2. Otwórz kartę **Zamówienie zakupu** (*Dopasowanie i walidacja zamówień*); jest otwarta po wejściu na stronę.
3.  Włącz przełącznik **Zamówienie wysyłki PO**. Zapisuje się od razu i obowiązuje dla całej organizacji.

    <div align="left"><figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-pl.png" alt="Strona Zamówienia i finanse z otwartą kartą Zamówienie zakupu; Zamówienie wysyłki PO to trzeci przełącznik, pod Panel PO." width="563"><figcaption><p>Ustawienia → Moduł → Zamówienia i finanse → Zamówienie zakupu</p></figcaption></figure></div>

Przełącznik tylko dodaje panel **PO Shipment Order** do ekranu dopasowania zamówienia zakupu; nie zmienia żadnych danych i nie wpływa na eksport. Panel potrzebuje danych o dostawach z Twojego ERP, więc bez nich pozostaje pusty. Ta sama karta zawiera jeszcze dwa przełączniki działające niezależnie od niego: **Panel PO** dodaje do lewego menu dashboard zamówień zakupu, a **Panel zamówień wysyłkowych** dodaje do lewego menu dashboard zamówień wysyłkowych.

## **Gdzie się pojawia**

Po włączeniu sekcja Zamówienie wysyłki PO staje się widoczna w interfejsie Dopasowanie zamówienia zakupu.

![](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252F2R9tB3JySdIMk8meRSVZ%252FPO-Shipment-Order-1.jpg%3Falt%3Dmedia%26token%3D70aa50f4-84cd-4a55-b580-037b893d1f5b\&width=768\&dpr=4\&quality=100\&sign=e4619335\&sv=2)

### **Zamówienie wysyłki PO – Opisy pól**

* **ID pozycji** Identyfikuje konkretną pozycję w zamówieniu zakupu.
* **Numer dostawy** Numer referencyjny dla przesyłki lub dostawy.
* **Ilość wysłana** Ilość dostarczona lub odebrana.
* **Ilość zafakturowana** Ilość, która została już zafakturowana.
* **Ilość otwarta na fakturę** Ilość nadal otwarta do faktury (obliczana jako _Ilość wysłana - Ilość zafakturowana_).
* **Pasek postępu i procent**
  * Pokazuje, ile z wysłanej ilości zostało dopasowane do faktur.
  * Rozpoczyna się od 0% dla nowych zamówień zakupu.
  * Aktualizuje się kumulatywnie w przypadku wielu faktur.
  * Odzwierciedla ogólny postęp zafakturowanych w porównaniu z wysłanymi pozycjami.
* **Obiecana data dostawy** Przewidywana data dostawy dla pozycji zamówienia.
*   **Wskaźnik opóźnienia**

    Wyświetla liczbę dni opóźnienia dostawy na podstawie **Obiecanej daty dostawy**.

**Powiązane instrukcje** · [Moduł](README.md)
