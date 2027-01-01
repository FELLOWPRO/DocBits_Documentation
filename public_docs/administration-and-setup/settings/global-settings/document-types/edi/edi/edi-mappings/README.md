# Mapowania EDI

Strony mapowań EDI to tabele referencyjne. Każdy wiersz zawiera nazwę pola DocBits, element EDI (segment i pozycję, na przykład `BIG02`), który zwykle dostarcza jego wartość, oraz krótki opis. Wiersze oznaczone „not mapped yet” nie mają w tabeli elementu źródłowego. Używaj tych tabel podczas przygotowywania lub przeglądu transformacji i ścieżek ekstrakcji dla typu dokumentu EDI; sposób konfiguracji EDI opisują [Ustawienia EDI](../README.md).

Aby znaleźć hierarchię mapowania w aktualnej aplikacji:

1. Otwórz **Ustawienia → Typy dokumentów** i znajdź typ dokumentu, którego używasz dla dokumentu elektronicznego, na przykład **Faktura**.
2. U dołu karty **Faktura** wybierz **E-dokument**, aby wyświetlić mapowania według formatu.
3. Znajdź **EDI** na liście formatów i rozwiń grupę. Przedstawiona hierarchia zawiera **STRUCTURE DESCRIPTOR**, **TRANSFORMATION**, **PREVIEW** i **EXTRACTION PATHS**. Kolumny pokazują nazwę każdej części, jej status, typ, wersję i datę ostatniej modyfikacji.

<figure><img src="../../../../../../../.gitbook/assets/doc-type-invoice-0101-pl.png" alt="Karta „Faktura” z łączem „E-dokument” u dołu" width="800"><figcaption><p>Aby przejść do mapowań EDI, wybierz „E-dokument” na karcie właściwego typu dokumentu.</p></figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/doc-type-edi-0101-pl.png" alt="Grupa EDI z opisem struktury, transformacją, podglądem i ścieżkami ekstrakcji" width="800"><figcaption><p>Kolumna „Status” pokazuje, czy organizacja korzysta z pliku domyślnego, czy z własnej wersji.</p></figcaption></figure>

Otwórz stronę dla typu wiadomości, z którym pracujesz:

* [Mapowanie EDI 810 (Faktura)](edi-810-invoice-mapping.md)
* [Mapowanie EDI 850 (Zamówienie zakupu)](edi-850-purchase-order-mapping.md)
* [Mapowanie EDI 855 (Potwierdzenie zamówienia zakupu)](edi-855-purchase-order-acknowledgement-mapping.md)
* [Mapowanie EDI 856 (Awizo wysyłki)](edi-856-advance-shipment-notice-mapping.md)

Tabele mają charakter przykładowy. Sprawdź każde mapowanie w instrukcji wdrożeniowej partnera i przetestuj na reprezentatywnym pliku, zanim na nim zaczniesz polegać.
