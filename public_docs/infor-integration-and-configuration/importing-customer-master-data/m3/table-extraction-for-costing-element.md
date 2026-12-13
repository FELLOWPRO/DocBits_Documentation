# Import elementów kosztowych M3 na potrzeby ekstrakcji tabel

Jeśli DocBits po otwarciu dokumentu zgłasza komunikat **„Costing elements are not properly configured”**, poproś administratora o sprawdzenie zarówno zaimportowanych danych elementów kosztowych, jak i ustawienia ekstrakcji tabel. Ten przewodnik pokazuje, gdzie przygotować dane i gdzie je sprawdzić w DocBits.

## 1. Przygotowanie eksportu z M3

1. W swoim środowisku M3 otwórz **PPS280** i wybierz wiersze elementów kosztowych potrzebne w Twojej organizacji. Menu i dostępne wiersze zależą od Twojego tenanta M3 i uprawnień.
2. Jeśli ekran M3 oferuje **Tools → Export to Excel**, wyeksportuj wybrane wiersze lub wszystkie wymagane wiersze. Przed eksportem sprawdź zakres: pokazane niżej historyczne okno ma maksymalną liczbę wierszy.
3. Zachowaj oryginalny eksport. Pracuj na kopii, aby móc sprawdzić każdą zmapowaną kolumnę względem jej źródła w M3.

<figure><img src="../../../.gitbook/assets/image (431).png" alt="Historyczny przykład M3 PPS280 z otwartym menu Tools do eksportu do Excela"><figcaption><p>Historyczny przykład z M3: znajdź akcję eksportu we własnym tenancie.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (432).png" alt="Historyczne okno eksportu do Excela w M3 z opcjami wybranych wierszy, wszystkich wierszy i formatu danych"><figcaption><p>Historyczny przykład z M3: wybierz wiersze i format świadomie.</p></figcaption></figure>

## 2. Przygotowanie pliku CSV dla DocBits

Przed zapisaniem jako CSV zmapuj eksport na poniższe nazwy kolumn. Znaczenie każdej kolumny źródłowej sprawdź u administratora M3; położenie liter kolumn w eksporcie do Excela nie jest stabilnym interfejsem.

| Kolumna DocBits | Wartość do sprawdzenia w eksporcie z M3 |
| --- | --- |
| `costing_element` | Kod elementu kosztowego |
| `description` | Czytelna nazwa elementu |
| `charge_operator` | Operator opłaty |
| `charge_type` | Typ opłaty |
| `distribution_method` | Metoda rozdziału |
| `distribution_type` | Typ rozdziału |
| `charge_sequence_number` | Numer kolejny, jeśli podaje go Twoja konfiguracja |

Usuń z kopii CSV niepowiązane kolumny. Przed importem sprawdź kilka wierszy, w tym znaki specjalne i puste wartości. Poniższy zrzut ekranu to **starszy przykład arkusza M3**, a nie szablon importu DocBits.

<figure><img src="../../../.gitbook/assets/image (106).png" alt="Historyczny arkusz M3 z kodami elementów kosztowych, nazwami i dodatkowymi kolumnami źródłowymi przed mapowaniem"><figcaption><p>Używaj arkusza tylko do identyfikacji danych źródłowych; kolumny mapuj według znaczenia.</p></figcaption></figure>

## 3. Import w DocBits

1. Otwórz **Settings → Document Processing → Lookup Master Data**.
2. W grupie **Imported** wybierz przycisk **plus**. Otworzy się okno **Upload CSV**.
3. Wpisz `costing_element` w polu **Data Type** i wybierz plik CSV w polu **File**.
4. Ustaw **Delimiter** na separator użyty w Twoim pliku. Bieżące okno może początkowo pokazywać `;`; nie zakładaj, że plik używa przecinka.
5. Przed przesłaniem omów z administratorem opcje **On Conflict**, **Replace All** i **Auto Generate Id**. Mogą one zmienić istniejące zaimportowane dane. **Cancel** zamyka okno bez importu; **Upload** rozpoczyna import po sprawdzeniu pliku CSV i opcji.
6. Po imporcie otwórz nowy wpis w grupie **Imported** i sprawdź, czy widoczne są oczekiwane kody elementów kosztowych i opisy.

<figure><img src="../../../.gitbook/assets/dbdc160-lookup-master-data-en.png" alt="Bieżący ekran Lookup Master Data w DocBits (wersja angielska) z grupą Imported i jej przyciskiem plus"><figcaption><p><em>Ilustracja · angielski</em> — Przycisk plus przy grupie Imported otwiera okno przesyłania CSV.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc160-upload-csv-en.png" alt="Bieżące okno Upload CSV (wersja angielska) z polami Data Type, File, Delimiter, On Conflict, Replace All i Auto Generate Id"><figcaption><p><em>Ilustracja · angielski</em> — Dopasuj separator do swojego pliku i przed przesłaniem sprawdź opcje zastępowania.</p></figcaption></figure>

## 4. Sprawdzenie ustawienia ekstrakcji

Otwórz **Settings → Document Processing → Classification and Extraction → Extraction** i znajdź **Table extraction for costing element**. Sprawdź, czy ustawienie jest skonfigurowane dla testowanego typu dokumentu. Następnie ponownie otwórz odpowiedni dokument i potwierdź, że pierwotny błąd konfiguracji zniknął. Jeśli nadal występuje, przekaż administratorowi typ dokumentu, kod elementu kosztowego i dokładny tekst błędu.

<figure><img src="../../../.gitbook/assets/table-extraction-costing-element-20261207.png" alt="Bieżący ekran Classification and Extraction w DocBits, sekcja Extraction, z ustawieniem Table extraction for costing element"><figcaption><p>Ustawienie znajduje się w sekcji Extraction w Classification and Extraction.</p></figcaption></figure>

Zrzuty ekranu z Sandboxa z oknami Lookup Master Data i Upload CSV pokazują bieżące elementy sterujące w syntetycznej organizacji **DocBits Documentation Test A**. Podczas przygotowywania tego przewodnika nie przesłano żadnego eksportu M3 ani pliku CSV, dlatego wynik importu należy sprawdzić we własnym środowisku.

**Powiązane instrukcje** · [M3](README.md) · [Mapowania pól](../field-mappings.md)
