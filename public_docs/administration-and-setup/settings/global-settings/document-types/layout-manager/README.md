# Menedżer układu

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules for the Invoice document type: the Layouts and Selection rules tabs with their counts, the Document Type chip, the Field Validation, Approval, Reject and Review screen tabs, the layout cards with their Custom badge and Edit, Clone and Delete actions, and the New layout button"><figcaption>Menedżer układu dla typu dokumentu Invoice.</figcaption></figure>

**Menedżer układu** decyduje o tym, jak typ dokumentu wygląda dla osób, które walidują, zatwierdzają, odrzucają i przeglądają dokumenty: które pola i grupy pojawiają się na ekranie, w jakiej kolejności i jak zachowuje się każde pole. Każdy typ dokumentu ma własne układy.

Strona otwiera się jako **Layouts & Selection Rules**: układy to wielokrotnego użytku zestawy pól, niezależne od pochodzenia dokumentu, a reguły decydują, który układ otrzymuje dokument.

#### Ekrany i typy układów

Walidacja, zatwierdzanie, odrzucanie i przegląd to osobne ekrany, a każdy z nich ma własne układy, własne reguły i własny układ domyślny — reguła zatwierdzania nigdy nie zmienia ekranu walidacji. Ekran przełączasz zakładkami **Field Validation**, **Approval**, **Reject** i **Review**.

#### Karty układów

Na zakładce **Layouts** każdy układ wybranego ekranu jest kartą. Karta pokazuje nazwę układu, informację, czy należy do Twojej organizacji (**Custom**), czy jest **System default**, kiedy był ostatnio edytowany oraz czy wskazuje go reguła wyboru. **Edit** otwiera układ w Layout Builder, **Clone** kopiuje go pod wybraną przez Ciebie nazwą, a **Delete** usuwa go — domyślny układ systemowy można tylko przeglądać, nie można go zmienić ani usunąć. **New layout** prosi o nazwę i otwiera Layout Builder na nowym, pustym układzie. Filtr nad kartami przełącza między **All**, **My layouts** i **System**.

#### Layout Builder

**Edit** otwiera [Layout Builder](navigating-the-layout-manager.md):

* **Structure**, **Fields** i **Elements** po lewej stronie — układ w postaci drzewa, każde pole typu dokumentu z licznikiem już umieszczonych pól oraz grupy i elementy formularza, które możesz przeciągnąć na obszar roboczy.
* **Obszar roboczy** pośrodku pokazuje układ tak, jak widzi go użytkownik. **Main layout** i **Table** przełączają między stroną a tabelą pozycji, a **Document** otwiera obok przykładowy dokument.
* Panel **Properties** po prawej stronie podąża za wybranym elementem, a jego ustawienia pogrupowano w **Display**, **Behaviour**, **Values & lists** i **Automation**. Grupy i separatory poziome mają także **Borders & spacing**.

**Save** w nagłówku zapisuje układ. Pozostałe akcje nagłówka opisuje [Zapisywanie i stosowanie zmian](save-and-apply-changes.md).

#### Jaki układ otrzymuje dokument

Zakładka **Selection rules** każdego ekranu zawiera reguły wybierające układ, a wiersz **FALLBACK** to domyślny układ używany, gdy żadna reguła nie pasuje. Zobacz [Reguły wyboru układu](layout-selection-rules.md).

#### Powiązane strony

* [Przeznaczenie i zastosowanie](purpose-and-use.md)
* [Poruszanie się po Layout Builderze](navigating-the-layout-manager.md)
* [Konfigurowanie właściwości pól](configuring-field-properties.md)
* [Korzystanie z podglądu szablonu](using-the-template-preview.md)
* [Zapisywanie i stosowanie zmian](save-and-apply-changes.md)
* [Reguły wyboru układu](layout-selection-rules.md)
* [Najlepsze praktyki](best-practices.md)
* [Rozwiązywanie problemów](troubleshooting.md)
