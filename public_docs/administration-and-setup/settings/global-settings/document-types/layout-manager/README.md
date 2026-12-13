# Menedżer układu

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules for the Invoice document type: the Layouts and Selection rules tabs, the Document Type chip, the Field Validation, Approval, Reject and Review screen tabs, the layout cards with their Custom badge and Edit, Clone and Delete actions, and the New layout button"><figcaption><em>Ilustracja · angielski</em> — Menedżer układu dla typu dokumentu Invoice.</figcaption></figure>

**Menedżer układu** decyduje o tym, jak typ dokumentu wygląda dla osób, które walidują, zatwierdzają, odrzucają i przeglądają dokumenty: które pola i grupy pojawiają się na ekranie, w jakiej kolejności i jak zachowuje się każde pole. Każdy typ dokumentu ma własne układy.

Link **Layouts** na karcie typu dokumentu zawsze otwiera tę stronę, **Layouts & Selection Rules**. Układy to wielokrotnego użytku zestawy pól, niezależne od pochodzenia dokumentu, a [reguły wyboru](layout-selection-rules.md) decydują, który układ otrzymuje dokument. Jeśli **Manage Layouts** jest wyłączone dla typu dokumentu, strona zarządza tylko układami, a otwierają się one w kreatorze opartym na pochodzeniu, opisanym w [Układy według pochodzenia](../../../../setup/document-types/origin-layouts.md).

#### Ekrany i typy układów

Walidacja, zatwierdzanie, odrzucanie i przegląd to osobne ekrany, a każdy z nich ma własne układy, własne reguły i własny układ domyślny — reguła zatwierdzania nigdy nie zmienia ekranu walidacji. Ekran przełączasz zakładkami **Field Validation**, **Approval**, **Reject** i **Review**.

#### Karty układów

Na zakładce **Layouts** każdy układ wybranego ekranu jest kartą. Karta pokazuje nazwę układu, informację, czy należy do Twojej organizacji (**Custom**), czy jest **System default**, kiedy był ostatnio edytowany oraz czy wskazuje go reguła wyboru (**Not targeted by rules** lub **Target of n rules**). **Edit** otwiera układ w Layout Builder. **Clone** kopiuje go pod wybraną przez Ciebie nazwą; proponowana nazwa to nazwa układu z dopiskiem **(Clone)**, a zajęta nazwa otrzymuje numer, na przykład **(2)**. **Delete** usuwa układ niestandardowy po potwierdzeniu; układu, na który nadal wskazuje reguła wyboru, nie można usunąć, dopóki nie zmienisz lub nie usuniesz reguły. Domyślny układ systemowy można tylko przeglądać (**View** zamiast **Edit**) i klonować, nie można go zmienić ani usunąć. **New layout** prosi o nazwę i otwiera Layout Builder na nowym, pustym układzie. Tam, gdzie możliwy jest tylko jeden układ na typ (kreator oparty na pochodzeniu), DocBits otwiera istniejący układ i informuje o tym zamiast tworzyć drugi. Filtr nad kartami przełącza między **All**, **My layouts** i **System**.

#### Layout Builder

**Edit** otwiera [Layout Builder](navigating-the-layout-manager.md):

* **Structure**, **Fields** i **Elements** po lewej stronie — układ w postaci drzewa, każde pole typu dokumentu z licznikiem już umieszczonych pól oraz grupy i elementy formularza, które możesz przeciągnąć na obszar roboczy.
* **Obszar roboczy** pośrodku pokazuje układ tak, jak widzi go użytkownik. **Main layout** i **Table** przełączają między stroną a tabelą pozycji, a **Document** otwiera obok przykładowy dokument.
* Panel **Properties** po prawej stronie podąża za wybranym elementem, a jego ustawienia pogrupowano w **Display**, **Behaviour**, **Values & lists** i **Automation**. Grupy i separatory poziome mają także **Borders & spacing**, a elementy tabeli mają sekcję **Table**.

**Save** w nagłówku zapisuje układ; wcześniej DocBits sprawdza układ pod kątem problemów, takich jak brakująca nazwa, dwukrotnie użyte pole lub pusta grupa. Sprawdzanie, cofanie i ponawianie, przyciski JSON oraz ustawienia układu opisuje [Zapisywanie i stosowanie zmian](save-and-apply-changes.md).

#### Jaki układ otrzymuje dokument

Zakładka **Selection rules** każdego ekranu zawiera reguły wybierające układ, a wiersz **FALLBACK** to domyślny układ używany, gdy żadna reguła nie pasuje. Reguły są sprawdzane przy każdym otwarciu dokumentu, więc zapisana zmiana układu dotyczy także dokumentów przetworzonych wcześniej. Zobacz [Reguły wyboru układu](layout-selection-rules.md).

#### Dobra praktyka

* Grupuj powiązane pola i umieszczaj pola, których ludzie potrzebują najpierw, na górze każdej grupy.
* Sklonuj układ standardowy i dostosuj kopię zamiast zaczynać od zera, aby wszystkie układy zachowały tę samą podstawową strukturę. Układ domyślny systemu można tylko przeglądać.
* Ustawienia wymagane, walidacji i OCR należą do pola, a nie do układu; układ decyduje tylko o tym, co i gdzie jest pokazywane.
* Po zmianie otwórz prawdziwy dokument tego typu i sprawdź wynik. Układy dla ekranów walidacji, zatwierdzania, odrzucania i przeglądu są osobne.

#### Powiązane strony

* [Poruszanie się po Layout Builderze](navigating-the-layout-manager.md)
* [Konfigurowanie właściwości pól](configuring-field-properties.md)
* [Korzystanie z podglądu szablonu](using-the-template-preview.md)
* [Zapisywanie i stosowanie zmian](save-and-apply-changes.md)
* [Reguły wyboru układu](layout-selection-rules.md)
* [Rozwiązywanie problemów](troubleshooting.md)
