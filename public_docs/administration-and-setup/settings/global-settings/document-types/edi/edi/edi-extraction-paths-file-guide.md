# Przewodnik po pliku ścieżek ekstrakcji EDI

Konfiguracja **Ścieżek ekstrakcji** informuje DocBits, gdzie w ustrukturyzowanym dokumencie EDI/XML znaleźć wartości dokumentu. Mapuje pola dokumentu i kolumny tabel na wyrażenia XPath. Zmieniaj tę konfigurację tylko wtedy, gdy zarządzasz formatami dokumentów elektronicznych w swojej organizacji.

## Otwieranie ścieżek ekstrakcji

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.
2. Otwórz **E-dokument** dla typu dokumentu, który chcesz skonfigurować. Zrzuty ekranu poniżej pokazują **Zamówienie zakupu**; kroki są takie same dla innych typów dokumentów.
3. Rozwiń format **EDI** i wybierz kartę **Ścieżki ekstrakcji** (typ JSON).

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-list-pl.png" alt="Istniejący format EDI z czterema skonfigurowanymi atrybutami, w tym Ścieżkami ekstrakcji oznaczonymi jako JSON"><figcaption>EDI ma osobne kroki Transformacja, Podgląd i Ścieżki ekstrakcji.</figcaption></figure>

Jeśli musisz zmienić inny komponent EDI, skorzystaj z odpowiedniego przewodnika: [Transformacja](edi-transformation-file-guide.md) lub [Podgląd](edi-preview-file-guide.md).

## Odczyt mapowania

Nagłówek strony szczegółów pokazuje format i rozwijaną listę wersji; plakietka **Active** wskazuje wersję aktualnie używaną. Mapowanie JSON znajduje się w edytorze. **Format** porządkuje JSON do czytania; nie aktywuje wersji.

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-extraction-paths-pl.png" alt="Szczegóły Ścieżek ekstrakcji z aktywną wersją, edytorem JSON i przyciskiem Format"><figcaption>Aktywne mapowanie EDI zamówienia zakupu.</figcaption></figure>

JSON składa się z dwóch głównych części:

* `fields` mapuje pole DocBits, takie jak `invoice_id`, na XPath wartości w XML.
* `tables` wskazuje powtarzający się wiersz przez `row_path` i mapuje każdą kolumnę tabeli przez jej `name` i `path`.

Na przykład pokazane mapowanie zamówienia zakupu zawiera `"order_number": "//PURCHASE_ORDER/PURCHASE_ORDER_NUMBER/text()"`. Jego tabela `order_table` używa `"row_path": "//PURCHASE_ORDER/ORDER_LINES/ORDER_LINE"`, a ścieżka każdej kolumny (na przykład `ITEM_NUMBER/text()`) jest względna do wiersza. Struktura Twojego XML i nazwy pól DocBits mogą się różnić; kopiuj ścieżki z własnego dokumentu przykładowego, a nie z tego przykładu.

## Tworzenie i sprawdzanie zmiany

**Edit** (lub ołówek na liście wersji) tworzy **wersję roboczą**. Wprowadź zmiany JSON w tej wersji roboczej. **Zapisz** jest wyłączone, dopóki JSON jest nieprawidłowy. Przed aktywacją sprawdź nazwy pól i ścieżki względem swojego XML. Znacznik wyboru wersji roboczej na liście aktywuje tę wersję; aktywacja nowej wersji zastępuje poprzednio aktywną. Ikony kosza używaj tylko do usunięcia niepotrzebnej wersji roboczej.

Wybierz **Dokument przykładowy** i kliknij **Uruchom wszystkie kroki**. Porównaj zwrócone wartości z dokumentem źródłowym.

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-preview-en.png" alt="Starszy widok panelu testowego Ścieżek ekstrakcji z polem Document ID i przyciskiem Test"><figcaption>Przed aktywacją wersji roboczej przetestuj wybrane mapowanie na prawdziwym przykładowym dokumencie EDI (starszy widok, zrzut ekranu w języku angielskim).</figcaption></figure>

Twojego dokumentu nie ma na liście przykładów? Wklej jego identyfikator lub adres URL do **Dokument przykładowy**; otwórz przesłany dokument w DocBits, aby skopiować jego identyfikator. Informacje ogólne o tych plikach znajdziesz w [ustawieniach EDI](README.md) i [przewodniku wideo EDI](edi-videos.md).

## Obowiązujące reguły i aktywacja

Jeśli elektroniczna nota kredytowa jest wyświetlana jako Faktura, skorzystaj z [przewodnika rozwiązywania problemów z klasyfikacją](../credit-note-recognized-as-invoice.md). Opisuje on obowiązujące źródło niestandardowe lub domyślne, kody typów, ścieżki ekstrakcji i bezpieczną aktywację.
