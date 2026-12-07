# Korzystanie z podglądu szablonu

Layout Builder pokazuje Twój układ na obszarze roboczym i może wyświetlić obok niego **przykładowy dokument**, na którym zbudowano układ. Przykładowy dokument to strona testowa szablonu: pozwala sprawdzić, gdzie na prawdziwej stronie znajduje się każde pole i każda grupa, zanim cokolwiek zapiszesz.

Przykłady dotyczą typu dokumentu **Faktura** i jednego z jego układów **Field Validation**. Jak dotrzeć do kreatora, opisuje [Nawigacja w Menedżerze Układów](navigating-the-layout-manager.md); w skrócie:

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.
2. Znajdź **Faktura** i wybierz **Układy** na jej karcie. Otworzy się **Layouts & Selection Rules**.
3. Wybierz **Edit** przy układzie, który chcesz sprawdzić. Aby obejrzeć układ **System**, najpierw go sklonuj — układy systemowe otwierają się tylko do odczytu.

Kreator ma trzy obszary: panel po lewej z kartami **Struktura**, **Pola** i **Elementy**, obszar roboczy pośrodku oraz panel **Właściwości** po prawej. Nagłówek pokazuje nazwę układu wraz z selektorami **Typ dokumentu** i **Typ układu**.

<figure><img src="../../../../../.gitbook/assets/layout-builder-structure-tab-pl.png" alt="Layout Builder dla układu Field Validation faktury: panel po lewej z kartami Struktura, Pola i Elementy, obszar roboczy pośrodku i panel Właściwości po prawej"><figcaption><p>Layout Builder: struktura i pola po lewej, obszar roboczy układu pośrodku, właściwości po prawej.</p></figcaption></figure>

## Obszar roboczy: Główny układ i Tabela

Nad obszarem roboczym znajdują się dwie karty:

- **Główny układ** — pola i grupy układu. Przeciągaj tu pola między grupami lub zmieniaj ich kolejność.
- **Tabela** — obszar tabeli układu, z **AI Extracted table**, **Extracted table** i **PO Tables**. Przełącznik obok nazwy karty aktywuje lub dezaktywuje ten obszar.

Zaznaczenie pola na obszarze roboczym otwiera jego ustawienia w panelu **Właściwości** po prawej.

## Pokaż przykładowy dokument

Wybierz **Dokument** na pasku kart obszaru roboczego. Przykładowy dokument otworzy się w panelu **Dokument**, który zasuwa się na kolumnę Właściwości:

- Panel pokazuje strony przykładowego dokumentu z narysowanymi na nich obszarami układu.
- **Miniatury stron** obok strony: jeden mały obraz na każdą stronę przykładowego dokumentu. Wybierz miniaturę, aby przełączyć podgląd i narysowane obszary na tę stronę.
- **Powiększ** i **pomniejsz** w nagłówku panelu powiększają lub zmniejszają stronę.
- **Zamknij** (× w nagłówku panelu) ukrywa panel i ponownie pokazuje kolumnę Właściwości.

Przykładowy dokument pozostaje dostępny podczas edycji: układaj układ na obszarze roboczym i sprawdzaj wynik na prawdziwej stronie w panelu.

### Zastąp przykładowy dokument

Wybierz **Upload** (przycisk ze strzałką w górę) w nagłówku panelu. Panel przełączy się na obszar wgrywania: upuść plik PDF na **Drag and Drop file(s) here** albo wybierz **Upload**, aby wskazać plik. DocBits odczytuje obrazy stron z wgranego pliku, więc podgląd zawsze pokazuje prawdziwy dokument.

Jako przykładu używaj typowego dokumentu konfigurowanego typu, aby to, co widzisz, odpowiadało wyglądowi dokumentów produkcyjnych. Przycisk wgrywania nie jest dostępny w układach **System** tylko do odczytu.

## Dodawanie elementów i dostosowywanie pól

- Karta **Elementy** wymienia **Grupy** układu i paletę **Form Elements** — Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes i inne. Przeciągnij element na obszar roboczy, aby go dodać.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-tab-pl.png" alt="Karta Elementy lewego panelu Layout Builder z sekcją Grupy i paletą Form Elements"><figcaption><p>Karta Elementy: grupy układu i paleta Form Elements.</p></figcaption></figure>

- Panel **Właściwości** po prawej pokazuje ustawienia zaznaczonego pola w czterech sekcjach: **Wyświetlanie**, **Zachowanie**, **Wartości i listy** oraz **Automatyzacja**. Nazwa techniczna pola jest wyświetlana nad tymi sekcjami. Dostępne opcje opisuje [Konfigurowanie właściwości pól](configuring-field-properties.md).

<figure><img src="../../../../../.gitbook/assets/s150-image-146-pl.png" alt="Layout Builder z zaznaczonym polem na obszarze roboczym i jego panelem Właściwości po prawej"><figcaption><p>Panel Właściwości zaznaczonego pola.</p></figcaption></figure>

## Zapisz zmiany

Obszar roboczy i przykładowy dokument pokazują bieżący stan układu — same niczego nie zapisują. Wybierz **Zapisz** na górnym pasku, gdy układ wygląda poprawnie; do tego czasu zmiany istnieją tylko w kreatorze. Co robi zapis i jak układ trafia do dokumentów, które go używają, opisuje [Zapisywanie i stosowanie zmian](save-and-apply-changes.md).
