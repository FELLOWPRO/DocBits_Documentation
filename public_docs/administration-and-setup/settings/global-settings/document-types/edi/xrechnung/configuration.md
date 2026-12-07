# Konfiguracja XRechnung

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits Poradnik dotyczący e-faktury: Przetwarzaj XRechnung / ZUGFeRD (Factur-X), sprawdzaj poprawność danych i automatyzuj przepływy pracy
{% endembed %}

XRechnung konfiguruje się tak samo jak pozostałe formaty dokumentów elektronicznych. Zmieniaj te pliki tylko wtedy, gdy zarządzasz formatami dokumentów elektronicznych w swojej organizacji; potrzebujesz dostępu administratora.

## Gdzie to znaleźć

**Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, otwórz **E-Doc** dla typu dokumentu (zwykle Faktura) i rozwiń format XRechnung. Format wymienia swoje pliki konfiguracyjne ze statusem (Default lub Custom), typem, wersją i datą ostatniej modyfikacji. Sposób otwierania, edytowania i testowania plików jest taki sam jak w EDI; zob. [ustawienia EDI](../edi/README.md).

## Trzy pliki

| Plik | Typ | Do czego służy |
| :--- | :--- | :--- |
| Transformation | XSLT | Konwertuje XML przychodzącego XRechnung na ustrukturyzowany XML, z którym pracuje DocBits. Odczytuje wartości za pomocą wyrażeń takich jak `<xsl:value-of select="//INVOICE/INVOICE_ID/text()" />`. Zob. [Przewodnik po Transformation](../edi/edi-transformation-file-guide.md). |
| Extraction Paths | JSON | Wyrażenia XPath, które mapują wartości tego XML na pola DocBits i kolumny tabeli, na przykład `"invoice_id": "//INVOICE/INVOICE_ID/text()"`. Aby dodać pole, dodaj dla niego ścieżkę. Zob. [Przewodnik po Extraction Paths](../edi/edi-extraction-paths-file-guide.md). |
| Preview | XSLT | Steruje czytelnym widokiem dokumentu. Zob. [Przewodnik po Preview](../edi/edi-preview-file-guide.md) i [Podgląd standardowy](standard-preview.md). |

Wartość musi najpierw zostać dostarczona przez Transformation, zanim Extraction Path będzie mogła ją pobrać: aby wyodrębnić dodatkową wartość, taką jak numer referencyjny klienta, dodaj ją w Transformation, a następnie dodaj jej ścieżkę w Extraction Paths.

## Zmiana i testowanie

Aktywnych wersji nie można edytować bezpośrednio. Utwórz wersję roboczą za pomocą ikony ołówka, zmień ją, przetestuj za pomocą **Sample document** i **Run all steps** na wgranym pliku XRechnung, a następnie aktywuj ją znacznikiem wyboru. Aktywacja wersji zastępuje poprzednio aktywną, a wcześniejsze wersje pozostają na liście wersji.

## Typ dokumentu i noty kredytowe

Plik specyficzny dla organizacji (Custom) ma pierwszeństwo przed plikiem Default dla wykrytego formatu. Sprawdź, który węzeł przekształconego XML dostarcza typ dokumentu (`invoice_type`). Informacje o notach kredytowych (kody 381/261) wyświetlanych jako faktury znajdziesz w [Elektroniczna nota kredytowa jest rozpoznawana jako faktura](../credit-note-recognized-as-invoice.md). Mapowanie pól opisano na stronie [Mapowanie pól CII](versions/xrechnung-3-0.md).
