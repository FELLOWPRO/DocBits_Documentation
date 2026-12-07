# Edytor układu

Użyj Layout Builder do rozmieszczania pól i elementów sterujących, które użytkownicy widzą podczas walidacji lub zatwierdzania dokumentu. Układ należy do jednego typu dokumentu i jednego typu układu (Field Validation, Approval, Reject lub Review), więc przed zapisaniem sprawdź te wartości u góry strony. To, jaki układ otrzyma dokument, rozstrzygają [reguły wyboru](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md); dopiero gdy **Manage Layouts** jest wyłączone dla typu dokumentu, decyduje pochodzenie dokumentu, zobacz [Układy według źródła](origin-layouts.md).

{% embed url="https://youtu.be/-m45XGiIeig" %}
DocBits Layout Builder Tutorial: Create Custom Document Layouts for Faster, Cleaner Validation
{% endembed %}

## Otwórz układ

1. Otwórz **Settings → Document Processing → Document Types**.
2. Znajdź typ dokumentu i wybierz **Layouts** na jego karcie. Otwiera to **Layouts & Selection Rules**, czyli listę układów. W przypadku podtypu dokumentu otwórz układy z poziomu podtypu.
3. Wybierz **Edit** przy układzie albo **New layout**, aby zacząć nowy. Układ **System default** otwiera się tylko do odczytu (**View**).
4. Sprawdź nagłówek. Pokazuje nazwę układu z ołówkiem do jej zmiany, a następnie **Document Type** (na przykład **Invoice**) i **Layout type** (na przykład **Field Validation**). Każdy selektor otwiera listę; wybranie innej pozycji wczytuje układ tego typu albo proponuje jego utworzenie. Gdy **Manage Layouts** jest wyłączone, lewy selektor to **origin** zamiast nazwy układu, zobacz [Układy według źródła](origin-layouts.md). Jeśli Layout Builder jest niedostępny, administrator może musieć włączyć ten moduł dla Twojej organizacji.

<figure><img src="../../../.gitbook/assets/layout-builder-overview.png" alt="Layout Builder dla faktury w DocBits: selektory w nagłówku, karty Structure, Fields i Elements, obszar układu oraz panel Properties po prawej"><figcaption><p>Layout Builder: nagłówek, listy elementów po lewej, obszar układu pośrodku i panel Properties po prawej.</p></figcaption></figure>

## Praca z nagłówkiem

* **Document Type** i **Layout type** przełączają między układami. Jeśli docelowy typ ma kilka Twoich układów, wybierasz jeden; jeśli nie ma żadnego, możesz użyć **Copy default** lub **Create empty**.
* Obok **Save** DocBits pokazuje **Unsaved changes** albo informację, kiedy układ był ostatnio zapisany. **Save** jest wyszarzone, dopóki nic się nie zmieniło; **Ctrl+S** (**Cmd+S** na Macu) również zapisuje. Przed zapisem DocBits sprawdza układ i wymienia problemy, takie jak brak nazwy, dwukrotnie użyte pole lub pusta grupa.
* Przyciski z ikonami obok **Save**: **Undo** i **Redo**, **Edit JSON** (**View JSON** w układzie tylko do odczytu), **Copy JSON** i **Layout settings**. **Auto generate template** pojawia się w układach Field Validation i zastępuje rozmieszczenie, więc sprawdź wynik przed zapisem. **Edit JSON** służy do zaawansowanej konfiguracji i powinien być używany tylko wtedy, gdy rozumiesz format szablonu.
* Gdy **Manage Layouts** jest wyłączone, widoczne są także **Apply Default layout to Origins** i **Use default template**. Zastępują one układy, więc najpierw sprawdź wybrany typ dokumentu i układ.
* Jeśli opuścisz stronę z niezapisanymi zmianami, DocBits zapyta **Discard changes?**.

Wszystkie akcje nagłówka opisuje [Zapisywanie i stosowanie zmian](../../settings/global-settings/document-types/layout-manager/save-and-apply-changes.md).

## Znajdź elementy: Structure, Fields, Elements

Po lewej stronie są trzy karty:

| Karta | Zastosowanie |
| --- | --- |
| **Structure** | Widok układu w formie drzewa. Grupy i ich pola są wymienione w kolejności występowania w obszarze układu, z liczbą pól umieszczonych i dostępnych. |
| **Fields** | Wszystkie pola skonfigurowane dla typu dokumentu, pogrupowane według grupy pól i domyślnie zwinięte. Filtr przełącza między polami **All**, **Unused** i **Hidden**, a techniczna nazwa pola jest pokazana szarym kolorem obok etykiety pola. |
| **Elements** | Elementy prezentacji i interakcji, takie jak Text, Label, Check Box, separatory, tabele, przyciski i podgrupy. Układy Approval, Reject i Review mają własny zestaw, na przykład Document Approver, Second Approver i Notes. |

<figure><img src="../../../.gitbook/assets/layout-builder-structure.png" alt="Karta Structure w Layout Builder z rozwiniętymi grupami Invoice details, Payment details, Purchase Order i Delivery Details wraz z ich polami"><figcaption><p>Karta Structure pokazuje zbudowany układ jako drzewo grup i pól.</p></figcaption></figure>

Wybierz element, aby go dodać, albo przeciągnij go do obszaru układu. Tytuł grupy mówi osobie walidującej dokument, co należy do danej sekcji. Pola dokumentu wielokrotnego użytku utwórz lub zmień ich nazwy najpierw w sekcji [Typy dokumentów](README.md).

## Praca w obszarze układu

* **Main layout** pokazuje układ samego dokumentu. **Table** pokazuje układ tabeli używany dla pozycji.
* **Document** otwiera lub zamyka przykładowy dokument obok obszaru układu, dzięki czemu możesz porównać układ z rzeczywistym dokumentem.
* Grupy są rysowane jako karty; pola wewnątrz grupy można rozmieścić w wierszach i nadać im różne szerokości.

## Zmiana właściwości elementu

Wybierz element lub grupę w obszarze układu. **Properties** po prawej jest zawsze widoczne i podzielone na sekcje:

* **Display** – etykieta, nazwa pola, położenie etykiety i szerokość elementu.
* **Behaviour** – tylko do odczytu, ukrycie i indeks Tab.
* **Values & lists** – wartości oferowane dla elementu.
* **Automation** – reguły, które wypełniają lub zmieniają element.
* **Borders & spacing** – obramowania grupy i odstęp wokół poziomego separatora.
* **Table** – ustawienia elementów tabeli.

Dla szerokości wybierz jedną z gotowych wartości (25, 33, 50, 66, 75 lub 100 procent) zamiast wpisywać wartość; sprawdź wynik w obszarze układu. To, które sekcje i opcje są widoczne, zależy od wybranego elementu. Więcej informacji znajdziesz w artykule [Konfigurowanie właściwości pól](../../settings/global-settings/document-types/layout-manager/configuring-field-properties.md).

## Tłumaczenie etykiet przycisków

Przyciski, takie jak **Save Rules**, **Auto Accounting**, **PO Match**, **Export**, **Export Without Validation** i **Reject**, pobierają etykietę z klucza tłumaczenia. Podgląd pokazuje etykietę w języku osoby, która otwiera układ. Jeśli klucz nie ma tekstu w tym języku, DocBits pokazuje etykietę zapisaną w układzie.

* Pojedynczy przycisk ma pole **Translation Key** w **Properties**.
* **Invoice Buttons** grupuje kilka przycisków. Ustaw klucz dla pojedynczego przycisku podrzędnego albo ustaw jeden klucz dla każdego przycisku podrzędnego na liście w panelu grupy.

Układy zbudowane przed tą zmianą zachowują swoje etykiety: DocBits uzupełnia w nich domyślny klucz każdego typu przycisku. Układy zapisane z kluczem zachowują ten klucz, także po ponownym wczytaniu.

## Save and go back to Dashboard

Przycisk typu **Save and go back to Dashboard** zapisuje wartości dokumentu tak jak **Save**, a następnie otwiera Dashboard. Ten typ sprawdza się w układach, w których osoba sprawdzająca pracuje kolejno z kolejką dokumentów.

* Dodaj element przycisku w obszarze układu i wybierz typ w jego **Properties**.
* Jeśli zapis się nie powiedzie, przycisk pozostaje na ekranie walidacji i nie otwiera Dashboard, więc problem można najpierw poprawić.
* Etykieta jest ustalana jak etykieta każdego innego przycisku; zobacz *Tłumaczenie etykiet przycisków* powyżej.

## Sprawdzanie i zapisywanie

Rozmieść grupy i pola, sprawdź układ w obszarze układu i użyj **Save** w nagłówku, gdy wynik jest prawidłowy. Zapisany układ obowiązuje dla każdego dokumentu, który przypisują mu reguły wyboru, także dla dokumentów przetworzonych wcześniej, gdy tylko zostaną ponownie otwarte. Informacje o układach specyficznych dla pochodzenia znajdziesz w artykule [Układy według źródła](origin-layouts.md).
