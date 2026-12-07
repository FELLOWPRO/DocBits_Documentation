# Ogólne ustawienia dostawcy

<figure><img src="../../../.gitbook/assets/supplier_general_settings_dbdc838.png" alt="Strona Supplier General Settings ze wszystkimi sześcioma sekcjami"><figcaption><p>Strona Supplier General Settings. Od góry do dołu: General (dodatkowe pola zaproszenia, Status, Vendor ID Grouping), Upload Logo, Policy and Privacy Statement oraz Supplier Registration Reference Documents.</p></figcaption></figure>

### Przegląd

Strona **Supplier General Settings** konfiguruje wygląd i działanie portalu dostawców dla Twoich dostawców. Otwórz ją w **Settings → Supplier Settings → Supplier General Settings**. Jest dostępna dla administratorów. Zawiera sześć sekcji:

* **General** — trzy moduły kształtujące proces wdrażania dostawcy:
  * **Supplier Portal Additional Invitation Fields**: dodają dodatkowe pola do formularza rejestracji dostawcy.
  * **Status**: definiuje statusy przepływu, przez które może przejść dostawca, oraz to, kto może zatwierdzić każdy z nich.
  * **Vendor ID Grouping**: grupuje kilka identyfikatorów dostawców, tak aby były traktowane jako jeden dostawca.
* **Upload Logo** — logo firmy wyświetlane w portalu dostawców i w e-mailach z zaproszeniami.
* **Policy and Privacy Statement** — Twoja polityka i oświadczenie o prywatności dla portalu dostawców, wyświetlane jako PDF.
* **Supplier Registration Reference Documents** — dokumenty referencyjne, które dostawcy mogą przeglądać podczas rejestracji.

Sekcje mają sens dopiero po włączeniu modułu **Supplier Portal**; jak go aktywować, opisuje [Portal dostawców](../../setup/supplier-portal/README.md).

### Supplier Portal Additional Invitation Fields

Domyślnie dostawcy rejestrują się ze standardowymi polami układu dostawcy. Ta sekcja pozwala dodatkowo zażądać podczas rejestracji pól z danych podstawowych dostawcy (na przykład **VAT ID**, **Website**, **IBAN** lub **Contact Person**).

1. Włącz przełącznik **Supplier Portal Additional Invitation Fields**.
2. Na pojawiającej się liście rozwijanej **Fields** wybierz jedno lub więcej pól. Lista zawiera pola zdefiniowane dla typu danych podstawowych dostawcy; jeśli jest pusta, pola danych podstawowych dostawcy nie zostały jeszcze skonfigurowane w Twojej organizacji.
3. Wybór jest zapisywany automatycznie. Zaproszeni dostawcy widzą teraz wybrane pola w formularzu rejestracji.

### Status

Sekcja **Status** definiuje przepływ, przez który przechodzi rejestracja dostawcy. Lewy panel wymienia wszystkie statusy w kolejności; prawy panel konfiguruje wybrany status. O różnicach między stanami aktywacji, zaproszenia, rejestracji i zatwierdzenia przeczytasz w [Portal dostawców — Zrozum dostęp i status](../../setup/supplier-portal/README.md#understand-access-and-status).

* **Zmiana kolejności statusów**: przeciągnij status za uchwyt po jego lewej stronie. Nowa kolejność jest zapisywana automatycznie.
* **Wybór statusu**: kliknij status na liście, aby załadować go do panelu **Configure Status**. Statusy wbudowane są zablokowane: nie można zmienić ich nazwy ani ustawień zatwierdzania i nie można ich usunąć.
* **Status Name**: wpisz nazwę, aby utworzyć nowy status niestandardowy (gdy nic nie jest wybrane), lub zmień nazwę wybranego statusu niestandardowego.
* **Approval Status**: włącz **Mark this as a status that requires approval**, jeśli dostawca może opuścić ten status dopiero po wyraźnym zatwierdzeniu. Status ma wtedy na liście plakietkę *Approval*.
* **Who Can Approve**: gdy status wymaga zatwierdzenia, wybierz, które role mogą go zatwierdzać — **Admin User**, **Referrer** (użytkownik, który zaprosił dostawcę), **Assignee** oraz dowolną liczbę **User Groups**.
* **Save Changes** zapisuje wybrany status; **Reset** czyści formularz.
* **Usuwanie statusu niestandardowego**: kliknij ikonę kosza obok niego i potwierdź. Statusów wbudowanych nie można usunąć.

### Vendor ID Grouping

Użyj **Vendor ID Grouping**, gdy ten sam dostawca występuje w Twoim systemie pod kilkoma identyfikatorami (na przykład po fuzji lub w różnych zakładach). Wszystkie identyfikatory z jednej grupy są w portalu dostawców traktowane jako jeden dostawca.

1. W polu wejściowym wpisz identyfikatory dostawców oddzielone przecinkami (na przykład `1001, 1002`).
2. Kliknij **Create new group**. Każda grupa wymaga co najmniej dwóch identyfikatorów; w przeciwnym razie wyświetlane jest ostrzeżenie i grupa nie jest tworzona.
3. Każda grupa pojawia się jako wiersz plakietek identyfikatorów oznaczony **GROUP 1**, **GROUP 2** itd. Zmiany są zapisywane automatycznie.
4. **Edycja grupy**: kliknij jej wiersz, zmień listę rozdzieloną przecinkami, a następnie kliknij **Save** (lub **Cancel**, aby odrzucić).
5. **Usuwanie grupy**: kliknij ikonę kosza na końcu wiersza.

### Upload Logo

Logo identyfikuje Twoją firmę w portalu dostawców i w e-mailach z zaproszeniami, dzięki czemu dostawcy rozpoznają, że portal jest Twój.

1. W sekcji **Upload Logo** wybierz pole pliku i wskaż plik obrazu na swoim komputerze.
2. Podgląd obrazu jest pokazywany obok pola.
3. Wybierz **Save**, aby zastosować logo. Jeśli wybierzesz **Save** bez wskazania obrazu, DocBits poprosi najpierw o przesłanie obrazu.

Użyj obrazu z przezroczystym lub białym tłem, czytelnego w małym rozmiarze, i sprawdź wynik w portalu dostawców po zapisaniu. Strona nie podaje wymaganego rozmiaru obrazu ani pliku; jeśli logo zostanie odrzucone lub wygląda źle, spróbuj mniejszego pliku w popularnym formacie, takim jak PNG lub JPEG.

### Policy and Privacy Statement

Ta sekcja pokazuje politykę i oświadczenie o prywatności należące do Twojego portalu dostawców, aby dostawcy mogli zobaczyć, jak przetwarzane są ich dane. Dokument jest wyświetlany jako podgląd PDF. Jeśli oświadczenie nie zostało jeszcze przesłane, sekcja o tym informuje.

1. W sekcji **Policy and Privacy Statement** prześlij dokument.
2. Sprawdź wyświetlony podgląd.

Zanim prześlesz dokument, poproś dział prawny o jego sprawdzenie i aktualizuj go, gdy zmieniają się Twoje polityki.

### Supplier Registration Reference Documents

Ta sekcja zawiera dokumenty wspierające dostawców podczas rejestracji — na przykład formularz rejestracji VAT lub wzór licencji handlowej. Przesłane dokumenty są wymienione w tabeli z kolumnami **Name** i **File Type**.

* **Upload**: kliknij **Upload**, a następnie wybierz plik. Pojawi się w tabeli po zakończeniu przesyłania.
* **Preview**: kliknij ikonę oka obok nazwy dokumentu, aby otworzyć dokument w oknie podglądu.
* **Copy link**: użyj akcji kopiowania w kolumnie **Actions**, aby skopiować link do dokumentu do schowka, na przykład aby dodać go do własnych instrukcji.
* **Delete**: użyj akcji usuwania w kolumnie **Actions** i potwierdź komunikat.
