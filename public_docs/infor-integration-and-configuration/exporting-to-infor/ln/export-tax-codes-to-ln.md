# Eksportuj Kody Podatkowe do LN

## **Przegląd:**

\
Ten przewodnik przeprowadzi Cię przez proces konfiguracji, aby mieć pewność, że kody podatkowe są poprawnie eksportowane z DocBits do LN.

## **Pojedyncze Kody Podatkowe**

### **Krok 1: Ustaw Listę Wartości**

1.  Przejdź do **Ustawienia → Przetwarzanie dokumentów → Lista wartości**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-en.png" alt="Value lists in DocBits; organization-specific list names are hidden."><figcaption><p>Listy wartości w DocBits; nazwy list specyficzne dla organizacji są ukryte.</p></figcaption></figure>
2.  Kliknij **Nowy**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-pl.png" alt="Przycisk Nowy nad istniejącymi listami wartości"><figcaption><p>Kliknij Nowy, aby utworzyć listę krajów lub kodów podatkowych.</p></figcaption></figure>
3.  Utwórz listę o nazwie `Tax_Country` i kliknij **Zapisz**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-pl.png" alt="Okno tworzenia listy z nazwą Tax_Country" width="375"><figcaption><p>Wpisz Tax_Country i kliknij Zapisz. Do tej listy dodasz kody krajów z LN.</p></figcaption></figure>
4.  Utwórz trzy dodatkowe listy:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-pl.png" alt="Nowa lista wartości o nazwie Tax_Code_Full"><figcaption><p>Na liście Tax_Code_Full umieść kody dla podstawowej stawki podatku.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-pl.png" alt="Nowa lista wartości o nazwie Tax_Code_Reduced"><figcaption><p>Na liście Tax_Code_Reduced umieść kody dla obniżonej stawki podatku.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-pl.png" alt="Nowa lista wartości o nazwie Tax_Code_Free"><figcaption><p>Na liście Tax_Code_Free umieść kody zwolnienia z podatku.</p></figcaption></figure></div>
5.  Kliknij na jedną z nowo utworzonych list, aby ją otworzyć. Następnie naciśnij przycisk **Add Row**, aby dodać nowy wiersz.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Wprowadź wartości z **LN** i kliknij **Zapisz**.

    * Jeśli masz wiele wartości, kliknij **Add Row** ponownie dla każdej dodatkowej wartości.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-pl.png" alt="Kod kraju DE wpisany w polu wartości"><figcaption><p>Wpisz kod zgodny z danymi w LN. W tym przykładzie DE oznacza Niemcy.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-pl.png" alt="Formularz nowej wartości: podorganizacja, synonimy i tłumaczenia. Nie wpisano ani nie zapisano wartości; wybór języka dotyczy tłumaczenia wartości."><figcaption><p>Formularz nowej wartości: podorganizacja, synonimy i tłumaczenia. Nie wpisano ani nie zapisano wartości; wybór języka dotyczy tłumaczenia wartości.</p></figcaption></figure></div>

    * Kody podatkowe w LN znajdziesz w menu **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Krok 2: Dodaj Pola w DocBits**

1.  Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Typy dokumentów: wybierz pola dla odpowiedniego typu. Żadne przełączniki nie zostały zmienione.</p></figcaption></figure>
2.  Otwórz kartę **Pola** dla typu dokumentu, do którego chcesz dodać pola.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-pl.png" alt="Karta Pola dla typu dokumentu Faktura"><figcaption><p>Otwórz kartę Pola, aby dodać pola kraju i kodu podatkowego.</p></figcaption></figure>
3.  W grupie **Tax Rates & Amounts** utwórz sześć nowych pól w następujący sposób:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-pl.png" alt="Lista pól typu dokumentu z wyszukiwarką nad tabelą"><figcaption><p>Przed dodaniem pola wyszukaj je po nazwie, aby sprawdzić, czy już istnieje.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>List of Values</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207.png" alt="Document field details dialog for tax_country, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207.png" alt="Document field details dialog for tax_country_2, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207.png" alt="Document field details dialog for tax_country_3, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207.png" alt="Document field details dialog for tax_code_without_country, a Dropdown using the Tax_Code_Full list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207.png" alt="Document field details dialog for tax_code_without_country_2, a Dropdown using the Tax_Code_Reduced list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Po zapisaniu każdego pola kliknij **Save Settings**, aby zastosować zmiany.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Krok 3: Edytuj Układ**

1.  Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Typy dokumentów: wybierz pola dla odpowiedniego typu. Żadne przełączniki nie zostały zmienione.</p></figcaption></figure>
2.  Otwórz kartę **Układy** dla typu dokumentu, który chcesz edytować.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-pl.png" alt="Karta Układy dla typu dokumentu Faktura"><figcaption><p>Otwórz kartę Układy, aby określić położenie pól podatkowych na ekranie walidacji.</p></figcaption></figure>
3.  Wybierz odpowiednie **Document Origin**, dla którego chcesz zastosować Kody Podatkowe

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Przewiń w dół do sekcji **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. Rozwiń menu rozwijane **Form Elements**.
6.  W sekcji **Tax Details** użyj narzędzia **Horizontal Separator Tool**. Przeciągnij je i upuść między podsekcjami w sekcji podatkowej, aby wyraźnie je oddzielić i zmniejszyć zamieszanie.

    <figure><img src="../../../.gitbook/assets/TaxCodes_22 (1).png" alt="Layout Builder with the Horizontal Separator form element being dragged between the Tax Details sub-sections"><figcaption></figcaption></figure>
7. Rozwiń menu rozwijane **Form Fields**.
8.  Wyszukaj **Tax Country** i przeciągnij pole do jego odpowiedniego obszaru.

    <figure><img src="../../../.gitbook/assets/TaxCodes_23 (2).png" alt="Layout Builder with the Tax Country, Tax Country Reduced and Tax Country Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
9.  Wyszukaj **Tax Code** i przeciągnij pole do jego odpowiedniego obszaru.

    <figure><img src="../../../.gitbook/assets/TaxCodes_24 (1).png" alt="Layout Builder with the Tax Code, Tax Code Reduced and Tax Code Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
10. Zapisz szablon.

    <figure><img src="../../../.gitbook/assets/TaxCodes_25.png" alt="Layout Builder with Tax Country and Tax Code fields placed in each section and the Save button highlighted"><figcaption></figcaption></figure>

### Krok 4: Zweryfikuj, czy Wszystko Działa

Po przesłaniu nowego dokumentu do DocBits z wybranymi poprawnymi ustawieniami dokumentu, powinieneś teraz móc wybrać kody podatkowe, które dodałeś do list w Kroku 1.

<figure><img src="../../../.gitbook/assets/TaxCodes_31.png" alt="Field Validation screen with the Tax Code dropdown open, showing the values 510 and 800"><figcaption></figcaption></figure>

## Wielokrotny Kod Podatkowy

### **Krok 1: Ustaw Listę Wartości**

1.  Przejdź do **Ustawienia → Przetwarzanie dokumentów → Lista wartości**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-en.png" alt="Value lists in DocBits; organization-specific list names are hidden."><figcaption><p>Listy wartości w DocBits; nazwy list specyficzne dla organizacji są ukryte.</p></figcaption></figure>
2.  Kliknij **Nowy**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-pl.png" alt="Przycisk Nowy nad istniejącymi listami wartości"><figcaption><p>Kliknij Nowy, aby utworzyć listę krajów lub kodów podatkowych.</p></figcaption></figure>
3.  Utwórz listę o nazwie `Tax_Country` i kliknij **Zapisz**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-pl.png" alt="Okno tworzenia listy z nazwą Tax_Country" width="375"><figcaption><p>Wpisz Tax_Country i kliknij Zapisz. Do tej listy dodasz kody krajów z LN.</p></figcaption></figure>
4.  Utwórz trzy dodatkowe listy:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-pl.png" alt="Nowa lista wartości o nazwie Tax_Code_Full"><figcaption><p>Na liście Tax_Code_Full umieść kody dla podstawowej stawki podatku.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-pl.png" alt="Nowa lista wartości o nazwie Tax_Code_Reduced"><figcaption><p>Na liście Tax_Code_Reduced umieść kody dla obniżonej stawki podatku.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-pl.png" alt="Nowa lista wartości o nazwie Tax_Code_Free"><figcaption><p>Na liście Tax_Code_Free umieść kody zwolnienia z podatku.</p></figcaption></figure></div>
5.  Kliknij na jedną z nowo utworzonych list, aby ją otworzyć. Następnie naciśnij przycisk **Add Row**, aby dodać nowy wiersz.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Wprowadź wartości z **LN** i kliknij **Zapisz**.

    * Jeśli masz wiele wartości, kliknij **Add Row** ponownie dla każdej dodatkowej wartości.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-pl.png" alt="Kod kraju DE wpisany w polu wartości"><figcaption><p>Wpisz kod zgodny z danymi w LN. W tym przykładzie DE oznacza Niemcy.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-pl.png" alt="Formularz nowej wartości: podorganizacja, synonimy i tłumaczenia. Nie wpisano ani nie zapisano wartości; wybór języka dotyczy tłumaczenia wartości."><figcaption><p>Formularz nowej wartości: podorganizacja, synonimy i tłumaczenia. Nie wpisano ani nie zapisano wartości; wybór języka dotyczy tłumaczenia wartości.</p></figcaption></figure></div>

    * Kody podatkowe w LN znajdziesz w menu **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Krok 2: Dodaj Pola w DocBits**

1.  Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Typy dokumentów: wybierz pola dla odpowiedniego typu. Żadne przełączniki nie zostały zmienione.</p></figcaption></figure>
2.  Otwórz kartę **Pola** dla typu dokumentu, do którego chcesz dodać pola.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-pl.png" alt="Karta Pola dla typu dokumentu Faktura"><figcaption><p>Otwórz kartę Pola, aby dodać pola kraju i kodu podatkowego.</p></figcaption></figure>
3.  W grupie **Tax Rates & Amounts** utwórz sześć nowych pól w następujący sposób:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-pl.png" alt="Lista pól typu dokumentu z wyszukiwarką nad tabelą"><figcaption><p>Przed dodaniem pola wyszukaj je po nazwie, aby sprawdzić, czy już istnieje.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>Value</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207.png" alt="Document field details dialog for tax_country, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207.png" alt="Document field details dialog for tax_country_2, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207.png" alt="Document field details dialog for tax_country_3, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207.png" alt="Document field details dialog for tax_code_without_country, a Dropdown using the Tax_Code_Full list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207.png" alt="Document field details dialog for tax_code_without_country_2, a Dropdown using the Tax_Code_Reduced list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Po zapisaniu każdego pola kliknij **Save Settings**, aby zastosować zmiany.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Krok 3: Edytuj Układ**

1.  Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Typy dokumentów: wybierz pola dla odpowiedniego typu. Żadne przełączniki nie zostały zmienione.</p></figcaption></figure>
2.  Otwórz kartę **Układy** dla typu dokumentu, który chcesz edytować.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-pl.png" alt="Karta Układy dla typu dokumentu Faktura"><figcaption><p>Otwórz kartę Układy, aby określić położenie pól podatkowych na ekranie walidacji.</p></figcaption></figure>
3.  Wybierz odpowiednie **Document Origin**, dla którego chcesz zastosować Kody Podatkowe

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Przewiń w dół do sekcji **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. Rozwiń menu rozwijane **Form Elements**.
6.  W sekcji Tax Details użyj narzędzia **Sub Group**. Przeciągnij je i upuść obok istniejącego pola

    <figure><img src="../../../.gitbook/assets/TaxCodesMulti_1.png" alt="Layout Builder with the Sub Group form element being dragged into the Tax Details group"><figcaption></figcaption></figure>
7.  Aby nazwać swoją podgrupę, kliknij na podgrupę i wprowadź pożądaną nazwę w polu **Label**.

    <div><figure><img src="../../../.gitbook/assets/TaxCodesMulti_2.png" alt="Layout Builder showing an empty Sub Group inside the Tax Details group"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodesMulti_3.png" alt="Layout Builder properties panel with the Label field of the sub group highlighted"><figcaption></figcaption></figure></div>
8.  Przeciągnij i upuść pola, które odpowiadają tej grupie, do pola **Sub Group**.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_4.png" alt="Layout Builder with the tax fields being dragged into the sub group named RATE 1"><figcaption></figcaption></figure>
9. Rozwiń menu rozwijane **Fields**.
10. Wyszukaj **Tax** i przeciągnij odpowiednie pola, takie jak **Tax Country** i **Tax Code**, do odpowiedniej podgrupy.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_5.png" alt="Layout Builder with the Tax Country and Tax Code fields being dragged into the RATE 1 sub group"><figcaption></figcaption></figure>
11. Powtórz kroki od 5 do 10 2 razy, aby osiągnąć następujący stan:

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_6.png" alt="Layout Builder with the RATE 1, REDUCED RATE and FREE RATE sub groups, each with tax country and tax code fields"><figcaption></figcaption></figure>
12. Zapisz szablon.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_7.png" alt="Layout Builder with the three tax rate sub groups complete and the Save button highlighted"><figcaption></figcaption></figure>

### Krok 4: Zweryfikuj, czy Wszystko Działa i wynikające zmiany

Po przesłaniu nowego dokumentu do DocBits z wybranymi poprawnymi ustawieniami dokumentu, będziesz mógł wybrać kody podatkowe, które dodałeś w Kroku 1, i dodać wiele kodów podatkowych skonfigurowanych w Kroku 3.

* Dokument będzie zaczynał się od trzech odrębnych sekcji: jednej dla pełnych kwot podatku, jednej dla obniżonych kwot podatku i jednej dla zwolnionych kwot podatku.
* Kliknięcie przycisku plus w sekcji utworzy duplikat, umożliwiając wiele zgłoszeń przy wybranej stawce podatkowej.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_8.png" alt="Field Validation screen with the VAT &amp; Amounts rate sections and the plus button to duplicate RATE 1 highlighted"><figcaption></figcaption></figure>

* Sekcje można usunąć, klikając przycisk usuwania.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_9.png" alt="Field Validation screen with a duplicated RATE 2 section and its minus button highlighted for removal"><figcaption></figcaption></figure>

* Całkowite kwoty zostaną obliczone jako suma wszystkich sekcji
* Walidacja całkowitej kwoty zostanie zmodyfikowana na podstawie wszystkich sekcji podatkowych
* Skrypty dla nowych sekcji można zastosować dopiero po dodaniu pól do widoku.

### Uwaga dla LN:

W **LN** pozycja USt zostanie wypełniona na podstawie numeru pozycji z listy rozwijanej Tax Code/Tax Country. Tylko numer pozycji zostanie wysłany do eksportu.

<figure><img src="../../../.gitbook/assets/TaxCodesLN_2.png" alt="LN Cost Lines by External Invoice table showing one cost line with ledger account and amount"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/TaxCodesLN_3.png" alt="LN Tax Lines by External Invoice table showing tax line 1 with country DEU, tax code 500 and tax amounts"><figcaption></figcaption></figure>

#### **Mapowanie Eksportu**

Aby powiązać linię podatkową z linią kosztów:

1. Dodaj `TaxLine` do listy **InvoiceCostFields**.
2. Dodaj następujący wpis, zgodnie z poniższym przykładem:\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt="Export mapping configuration with TaxLine added to InvoiceCostFields and the entry ICF_TaxLine=TF_position highlighted"><figcaption></figcaption></figure>

**Powiązane instrukcje** · [Integracja z Infor LN](README.md) · [Eksport do Infor](../README.md)
