# Nawigacja w Menedżerze Układów

Użyj **Menedżera układów**, aby porządkować grupy i pola, które użytkownicy widzą na dokumencie. Przykłady dotyczą typu dokumentu **Faktura**.

## Otwieranie układu faktury

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.
2. Znajdź kartę **Faktura** i wybierz pod jej nazwą **Układy**. Menedżer układów otworzy się dla tego typu dokumentu. Układ **System default** ma **View** zamiast **Edit** i otwiera się tylko do odczytu.
3. W nagłówku zobaczysz nazwę układu (zmienisz ją ikoną ołówka; układ potrzebuje nazwy, aby można go było zapisać), **Typ dokumentu** i **Typ układu**.

Link **Układy** zawsze otwiera **Layouts & Selection Rules**. Jeśli **Manage Layouts** jest wyłączone dla typu dokumentu, układy otwierają się zamiast tego w kreatorze opartym na pochodzeniu; zob. [Układy według pochodzenia](../../../../setup/document-types/origin-layouts.md). Jeśli otworzysz adres kreatora bez układu, DocBits przeniesie Cię z powrotem na listę: układ jest tworzony tylko po wybraniu **New layout**.

Wybierz inny **Typ dokumentu** lub **Typ układu**, aby przełączyć się na układ tego typu. Jeśli Twoja organizacja ma dokładnie jeden układ docelowego typu, zostanie otwarty. Jeśli ma ich kilka, DocBits prosi o wybór jednego (**Choose a layout**). Jeśli nie ma jeszcze żadnego, jesteś pytany, czy go utworzyć: **Copy default** kopiuje domyślny układ systemowy, **Create empty** zaczyna od pustego układu. Nowy układ otrzymuje nazwę od typu dokumentu i typu układu. Niezapisane zmiany są sprawdzane najpierw, zob. [Zapisywanie i stosowanie zmian](save-and-apply-changes.md).

<figure><img src="../../../../../.gitbook/assets/layout-builder-choose-layout-20261207-pl.png" alt="Okno Wybierz układ dla typu Faktura – Aprobata z listą istniejących układów i datami ich ostatniej edycji"><figcaption><p>Okno <strong>Wybierz układ</strong> (w tekście: Choose a layout) pojawia się, gdy istnieje kilka układów docelowego typu.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/layout-builder-document-types-pl.png" alt="Lista typów dokumentów z kartą Faktura i linkiem Układy"><figcaption><p>Otwórz <strong>Układy</strong> na karcie Faktura.</p></figcaption></figure>

## Praca z trzema kartami panelu

Panel po lewej stronie ma trzy karty: **Struktura**, **Pola** i **Elementy**. Menedżer układów otwiera się na karcie **Pola**.

**Struktura** pokazuje układ jako drzewo, w tej samej kolejności, w jakiej grupy i pola występują w dokumencie. Rozwiń grupę strzałką, aby zobaczyć jej pola; nazwę techniczną pola pokazuje panel **Właściwości**. Pole wyszukiwania filtruje drzewo, a zaznaczenie wiersza zaznacza ten sam element na obszarze roboczym.

<figure><img src="../../../../../.gitbook/assets/layout-builder-structure-tab-pl.png" alt="Menedżer układów z otwartą kartą Struktura: rozwinięte drzewo grup z zaznaczonym polem ID dostawcy, układ faktury na obszarze roboczym i panel Właściwości po prawej"><figcaption><p>Drzewo Struktury, obszar roboczy i panel Właściwości.</p></figcaption></figure>

**Pola** lista wszystkie pola oferowane przez typ dokumentu, pogrupowane według jego grup. Licznik obok nazwy grupy pokazuje, ile jej pól jest już umieszczonych w układzie, na przykład **4/14**. Trzy przyciski pod polem wyszukiwania to same ikony: przełączają listę między wszystkimi polami, tylko polami jeszcze nieumieszczonymi i tylko polami ukrytymi. Każdy wiersz pokazuje etykietę pola, a pod nią szarą nazwę techniczną pola (skróconą, jeśli jest długa; najedź na pole, aby zobaczyć ją w całości). Zielony znacznik po prawej oznacza pola, które są już w układzie; umieszczone pola są wyszarzone.

<figure><img src="../../../../../.gitbook/assets/layout-builder-fields-tab-pl.png" alt="Karta Pola z trzema przyciskami filtrowania pod polem wyszukiwania, rozwiniętą grupą Szczegóły faktury z licznikiem 4/14 i polami już umieszczonymi w układzie (wyszarzone, ze znacznikiem)"><figcaption><p>Filtruj pola i rozpoznawaj umieszczone pola po znaczniku.</p></figcaption></figure>

**Elementy** zawiera bloki, które przeciągasz na obszar roboczy: **Grupy** z grupami tego układu oraz **Elementy formularza**. Elementy formularza zależą od ekranu:

- Układy **Field Validation**: Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes, Button, Extracted Tables, Invoice Buttons, Vertex Panel, QR Code Fields i Sub Group.
- Układy **Approval**, **Reject** i **Review**: inna paleta z PO Tables, Quote Compare Lines, Auto Accounting, Document Approver, Second Approver, Notes i Button.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-tab-pl.png" alt="Karta Elementy z sekcją Grupy, w której wymieniono grupy tego układu, oraz sekcją Elementy formularza z dostępnymi blokami"><figcaption><p>Palety Grupy i Elementy formularza.</p></figcaption></figure>

## Umieszczanie i porządkowanie elementów

- Przeciągnij pole z karty **Pola** albo element z karty **Elementy** do grupy, w której ma się pojawić. Pola już umieszczone mają na karcie **Pola** znacznik.
- Przeciągnij pole w obrębie grupy lub między grupami, aby zmienić kolejność.
- **+** nad obszarem roboczym dodaje pustą grupę; ikona JSON obok tworzy grupę z definicji JSON.
- W nagłówku grupy możesz zmienić jej nazwę w polu **Tytuł grupy**, skopiować jej JSON, przesunąć grupę w dół lub w górę albo ją usunąć. Uchwyt po prawej stronie nagłówka przesuwa całą grupę.
- Zaznacz pole na obszarze roboczym, aby otworzyć jego właściwości po prawej. Mały pasek narzędzi pod zaznaczonym polem usuwa je z układu.

## Panel Właściwości

Panel **Właściwości** po prawej jest zawsze otwarty i podąża za zaznaczonym elementem. Jego ustawienia są podzielone na sekcje **Wyświetlanie**, **Zachowanie**, **Wartości i listy** oraz **Automatyzacja**, a dodatkowo **Borders & spacing** dla grup i separatorów poziomych oraz **Table** dla elementów tabeli; wyświetlane są tylko sekcje, które dotyczą zaznaczonego elementu. W sekcji **Wyświetlanie** znajdziesz etykietę, typ pola i **Szerokość elementu w procentach**, wybieraną z wartości 25, 33, 50, 66, 75 i 100. Poszczególne opcje opisuje strona [Konfigurowanie właściwości pól](configuring-field-properties.md).

Ustawienia walidacji, OCR i dopasowywania należą do samego pola, a nie do układu: skonfigurujesz je w osobnych [ustawieniach pól](../fields/configuring-field-properties-1.md).

## Podgląd i zapisywanie

Obszar roboczy pokazuje układ tak, jak będzie wyglądał w dokumencie. Kartami **Główny układ** i **Tabela** przełączasz się między stroną a tabelą pozycji, a **Dokument** otwiera przykładowy dokument obok obszaru roboczego. Zobacz [Korzystanie z podglądu szablonu](using-the-template-preview.md).

Na koniec wybierz **Zapisz** w nagłówku (lub naciśnij **Ctrl+S**). Sprawdzanie przed zapisem, cofanie i ponawianie, przyciski JSON, ustawienia układu oraz — dla kreatora opartego na pochodzeniu — szablony domyślne i stosowanie układu do pochodzeń opisuje strona [Zapisywanie i stosowanie zmian](save-and-apply-changes.md).
