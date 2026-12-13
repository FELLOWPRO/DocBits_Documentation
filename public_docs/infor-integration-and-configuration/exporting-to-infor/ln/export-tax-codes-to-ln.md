# Eksportuj Kody Podatkowe do LN

## **Przegląd:**

\
Ten przewodnik przeprowadzi Cię przez proces konfiguracji, aby upewnić się, że kody podatkowe są poprawnie eksportowane z DocBits do LN.

## **Pojedyncze Kody Podatkowe**

### **Krok 1: Ustaw Listę Wartości**

1.  Przejdź do **Ustawienia** -> **Przetwarzanie dokumentów** -> **Wyszukaj dane główne** -> **Lista wartości**.

    ![Otwarte menu Ustawienia z grupą Przetwarzanie Dokumentów i pozycją Lista Wartości](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FsOvkQi6jHPOqhlU2lCRO%252FTaxCodes_1.png%3Falt%3Dmedia%26token%3Dbf6cb4a5-9d82-40d0-8222-68788d44bf16\&width=768\&dpr=4\&quality=100\&sign=5145579e\&sv=2)
2.  Kliknij **Nowy**.

    ![Strona Lista Wartości z istniejącymi listami i przyciskiem Nowy](../../../.gitbook/assets/taxcodes-2-20261207-pl.png)
3.  Utwórz listę o nazwie `Tax_Country` i kliknij **Zapisz**.

    ![Okno Utwórz nową listę z nazwą Tax_Country](../../../.gitbook/assets/taxcodes-3-20261207-pl.png)
4.  Utwórz trzy dodatkowe listy:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-pl.png" alt="Okno Utwórz nową listę z nazwą Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-pl.png" alt="Okno Utwórz nową listę z nazwą Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-pl.png" alt="Okno Utwórz nową listę z nazwą Tax_Code_Free"><figcaption></figcaption></figure></div>
5.  Kliknij na jedną z nowo utworzonych list, aby ją otworzyć. Następnie naciśnij przycisk **Dodaj wiersz**, aby dodać nowy wiersz.

    ![Strona Lista Wartości z przyciskiem Dodaj Wiersz pod otwartą listą](../../../.gitbook/assets/taxcode-4-20261207-pl.png)
6.  Wprowadź odpowiednie wartości z **LN** i naciśnij **Zapisz**, aby zapisać zmiany.

    * Przy wielu kodach dodaj i zapisz jeden wiersz na każdą wartość na odpowiedniej liście.

    <div><img src="../../../.gitbook/assets/taxcodes-5-20261207-pl.png" alt="Panel Utwórz wartości z wartością DE w polu Wartość"> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-pl.png" alt="Formularz nowej wartości: podorganizacja, synonimy i tłumaczenia. Nie wpisano ani nie zapisano wartości; wybór języka dotyczy tłumaczenia wartości."><figcaption><p>Formularz nowej wartości: podorganizacja, synonimy i tłumaczenia. Nie wpisano ani nie zapisano wartości; wybór języka dotyczy tłumaczenia wartości.</p></figcaption></figure></div>

    * **UWAGA:** Możesz znaleźć Kody Podatkowe w LN pod: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    ![Infor LN, sesja Kody Podatkowe według Kraju dla Austrii z kolumnami Kod Podatkowy i Rodzaj Podatku](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FdHRIH3zefU9umtuT7ziz%252FTaxCodes_LN.png%3Falt%3Dmedia%26token%3Debe5f21a-575f-492d-9797-01f4e706203f\&width=768\&dpr=4\&quality=100\&sign=ed632294\&sv=2)

### **Krok 2: Dodaj Pola w DocBits**

1.  Przejdź do **Ustawienia** -> **Przetwarzanie dokumentów** -> **Typy dokumentów**.

    ![Otwarte menu Ustawienia Globalne z pozycją Typy Dokumentów](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FJFsiV4Pzbj8vIhqJfDaJ%252FTaxCodes_6.png%3Falt%3Dmedia%26token%3D203ddd31-195e-4cc3-87f7-d1b12fc3013c\&width=768\&dpr=4\&quality=100\&sign=a64ef7b9\&sv=2)
2.  Wybierz menu **Pola** odpowiadające Typowi Dokumentu, w którym chcesz dodać pola.

    ![Strona Typy Dokumentów z menu Pola pod każdym typem dokumentu](../../../.gitbook/assets/taxcodes-7-20261207-pl.png)
3.  W grupie **Stawki i kwoty podatku** utwórz sześć nowych pól w następujący sposób:

    ![Karta Pola z grupą Stawki i kwoty podatku oraz przyciskiem Utwórz pole](../../../.gitbook/assets/taxcodes-8-20261207-pl.png)

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Nazwa</strong></td><td><strong>Tytuł</strong></td><td><strong>Typ Pola</strong></td><td><strong>Lista Wartości</strong></td></tr><tr><td><code>tax_country</code></td><td>Kraj podatku</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Kraj podatku obniżony</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Kraj podatku zwolniony</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Kod podatkowy</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Kod podatkowy obniżony</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Kod podatkowy zwolniony</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-pl.png" alt="Okno Szczegóły pola dokumentu dla tax_country z typem Dropdown i listą Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-pl.png" alt="Okno Szczegóły pola dokumentu dla tax_country_2 z tytułem Kraj podatku obniżony"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-pl.png" alt="Okno Szczegóły pola dokumentu dla tax_country_3 z tytułem Kraj podatku zwolniony"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-pl.png" alt="Okno Szczegóły pola dokumentu dla tax_code_without_country z listą Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-pl.png" alt="Okno Szczegóły pola dokumentu dla tax_code_without_country_2 z listą Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15.png" alt="Okno Szczegóły pola dokumentu dla tax_code_without_country_3 z listą Tax_Code_Free"><figcaption></figcaption></figure></div>

4.  Po zapisaniu każdego pola, kliknij na **Zapisz ustawienia**, aby zastosować zmiany.

    ![Karta Pola z przyciskiem Zapisz ustawienia nad listą pól](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FGFJtph4tpOZIWglbHxrf%252FTaxCodes_20.png%3Falt%3Dmedia%26token%3Db2f950b0-5198-4b6c-ae28-aa1cdf2dad57\&width=768\&dpr=4\&quality=100\&sign=bf4f16b7\&sv=2)

### **Krok 3: Edytuj Układ**

1.  Przejdź do **Ustawienia** -> **Przetwarzanie dokumentów** -> **Typy dokumentów**.

    ![Otwarte menu Ustawienia Globalne z pozycją Typy Dokumentów](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FJFsiV4Pzbj8vIhqJfDaJ%252FTaxCodes_6.png%3Falt%3Dmedia%26token%3D203ddd31-195e-4cc3-87f7-d1b12fc3013c\&width=768\&dpr=4\&quality=100\&sign=a64ef7b9\&sv=2)
2.  Otwórz menu **Układy** dla Typu Dokumentu, który chcesz edytować.

    ![Strona Typy Dokumentów z odnośnikiem Układy pod każdym typem dokumentu](../../../.gitbook/assets/taxcodes-19-20261207-pl.png)
3.  Wybierz odpowiedni **Pochodzenie Dokumentu**, dla którego chcesz zastosować Kody Podatkowe.

    ![Layout Builder z wyborem pochodzenia dokumentu i paskiem narzędzi szablonu](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FbkrJ56Qw3WawokWz2gnb%252FTaxCodes_26.png%3Falt%3Dmedia%26token%3Dc588a68a-6a33-4128-9f56-9912b544f85b\&width=768\&dpr=4\&quality=100\&sign=4a4bc036\&sv=2)
4.  Przewiń w dół do sekcji **Tax Details**.

    ![Layout Builder z grupą Szczegóły Podatku i jej polami w drzewie elementów](../../../.gitbook/assets/taxcodes-21-20261207-pl.png)
5. Rozwiń menu rozwijane **Elementy Formularza**.
6.  W sekcji **Tax Details** użyj narzędzia **Horizontal Separator**. Przeciągnij i upuść je między podsekcjami w sekcji podatkowej, aby wyraźnie je oddzielić i zredukować zamieszanie.

    ![Layout Builder z rozwiniętym menu Elementy Formularza](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FBrsp5xo81Rf6a9kwkR28%252FTaxCodes_22.png%3Falt%3Dmedia%26token%3D72786399-6f8b-485e-a787-c8d71333fe32\&width=768\&dpr=4\&quality=100\&sign=3c7d4cea\&sv=2)
7. Rozwiń menu rozwijane **Pola Formularza**.
8.  Wyszukaj **Tax Country** i przeciągnij pole do odpowiedniego obszaru.

    ![Layout Builder z polem Tax Country przeciągniętym do obszaru Szczegóły Podatku](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FUgaHNnPiXIEqbDMowdI4%252FTaxCodes_23.png%3Falt%3Dmedia%26token%3D6786a41c-cb53-485a-87e3-e9f9f12d4933\&width=768\&dpr=4\&quality=100\&sign=c6640ca2\&sv=2)
9.  Wyszukaj **Tax Code** i przeciągnij pole do jego odpowiedniego obszaru.

    ![Layout Builder z polem Tax Code umieszczonym pod Tax Country](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FCYpdEBqyN3Je081u19dF%252FTaxCodes_24.png%3Falt%3Dmedia%26token%3Dc1c5c1e1-9820-4927-b67d-e6dcfa8e094a\&width=768\&dpr=4\&quality=100\&sign=79372792\&sv=2)
10. Zapisz szablon.

    ![Layout Builder z zapisanym szablonem i oboma polami podatkowymi w grupie Szczegóły Podatku](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FnopUJhMG5tm2PAD4tLc5%252FTaxCodes_25.png%3Falt%3Dmedia%26token%3Dfbb05319-79f8-4a95-ad2c-1698dbbb597d\&width=768\&dpr=4\&quality=100\&sign=8a441477\&sv=2)

### Krok 4: Zweryfikuj, że Wszystko Działa

Po przesłaniu nowego dokumentu do DocBits z wybranymi odpowiednimi ustawieniami dokumentu, powinieneś teraz być w stanie wybrać kody podatkowe, które dodałeś do list w Kroku 1.

![Widok walidacji pól faktury z wypełnionymi listami Tax Country i Tax Code](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FZs4N9eOyzwWLTYXkl63Z%252FTaxCodes_31.png%3Falt%3Dmedia%26token%3Db4379547-2624-423c-b239-d5b2cc649616\&width=768\&dpr=4\&quality=100\&sign=f7bb9465\&sv=2)

## Wielokrotny Kod Podatkowy

### **Krok 1: Ustaw Listę Wartości**

1.  Przejdź do **Ustawienia** -> **Przetwarzanie dokumentów** -> **Wyszukaj dane główne** -> **Lista wartości**.

    ![Otwarte menu Ustawienia z grupą Przetwarzanie Dokumentów i pozycją Lista Wartości](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FsOvkQi6jHPOqhlU2lCRO%252FTaxCodes_1.png%3Falt%3Dmedia%26token%3Dbf6cb4a5-9d82-40d0-8222-68788d44bf16\&width=768\&dpr=4\&quality=100\&sign=5145579e\&sv=2)
2.  Kliknij **Nowy**.

    ![Strona Lista Wartości z istniejącymi listami i przyciskiem Nowy](../../../.gitbook/assets/taxcodes-2-20261207-pl.png)
3.  Utwórz listę o nazwie `Tax_Country` i kliknij **Zapisz**.

    ![Okno Utwórz nową listę z nazwą Tax_Country](../../../.gitbook/assets/taxcodes-3-20261207-pl.png)
4.  Utwórz trzy dodatkowe listy:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-pl.png" alt="Okno Utwórz nową listę z nazwą Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-pl.png" alt="Okno Utwórz nową listę z nazwą Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-pl.png" alt="Okno Utwórz nową listę z nazwą Tax_Code_Free"><figcaption></figcaption></figure></div>
5.  Kliknij na jedną z nowo utworzonych list, aby ją otworzyć. Następnie naciśnij przycisk **Dodaj wiersz**, aby dodać nowy wiersz.

    ![Strona Lista Wartości z przyciskiem Dodaj Wiersz pod otwartą listą](../../../.gitbook/assets/taxcode-4-20261207-pl.png)
6.  Wprowadź odpowiednie wartości z **LN** i naciśnij **Zapisz**, aby zapisać zmiany.

    * Przy wielu kodach dodaj i zapisz jeden wiersz na każdą wartość na odpowiedniej liście.

    <div><img src="../../../.gitbook/assets/taxcodes-5-20261207-pl.png" alt="Panel Utwórz wartości z wartością DE w polu Wartość"> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-pl.png" alt="Formularz nowej wartości: podorganizacja, synonimy i tłumaczenia. Nie wpisano ani nie zapisano wartości; wybór języka dotyczy tłumaczenia wartości."><figcaption><p>Formularz nowej wartości: podorganizacja, synonimy i tłumaczenia. Nie wpisano ani nie zapisano wartości; wybór języka dotyczy tłumaczenia wartości.</p></figcaption></figure></div>

    * **UWAGA:** Możesz znaleźć Kody Podatkowe w LN pod: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    ![Infor LN, sesja Kody Podatkowe według Kraju dla Austrii z kolumnami Kod Podatkowy i Rodzaj Podatku](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FdHRIH3zefU9umtuT7ziz%252FTaxCodes_LN.png%3Falt%3Dmedia%26token%3Debe5f21a-575f-492d-9797-01f4e706203f\&width=768\&dpr=4\&quality=100\&sign=ed632294\&sv=2)

### **Krok 2: Dodaj Pola w DocBits**

1.  Przejdź do **Ustawienia** -> **Przetwarzanie dokumentów** -> **Typy dokumentów**.

    ![Otwarte menu Ustawienia Globalne z pozycją Typy Dokumentów](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FJFsiV4Pzbj8vIhqJfDaJ%252FTaxCodes_6.png%3Falt%3Dmedia%26token%3D203ddd31-195e-4cc3-87f7-d1b12fc3013c\&width=768\&dpr=4\&quality=100\&sign=a64ef7b9\&sv=2)
2.  Wybierz menu **Pola** odpowiadające Typowi Dokumentu, w którym chcesz dodać pola.

    ![Strona Typy Dokumentów z menu Pola pod każdym typem dokumentu](../../../.gitbook/assets/taxcodes-7-20261207-pl.png)
3.  W grupie **Stawki i kwoty podatku** utwórz sześć nowych pól w następujący sposób:

    ![Karta Pola z grupą Stawki i kwoty podatku oraz przyciskiem Utwórz pole](../../../.gitbook/assets/taxcodes-8-20261207-pl.png)

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Nazwa</strong></td><td><strong>Tytuł</strong></td><td><strong>Typ Pola</strong></td><td><strong>Lista Wartości</strong></td></tr><tr><td><code>tax_country</code></td><td>Kraj podatku</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Kraj podatku obniżony</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Kraj podatku zwolniony</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Kod podatkowy</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Kod podatkowy obniżony</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Kod podatkowy zwolniony</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-pl.png" alt="Okno Szczegóły pola dokumentu dla tax_country z typem Dropdown i listą Tax_Country"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-pl.png" alt="Okno Szczegóły pola dokumentu dla tax_country_2 z tytułem Kraj podatku obniżony"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-pl.png" alt="Okno Szczegóły pola dokumentu dla tax_country_3 z tytułem Kraj podatku zwolniony"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-pl.png" alt="Okno Szczegóły pola dokumentu dla tax_code_without_country z listą Tax_Code_Full"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-pl.png" alt="Okno Szczegóły pola dokumentu dla tax_code_without_country_2 z listą Tax_Code_Reduced"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15.png" alt="Okno Szczegóły pola dokumentu dla tax_code_without_country_3 z listą Tax_Code_Free"><figcaption></figcaption></figure></div>

4.  Po zapisaniu każdego pola, kliknij na **Zapisz ustawienia**, aby zastosować zmiany.

    ![Karta Pola z przyciskiem Zapisz ustawienia nad listą pól](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FGFJtph4tpOZIWglbHxrf%252FTaxCodes_20.png%3Falt%3Dmedia%26token%3Db2f950b0-5198-4b6c-ae28-aa1cdf2dad57\&width=768\&dpr=4\&quality=100\&sign=bf4f16b7\&sv=2)

### **Krok 3: Edytuj Układ**

1.  Przejdź do **Ustawienia** -> **Przetwarzanie dokumentów** -> **Typy dokumentów**.

    ![Otwarte menu Ustawienia Globalne z pozycją Typy Dokumentów](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FJFsiV4Pzbj8vIhqJfDaJ%252FTaxCodes_6.png%3Falt%3Dmedia%26token%3D203ddd31-195e-4cc3-87f7-d1b12fc3013c\&width=768\&dpr=4\&quality=100\&sign=a64ef7b9\&sv=2)
2.  Otwórz menu **Układy** dla Typu Dokumentu, który chcesz edytować.

    ![Strona Typy Dokumentów z odnośnikiem Układy pod każdym typem dokumentu](../../../.gitbook/assets/taxcodes-19-20261207-pl.png)
3.  Wybierz odpowiedni **Pochodzenie Dokumentu**, dla którego chcesz zastosować Kody Podatkowe.

    ![Layout Builder z wyborem pochodzenia dokumentu i paskiem narzędzi szablonu](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FbkrJ56Qw3WawokWz2gnb%252FTaxCodes_26.png%3Falt%3Dmedia%26token%3Dc588a68a-6a33-4128-9f56-9912b544f85b\&width=768\&dpr=4\&quality=100\&sign=4a4bc036\&sv=2)
4.  Przewiń w dół do sekcji **Tax Details**.

    ![Layout Builder z grupą Szczegóły Podatku i jej polami w drzewie elementów](../../../.gitbook/assets/taxcodes-21-20261207-pl.png)
5. Rozwiń menu rozwijane **Elementy Formularza**.
6.  W sekcji Tax Details użyj narzędzia **Sub Group**. Przeciągnij i upuść je obok istniejącego pola.

    ![Layout Builder z narzędziem Podgrupa w menu Elementy Formularza](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FbV9kR81GqllW9sClfE4o%252FTaxCodesMulti_1.png%3Falt%3Dmedia%26token%3D901d57c5-5a4f-4d2a-a82f-1630a8dadc1c\&width=768\&dpr=4\&quality=100\&sign=1cbd476f\&sv=2)
7.  Aby nazwać swoją subgrupę, kliknij na subgrupę i wprowadź pożądaną nazwę w polu **Label**.

    <div><img src="https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FGZMoEWIEx1AGTV8XENRb%252FTaxCodesMulti_2.png%3Falt%3Dmedia%26token%3D546d1055-4f4c-4ea1-9834-52f538d506d6&#x26;width=768&#x26;dpr=4&#x26;quality=100&#x26;sign=3a874aed&#x26;sv=2" alt="Layout Builder z nową pustą podgrupą obok istniejącego pola"> <figure><img src="../../../.gitbook/assets/TaxCodesMulti_3.png" alt="Panel właściwości z polem Etykieta nowej podgrupy"><figcaption></figcaption></figure></div>
8.  Przeciągnij i upuść pola, które odpowiadają tej grupie, do pola **Sub Group**.

    ![Layout Builder z polami podatkowymi przeniesionymi do nowej podgrupy](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FhN7BvWWdS2yXCJN5WQyM%252FTaxCodeMulti_4.png%3Falt%3Dmedia%26token%3D5c7b668b-a24e-488e-a89d-348ab9f20b48\&width=768\&dpr=4\&quality=100\&sign=41300825\&sv=2)
9. Rozwiń menu rozwijane **Fields**.
10. Wyszukaj **Tax** i przeciągnij odpowiednie pola, takie jak **Tax Country** i **Tax Code**, do odpowiedniej subgrupy.

    ![Layout Builder z Tax Country i Tax Code w podgrupie](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252Ff1i9nvAjHZ2iElDkaD0L%252FTaxCodeMulti_5.png%3Falt%3Dmedia%26token%3D072cf596-0c91-42aa-8053-c5f3434fe8ed\&width=768\&dpr=4\&quality=100\&sign=ff055219\&sv=2)
11. Powtórz kroki 5 do 10 2 razy, aby osiągnąć następujący stan:

    ![Layout Builder z trzema podgrupami podatku dla stawki pełnej, obniżonej i zwolnionej](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252F7StBFYZdEU8XQN58eO7d%252FTaxCodeMulti_6.png%3Falt%3Dmedia%26token%3D00c529aa-534f-4c98-b84a-cc8d6f6ed34f\&width=768\&dpr=4\&quality=100\&sign=5b8f49db\&sv=2)
12. Zapisz szablon.

    ![Layout Builder z zapisanym szablonem wielu kodów podatkowych](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252Fjhpi4S4uuglZn3S6SU7l%252FTaxCodeMulti_7.png%3Falt%3Dmedia%26token%3D70b00e37-bda9-4337-921a-0f54f9ad0167\&width=768\&dpr=4\&quality=100\&sign=82c81283\&sv=2)

### Krok 4: Zweryfikuj, że Wszystko Działa i wynikające zmiany

Po przesłaniu nowego dokumentu do DocBits z wybranymi odpowiednimi ustawieniami dokumentu, będziesz mógł wybrać kody podatkowe, które dodałeś w Kroku 1 i dodać wiele kodów podatkowych skonfigurowanych w Kroku 3.

* Dokument będzie zaczynał się od trzech odrębnych sekcji: jednej dla pełnych kwot podatkowych, jednej dla kwot podatkowych obniżonych i jednej dla kwot podatkowych zwolnionych.
* Kliknięcie przycisku plus w sekcji utworzy duplikat, umożliwiając wiele zgłoszeń przy wybranej stawce podatkowej.

![Widok walidacji z trzema osobnymi sekcjami podatku oraz przyciskami dodawania i usuwania](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FFtHUVmkPlVFR2iL65fvM%252FTaxCodeMulti_8.png%3Falt%3Dmedia%26token%3D05dc796e-f0a6-4f9d-ba1c-12fcd4428dfe\&width=768\&dpr=4\&quality=100\&sign=f8405568\&sv=2)

* Sekcje można usunąć, klikając przycisk usunięcia.

![Widok walidacji z sekcją podatku powieloną przyciskiem plus](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FA8g22I76nvN1BN8DooAm%252FTaxCodeMulti_9.png%3Falt%3Dmedia%26token%3Df176fe91-d69b-4bc2-ad27-de1338c66b33\&width=768\&dpr=4\&quality=100\&sign=216696a1\&sv=2)

* Całkowite kwoty będą obliczane jako suma wszystkich sekcji
* Walidacja całkowitej kwoty zostanie zmodyfikowana na podstawie wszystkich sekcji podatkowych
* Skrypty dla nowych sekcji mogą być stosowane tylko po dodaniu pól do widoku.

### Uwaga dla LN:

W **LN** pozycja USt będzie wypełniana na podstawie numeru pozycji z rozwijanej listy Kodu Podatkowego/Kraju Podatkowego. Tylko numer pozycji zostanie wysłany do eksportu.

![Infor LN, sesja Linie Podatku według Faktury Zewnętrznej z kolumną pozycji podatku](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252FO8vwWP4n8aQ9kipGvflH%252FTaxCodesLN_2.png%3Falt%3Dmedia%26token%3D8d4dca62-e8aa-47ac-923c-610db3f34364\&width=768\&dpr=4\&quality=100\&sign=91f8169f\&sv=2)

![Infor LN, sesja Linie Podatku według Faktury Zewnętrznej z numerem pozycji](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252F4zmzEqOYROmQplSlMD85%252FTaxCodesLN_3.png%3Falt%3Dmedia%26token%3D4f4f7ab0-1dbf-406c-98d3-4fba782e4e40\&width=768\&dpr=4\&quality=100\&sign=2af745d1\&sv=2)

#### **Mapowanie Eksportu**

Aby połączyć linię podatkową z linią kosztów:

1. Dodaj `TaxLine` do listy **InvoiceCostFields**.
2. Dodaj następujący wpis, zgodnie z poniższym przykładem:\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt="Plik mapowania eksportu z wpisem ICF_TaxLine obok pól kosztów faktury"><figcaption></figcaption></figure>

**Powiązane instrukcje** · [Integracja z Infor LN](README.md) · [Eksport do Infor](../README.md)
