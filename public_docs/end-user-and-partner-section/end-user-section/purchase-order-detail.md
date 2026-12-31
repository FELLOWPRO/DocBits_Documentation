# Szczegóły zamówienia zakupu

Czy dostarczono wszystkie zamówione towary? Porównaj ilość zamówioną i otrzymaną w każdym wierszu. Jeśli się różnią, sprawdź wartości w podglądzie oryginalnego dokumentu.

## Otwieranie zamówienia

1. W menu głównym otwórz listę zamówień zakupu.
2. Wyszukaj numer zamówienia lub zawęź listę za pomocą filtrów.
3. W odpowiednim wierszu wybierz opcję wyświetlenia zamówienia. Poszukaj ikony oka lub kolumny z działaniami.

Przed porównaniem pozycji sprawdź numer zamówienia w nagłówku.

<figure><img src="../../.gitbook/assets/purchase-order-detail-pl.png" alt="Szczegóły zamówienia po polsku z ośmioma polami i kolumnami ilości oraz cen"><figcaption><p>U góry widać dane zamówienia, a pod nimi nagłówki kolumn. Wartości są zasłonięte. Poszczególne pozycje i oryginalny dokument znajdują się poza kadrem.</p></figcaption></figure>

## Dane zamówienia

| Pole | Znaczenie |
| --- | --- |
| **Status zamówienia** | Aktualny stan zamówienia, na przykład OPEN dla otwartego zamówienia. |
| **Numer zamówienia zakupu** | Unikatowy numer zamówienia. |
| **Data zamówienia** | Dzień złożenia zamówienia. |
| **Żądana data dostawy** | Termin dostawy wskazany w zamówieniu. |
| **Całkowita kwota** | Wartość całego zamówienia. |
| **Nazwa strony wysyłającej** | Mimo obecnej etykiety pole wskazuje odbiorcę dostawy. |
| **Magazyn** | Magazyn, dla którego zamówiono towary. |
| **Geokodowanie** | Kod lokalizacji magazynu. |

## Sprawdzanie pozycji zamówienia

Każdy wiersz odpowiada jednej pozycji zamówienia. Zielony znacznik obok otrzymanej ilości oznacza, że dostarczono całą zamówioną ilość dla tej pozycji.

| Kolumna | Znaczenie |
| --- | --- |
| **Status** | Stan pozycji, na przykład OPEN. |
| **Numer wiersza** | Numer pozycji w zamówieniu. |
| **Identyfikator przedmiotu** | Wewnętrzny numer artykułu. |
| **ID pozycji dostawcy** | Numer artykułu stosowany przez dostawcę. |
| **Opis** | Nazwa towaru lub usługi. |
| **Ilość** | Liczba zamówionych jednostek. |
| **Otrzymana ilość** | Liczba jednostek dostarczonych do tej pory. |
| **Cena jednostkowa** | Cena za jedną jednostkę. |
| **Całkowita kwota** | Wartość tej pozycji. |

### Opłaty przypisane do pozycji

Jeśli do pozycji przypisano na przykład część kosztów transportu lub obsługi, w pierwszej kolumnie pojawi się ikona opłat. Wybierz ją, aby wyświetlić lub ukryć tabelę z identyfikatorem, kwotą i rodzajem opłaty oraz numerem powiązanego zamówienia. Jeśli do pozycji nie przypisano opłat, ikona się nie pojawi.

DocBits odczytuje opłaty z dokumentu zamówienia. Aby porównać je z fakturą, zobacz [Narzędzia do uzgadniania zamówień](purchase-order-matching/purchase-order-matching-tools.md) i [Porównywanie sumy opłat](../../administration-and-setup/workflow/cards-overview/and/compare-with-purchase-order/compare-total-charges.md).

## Podgląd dokumentu

Porównaj odczytane dane z oryginalnym zamówieniem w podglądzie PDF. Jeśli podglądu nie ma obok danych zamówienia, przewiń stronę poniżej listy pozycji.

## Nie znaleziono zamówienia

Jeśli numer w adresie strony nie odpowiada żadnemu zamówieniu w Twojej organizacji, DocBits wyświetli komunikat o braku danych. Wróć do [listy zamówień zakupu](purchase-order-dashboard.md) i otwórz zamówienie z listy.

## Powiązane instrukcje

- [Lista zamówień zakupu](purchase-order-dashboard.md) ułatwia wyszukiwanie i filtrowanie zamówień.
- [Uzgadnianie zamówień](purchase-order-matching/README.md) opisuje, jak porównać fakturę z zamówieniem.
