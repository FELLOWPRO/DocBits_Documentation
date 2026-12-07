# Mapowania EDI

Strony mapowań EDI to tabele referencyjne. Każdy wiersz zawiera nazwę pola DocBits, element EDI (segment i pozycję, na przykład `BIG02`), który zwykle dostarcza jego wartość, oraz krótki opis. Wiersze oznaczone „not mapped yet” nie mają w tabeli elementu źródłowego. Używaj tych tabel podczas przygotowywania lub przeglądu transformacji i ścieżek ekstrakcji dla typu dokumentu EDI; sposób konfiguracji EDI opisują [Ustawienia EDI](../README.md).

Aby znaleźć hierarchię mapowania w aktualnej aplikacji:

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i znajdź typ dokumentu, którego używasz dla dokumentu elektronicznego, na przykład **Faktura**.
2. Wybierz **E-dokument** na karcie tego typu dokumentu. Kolejny widok grupuje dostępne części mapowania według formatu dokumentu elektronicznego.
3. Znajdź **EDI** na liście formatów i rozwiń grupę. Przedstawiona hierarchia zawiera **Structure Descriptor**, **Transformację**, **Podgląd** i **Ścieżki ekstrakcji**. Kolumny pokazują nazwę każdej części, jej status, typ, wersję i datę ostatniej modyfikacji.

<figure><img src="../../../../../../../.gitbook/assets/dbdc226228-invoice-card-en-20261030.png" alt="Karta typu dokumentu Faktura z linkiem E-dokument w stopce"><figcaption>Wybierz E-dokument na karcie odpowiedniego typu dokumentu. Ten przykład używa typu Faktura (zrzut ekranu w języku angielskim).</figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/dbdc228-edi-hierarchy-en-20261030.png" alt="Rozwinięta grupa mapowania EDI ze Structure Descriptor, Transformacją, Podglądem i Ścieżkami ekstrakcji, z typami JSON i XSLT"><figcaption>Rozwinięta grupa EDI. Kolumna Status pokazuje, czy plik jest wersją domyślną (Default), czy niestandardową (Custom) dla Twojej organizacji (zrzut ekranu w języku angielskim).</figcaption></figure>

Otwórz stronę dla typu wiadomości, z którym pracujesz:

* [Mapowanie EDI 810 (Faktura)](edi-810-invoice-mapping.md)
* [Mapowanie EDI 850 (Zamówienie zakupu)](edi-850-purchase-order-mapping.md)
* [Mapowanie EDI 855 (Potwierdzenie zamówienia zakupu)](edi-855-purchase-order-acknowledgement-mapping.md)
* [Mapowanie EDI 856 (Awizo wysyłki)](edi-856-advance-shipment-notice-mapping.md)

Tabele mają charakter przykładowy. Sprawdź każde mapowanie w instrukcji wdrożeniowej partnera i przetestuj na reprezentatywnym pliku, zanim na nim zaczniesz polegać.
