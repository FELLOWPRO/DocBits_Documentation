# Mapowanie kategorii VAT e-faktur na kody podatkowe ERP

E-faktury mogą zawierać kategorię VAT, taką jak **S**, zamiast kodu podatkowego ERP. **Mapowanie kodów podatkowych eDoc** określa zamierzoną konwersję. Jest ono odrębne od edycji kwot podatku i od reguł walidacji e-faktur.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-page-20261207-pl.png" alt="Strona Mapowanie kodów podatkowych z przyciskiem Dodaj mapowanie i pustą tabelą"><figcaption><p>Mapowanie kodów podatkowych z pustą tabelą. Wpisy dodaje się przyciskiem Dodaj mapowanie.</p></figcaption></figure>

## Zanim zaczniesz

Potrzebujesz uprawnień administratora; strona nie jest dostępna dla innych użytkowników. Zmiany dotyczą wyłącznie bieżącej organizacji. Przygotuj kraj podatkowy, kategorię VAT i stawkę podatku dla danych faktur oraz kod podatkowy ERP uzgodniony z administratorem ERP.

## Dodawanie mapowania

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Dokumenty elektroniczne → Mapowanie kodów podatkowych**. Tabela zawiera istniejące wpisy w kolumnach **Kraj podatkowy**, **Kategoria VAT faktury elektronicznej**, **Stawka podatku (%)**, **Kod podatkowy ERP**, **Podorganizacje** i **Aktywny**. Pusta tabela pokazuje tylko wiersz nagłówka.
2. Wybierz **Dodaj mapowanie**. Otwiera się okno **Dodaj mapowanie kodu podatkowego**.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-form-20261207-pl.png" alt="Okno Dodaj mapowanie kodu podatkowego przed zapisaniem jakiegokolwiek wpisu"><figcaption><p>Formularz przed zapisaniem jakiegokolwiek wpisu.</p></figcaption></figure>

3. Wpisz **Kraj podatkowy** jako dwuliterowy kod ISO, na przykład `DE`. Pole jest wymagane.
4. Wybierz **Kategoria VAT faktury elektronicznej** (domyślnie **S — Standard rate**). Lista jest stała i zawiera dziesięć kategorii poniżej. Mają one różne znaczenie; nie zamieniaj ich, aby ominąć błąd.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-category-20261207-pl.png" alt="Lista dziesięciu kategorii VAT e-faktury otwarta w oknie Dodaj mapowanie kodu podatkowego"><figcaption><p>Stała lista kategorii VAT.</p></figcaption></figure>

5. Opcjonalnie wpisz **Stawka podatku (%)**. Pozostaw puste, aby dopasować dowolną stawkę tej kategorii.
6. Wpisz **Kod podatkowy ERP**. Pozostaw puste, aby jawnie zezwolić na eksport surowej kategorii bez zmian; używaj tego tylko wtedy, gdy system docelowy akceptuje kategorię. Takie wpisy mają pomarańczową etykietę **allowed unmapped**.
7. Opcjonalnie wybierz jedną pozycję w polu **Podorganizacje** (wybór pojedynczy). Pozostaw puste, aby zastosować mapowanie do całej organizacji. Dla kilku podorganizacji utwórz osobny wpis dla każdej.
8. Wybierz **Dodać**. Nowe wpisy są zawsze aktywne; kolumna **Aktywny** służy tylko do wyświetlania (zielony znacznik).
9. Przetestuj reprezentatywną e-fakturę z kontrolowanym celem eksportu oraz sprawdź także brakujące mapowanie, aby zweryfikować ścieżkę błędu.

| Kod | Znaczenie |
|---|---|
| S | Stawka podstawowa |
| AA | Stawka obniżona |
| Z | Stawka zerowa |
| E | Zwolnione z podatku |
| AE | Odwrotne obciążenie VAT |
| K | Zwolnione wewnątrzwspólnotowo |
| G | Eksport poza UE |
| O | Poza zakresem podatku |
| L | Wyspy Kanaryjskie (IGIC) |
| M | Ceuta/Melilla (IPSI) |

Nazwy kategorii są wyświetlane po angielsku we wszystkich językach interfejsu.

Na przykład niemiecka faktura z kategorią `S` i stawką `19` wymaga kodu ERP skonfigurowanego dla tego przypadku. Rzeczywisty kod pobierz z konfiguracji swojego ERP; kod demonstracyjny nie jest domyślną wartością produkcyjną.

## Zasady wprowadzania

* Kraj podatkowy musi składać się dokładnie z dwóch liter.
* Kod podatkowy ERP może mieć najwyżej 50 znaków i nie może zawierać podkreślenia (`_`).
* Dla tej samej kombinacji kraju, kategorii, stawki i podorganizacji może istnieć tylko jeden aktywny wpis. W przeciwnym razie DocBits odrzuca wpis z komunikatem „An active mapping with this key already exists".

## Który wpis jest używany

Gdy do pozycji faktury pasuje kilka wpisów, wygrywa najbardziej szczegółowy: wpis dla podorganizacji ma pierwszeństwo przed wpisem dla całej organizacji, a wpis z dokładną stawką podatku ma pierwszeństwo przed wpisem tylko dla kategorii. Jeśli dwa wpisy są równie szczegółowe, dopasowanie jest niejednoznaczne i eksport zatrzymuje się z błędem, dlatego unikaj nakładających się wpisów.

## Co dzieje się podczas eksportu

Przed eksportem DocBits zastępuje surowe kategorie VAT (takie jak `S` lub `Z`) w polach kodów podatkowych i w kolumnach podatkowych tabel zmapowanym kodem podatkowym ERP. Jeśli dla kategorii nie ma wpisu, eksport zatrzymuje się z błędem, zamiast wysłać do ERP nieprawidłowy kod podatkowy. Wpis z pustym kodem ERP przepuszcza surową kategorię. Zmiany dotyczą wyłącznie późniejszych eksportów; wcześniejsze eksporty nie są zmieniane.

## Zmiana lub usunięcie mapowania

Wpisów nie można edytować. Aby coś zmienić, usuń wpis czerwoną ikoną kosza w ostatniej kolumnie (potwierdź okno dialogowe) i dodaj go ponownie. Usunięcie jest trwałe i dotyczy tylko przyszłych eksportów.

## Rozwiązywanie błędu

W przypadku błędu brakującego mapowania porównaj kraj, kategorię, stawkę i podorganizację z faktury z Twoimi wpisami. Sprawdź odpowiedź integracji, zanim ponowisz eksport przy niepewnym wyniku w systemie docelowym.

Zobacz [Walidacja e-faktur](validation-rules/README.md) oraz [Eksport](../export/README.md).
