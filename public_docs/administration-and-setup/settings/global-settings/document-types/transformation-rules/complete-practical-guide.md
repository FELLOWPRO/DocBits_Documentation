# Zasady transformacji: przykłady praktyczne

Ta strona uzupełnia [Zasady transformacji](README.md). Przegląd wyjaśnia, czym są reguły, jak je tworzyć i kiedy się uruchamiają. Tutaj znajdziesz krok po kroku, co każda transformacja robi z konkretną wartością, jakie kontrprzykłady przetestować i gdzie wynik może zaskoczyć. Dziewięć krótkich filmów prowadzi przez te same tematy w edytorze.

**Podgląd to tylko pierwsza kontrola.** Nie dowodzi, że dokument został poprawnie zapisany, że zamówienie zakupu zostało dopasowane ani że ERP otrzymał eksport. Zawsze testuj także zapisany wynik, z wartością pasującą, niepasującą, pustą i już przetworzoną.

## Bezpieczne testowanie reguły

1. Określ potrzebny wynik, pole docelowe i format, którego oczekuje system docelowy.
2. Zbuduj regułę w podglądzie na żywo i sprawdź każdą wartość pośrednią.
3. Zapisz regułę, otwórz ją ponownie i sprawdź źródło, cel, warunki i kroki.
4. Testuj na kopii dokumentu lub na typie dokumentu, który nie jest używany produkcyjnie. Zapisz dokument, wczytaj go ponownie i porównaj zapisaną wartość z wyświetlaną. W przypadku tabel sprawdź też liczbę wierszy i kolumny.
5. Zapisz ponownie. Wartości nie mogą się dalej zmieniać, a wiersze nie mogą się mnożyć.
6. Jeśli proces od tego zależy, osobno zweryfikuj dopasowanie PO i odbiór w ERP. Log transformacji nie dowodzi żadnego z nich.

**Run only once per document** liczy regułę jako zastosowaną dopiero po jej faktycznym wykonaniu; przebieg, w którym warunek nie jest spełniony, jej nie zużywa. Testuj zarówno źródło, jak i potok, ponieważ jednorazowe wykonanie nie chroni przed błędnym źródłem ani błędnym krokiem.

<figure><img src="../../../../../.gitbook/assets/transformation-document-persisted-pl-20261028.png" alt="Dokument po zapisaniu: pierwotna wartość pozostaje w polu źródłowym, a przekształcona wartość INV-4711 jest zapisana w polu wyjściowym"><figcaption><p>Po zapisaniu i ponownym wczytaniu pole źródłowe zachowuje pierwotną wartość, a pole wyjściowe zawiera przekształconą wartość.</p></figcaption></figure>

## Przykłady i kontrprzykłady dla poszczególnych kroków

Poniższe dane wejściowe i wyniki zweryfikowano testem po stronie serwera w edytorze reguł. Taki test nie zmienia zapisanych dokumentów.

### Change case, Trim i Sanitise

| Krok | Dane wejściowe | Wynik | Uwaga |
| --- | --- | --- | --- |
| Change case: UPPERCASE | `inv-4711` | `INV-4711` | Dane wejściowe już zapisane wielkimi literami pozostają bez zmian. |
| Change case: lowercase | `INFO@BEISPIEL.DE` | `info@beispiel.de` | |
| Change case: Title Case | `acme gmbh` | `Acme Gmbh` | Skróty i nazwy własne zmieniają się bardziej, niż można się spodziewać. |
| Change case: Capitalise first | `aCME GMBH` | `Acme gmbh` | Pozostałe litery są zamieniane na małe. |
| Trim, obie strony | `··4711··` | `4711` | Spacje wewnątrz wartości pozostają: `47 11` pozostaje `47 11`. |
| Trim, lewa strona, znak `0` | `004711` | `4711` | Znaki tworzą zbiór, a nie prefiks: `000` staje się puste. |
| Sanitise: zachowaj litery i cyfry | `DE 123.456.789` | `DE123456789` | Interpunkcja może mieć znaczenie; usuwaj ją tylko wtedy, gdy oczekuje tego system docelowy. |
| Sanitise: zachowaj litery | `DE-123` | `DE` | |
| Sanitise: zachowaj cyfry | `DE-123` | `123` | |
| Sanitise: zachowaj litery, cyfry i spacje | `ACME GmbH!` | `ACME GmbH` | |
| Sanitise: usuń podane znaki | `ab-12/3.` | `ab123` | Dane wejściowe to klasa znaków; umieść myślnik na końcu klasy, aby pozostał dosłowny, na przykład `.-`. |

`·` oznacza jedną spację. W DocBits wpisuj prawdziwe spacje.

Film: Czyszczenie tekstu

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-02-text-cleaning-preview-admin/v1/pl.mp4" %}
Change case, Trim i Sanitise z przykładami praktycznymi i kontrprzykładami.
{% endembed %}

### Pad, Truncate, Prefix i Suffix

| Krok | Dane wejściowe | Wynik | Uwaga |
| --- | --- | --- | --- |
| Pad: długość 10, `0`, z lewej | `4711` | `0000004711` | |
| Pad: długość 10, `0`, z lewej | `12345678901` | `12345678901` | Dopełnianie nigdy nie skraca wartości. |
| Pad: długość 6, `_`, z prawej | `ABC` | `ABC___` | |
| Truncate: 10 | `ABCDEFGHIJKL` | `ABCDEFGHIJ` | Usunięta część przepada; różne referencje mogą stać się identyczne. |
| Affix: dodaj prefiks `INV-` | `4711` | `INV-4711` | |
| Affix: dodaj prefiks `INV-` | `INV-4711` | `INV-4711` | Dokładny prefiks, który już występuje, nie jest dodawany dwukrotnie. |
| Affix: dodaj sufiks `-DE` | `4711` | `4711-DE` | |
| Affix: usuń prefiks `Art.-Nr. ` | `Art.-Nr. 4711` | `4711` | Dopasowanie rozróżnia wielkość liter: `ART.-NR. 4711` pozostaje bez zmian. |
| Affix: usuń prefiks `Art.-Nr. ` | `Art.-Nr. Art.-Nr. 4711` | `Art.-Nr. 4711` | W jednym uruchomieniu usuwane jest jedno wystąpienie, więc powtarzane zapisy mogą dalej skracać wartość. Przetestuj drugie uruchomienie. |
| Affix: usuń sufiks ` EUR` | `123 EUR` | `123` | Działa tylko na pasującym końcu: `123 EUR netto` pozostaje bez zmian. |

Film: Pad, Truncate, Prefix i Suffix

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-03-numbers-and-affixes-preview-admin/v1/pl.mp4" %}
Pad, Truncate, Prefix i Suffix z przykładami praktycznymi i kontrprzykładami.
{% endembed %}

### Take a slice, Extract i Find & replace

Te trzy kroki muszą czytać z **innego pola** niż to, do którego zapisują. Edytor wymaga oddzielnego źródła, a **Run only once per document** nie znosi tego wymogu.

| Krok | Dane wejściowe | Wynik | Uwaga |
| --- | --- | --- | --- |
| Take a slice: start 0, długość 4 | `2026-10-28` | `2026` | Liczenie zaczyna się od 0; wartość krótsza niż fragment pozostaje bez zmian. |
| Take a slice: start 3, koniec 7 | `DE-4711-X` | `4711` | Pozycja końcowa jest wyłączona. |
| Take a slice: start -4 | `INV-4711` | `4711` | Pozycje ujemne liczy się od końca. |
| Extract: wzorzec `PO[- ]?(\d+)`, grupa 1 | `Order PO-45001234` | `45001234` | Grupa 0 zwraca całe dopasowanie. |
| Extract: ten sam wzorzec | `Invoice 4711` | puste | Brak dopasowania daje pustą wartość; używane jest tylko pierwsze dopasowanie. |
| Find & replace: `\s+` na jedną spację | `ACME····GmbH` | `ACME·GmbH` | Brak dopasowania pozostawia dane wejściowe bez zmian. |
| Find & replace: `-` na `/`, liczba 1 | `AB-CD-EF` | `AB/CD-EF` | Liczba 0 zastępuje każde dopasowanie. |

Film: Podciągi i wzorce

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-04-substrings-and-patterns-preview-admin/v1/pl.mp4" %}
Cut, Extract i Replace z przykładami praktycznymi i kontrprzykładami.
{% endembed %}

### Mapowanie wartości (dla każdego wiersza tabeli)

| Przypadek | Dane wejściowe | Wynik | Uwaga |
| --- | --- | --- | --- |
| `STK → PCE`, ignoruj wielkość liter | `stk` | `PCE` | |
| `STK → PCE` | `PCE` | `PCE` | Wartość już znormalizowana pozostaje bez zmian. |
| `STK → PCE`, bez wartości zastępczej | `BOX` | `BOX` | Przy pustej wartości dla braku dopasowania dane wejściowe są zachowywane. |
| `STK → PCE`, wartość zastępcza `C62` | `BOX` | `C62` | Wartość zastępcza nadpisuje każdą wartość bez pary. |
| Usuń prefiks, zachowaj znaki alfanumeryczne, UPPERCASE | `Art.-Nr. ab-12/3` | `AB123` | Używaj tylko wtedy, gdy Twoje zamówienia zakupu mają dokładnie taką postać. |

Spacje nie są przycinane automatycznie; w razie potrzeby najpierw dodaj **Trim**. Pary takie jak `A → B` i `B → C` mogą zamienić `A` w `C` w dwóch uruchomieniach. Przetestuj ponownie każdy kod wyjściowy jako dane wejściowe.

Film: Mapowanie wartości

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-05-value-mapping-preview-admin/v1/pl.mp4" %}
Mapowanie wartości i reguły dla każdego wiersza tabeli.
{% endembed %}

### Reformat date i Format number

| Krok | Dane wejściowe | Wynik | Uwaga |
| --- | --- | --- | --- |
| Reformat date: `%d.%m.%Y` | `2026-10-28` | `28.10.2026` | Dane wejściowe muszą mieć zapisaną postać `YYYY-MM-DD`. |
| Reformat date: `%d.%m.%Y` | tekst bez daty | bez zmian | Nieczytelny tekst pozostaje bez zmian. |
| Format number: `de_DE`, 2 miejsca po przecinku | `1234.5` | `1234,50` | Bez separatora tysięcy; to formatowanie, a nie konwersja. |
| Format number: `en_US`, 2 miejsca po przecinku | `1234.5` | `1234.50` | |

W polu daty zapisana wartość może pozostać w formacie ISO, podczas gdy zmienia się format wyświetlania. Weryfikuj osobno wartość zapisaną i wyświetlaną.

Film: Daty i liczby

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-06-dates-and-numbers-preview-admin/v1/pl.mp4" %}
Poprawne formatowanie dat i liczb.
{% endembed %}

### Copy from another field, Fix value i Clear

| Krok | Dane wejściowe | Wynik | Uwaga |
| --- | --- | --- | --- |
| Read from another field, Trim, UPPERCASE | `··po-4711··` | `PO-4711` | Źródło pozostaje bez zmian: to kopia z przetworzeniem, a nie przeniesienie. |
| Fix value `EUR` | `USD` | `EUR` | Nadpisuje istniejącą wartość i nie jest przeliczeniem waluty. Ogranicz je warunkiem. |
| Fix value `EUR` | puste | `EUR` | |
| Clear | `Altwert` | puste | Opróżnia wartość; pole i dokument pozostają. |

Aby wypełniać tylko puste cele, dodaj warunek **target is empty** i użyj **Fix value**. Osobny krok „default” nie istnieje w menu kroków edytora.

Film: Kopiowanie pól, wartości stałe, Clear

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-07-field-copy-and-defaults-preview-admin/v1/pl.mp4" %}
Przenoszenie pól, wartości stałe, Clear i wartości domyślne.
{% endembed %}

### Odtwarzanie wierszy tabeli

**Clear all rows** usuwa wiersze wybranej tabeli; **Add a row** dodaje wiersz przed pierwszym lub po ostatnim wierszu, używając dla każdej kolumny wartości stałej lub pola nagłówka. To nie jest automatyczne sumowanie istniejących pozycji.

* Kolejność ma znaczenie. **Clear all rows**, a potem **Add a row** daje nowy wiersz. Odwrotna kolejność usuwa dopiero co dodany wiersz.
* Bez poprzedzającego **Clear all rows** każdy zapis dołącza kolejny wiersz.
* Odtwarzanie pozycji może zmienić tożsamość wierszy i usunąć istniejące przypisanie zamówienia zakupu. Dla faktury celowo dopasowywanej do sumy potrzebujesz dodatkowo odpowiedniej [reguły dopasowywania zamówień zakupu](../more-settings/purchase-order/purchase-order-matching-rules.md).
* Reguła kolumny uruchamia się po regułach tabeli, więc porządkuje także nowo dodane wiersze.
* Po drugim zapisie ponownie sprawdź liczbę wierszy, wartości kolumn i status dopasowania.

Film: Odtwarzanie wierszy tabeli

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-08-table-rows-preview-admin/v1/pl.mp4" %}
Odtwarzanie wierszy tabeli za pomocą Clear all rows i Add a row.
{% endembed %}

### Routing, kolejność, dane główne i powtórzenia

**Routing** zapisuje podorganizację dokumentu, jako stały wybór albo zmapowany z wartości źródłowej. Nie nadaje uprawnień użytkownikom i nie podejmuje decyzji o zatwierdzeniu. Używaj tylko istniejących podorganizacji i testuj przypadek przeciwny.

Zakresy uruchamiają się w kolejności: pole nagłówka, routing, wiersze tabeli, kolumna tabeli. Oczyszczoną wartość nagłówka może więc odczytać już reguła routingu. **Also run after master data lookup** dodaje przebieg przed PO matching, aby reguła mogła użyć wartości uzupełnionych z danych głównych; nie przenosi tam pozostałych przebiegów. Razem z **Run only once per document** reguła czeka na ten przebieg podczas pierwszej ekstrakcji. Sprawdź log wykonania pod kątem warunku, wyniku i fazy oraz wczytaj dokument ponownie, aby potwierdzić zapisany efekt.

<figure><img src="../../../../../.gitbook/assets/transformation-routing-phases-pl-20261028.png" alt="Opcje reguły Run only once per document i Also run after master data lookup w edytorze reguł transformacji"><figcaption><p>Opcje jednorazowego wykonania i dodatkowego przebiegu po wyszukiwaniu danych głównych (niezapisany podgląd).</p></figcaption></figure>

Film: Routing i wykonanie

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-09-routing-and-execution-preview-admin/v1/pl.mp4" %}
Routing, kolejność, dane główne i powtórzenia.
{% endembed %}

### Podstawy i zakresy

Film: Podstawy, zakresy i bezpieczne testy

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-01-foundations-preview-admin/v1/pl.mp4" %}
Wybierz zakres, skonfiguruj źródło i cel oraz zweryfikuj wynik.
{% endembed %}

## Ograniczenia

Reguły transformacji nie uruchamiają ponownie OCR, nie przeliczają matematycznie jednostek ani walut, nie agregują dowolnych pozycji tabeli i nie kończą księgowania w ERP. Routing jest ograniczony do podorganizacji. Podgląd, zapisana wartość, dopasowanie PO i odbiór w ERP to osobne kontrole.

## Dokument szkoleniowy

{% file src="../../../../../.gitbook/assets/transformation-training-invoice-pl-20261028.pdf" %}
Pobierz fakturę szkoleniową
{% endfile %}

Fikcyjna faktura zawiera dwie pozycje, różne zapisy jednostek i odwołanie do zamówienia zakupu w wolnym tekście. Użyj jej, aby wypróbować powyższe przykłady.
