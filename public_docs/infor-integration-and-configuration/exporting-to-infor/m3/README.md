# M3

[Eksport do M3 z mapowaniem TOML](toml-mapping.md)

## Krok 1: Utwórz Connection Point

1. Przejdź do **OS > ION > Connect > Connection Points**
2. Kliknij **Add** i wybierz **IMS via API Gateway** jako typ połączenia.
3. Skonfiguruj następujące ustawienia:
   * **Name**: Ustaw na `DocBits_Export`.
   * **Description**: Ustaw na `DocBits_Export`.
   * **Odznacz**: _Aplikacja ma IMS Punkt końcowy_.
   * **ION API Client ID**:
     * Otwórz plik ION API.
     * Wyszukaj `"ci"` w pliku.
     * Skopiuj wartość w cudzysłowach (bez cudzysłowów).

![Okno Infor Application Connection Point IMS via API Gateway z kartami Usage, Connection i Documents, nazwą DocBits_Export, niezaznaczoną opcją Application has IMS End Point, polem ION API Client ID i Logical ID inforims.docbits_export](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_1.png)

4. W sekcji **Documents** dodaj `Sync.CaptureDocument`.

![Karta Connection punktu aplikacji z nazwą DocBits_Export, dokumentem sync.captureDocument jako Send from Application i Logical ID inforims.docbits_export](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_2.png)

5. Kliknij **Save**, aby sfinalizować konfigurację.

## Krok 2: Prześlij Mappings

{% file src="../../../.gitbook/assets/CaptureDocument_to_ProcessSupplierInvoice.xml" %}

1. Pobierz plik M3 Mapping.
2. Przejdź do **Infor** > **OS** > **ION** > **Connect** > **Mappings**.
3. Kliknij **Import** i wybierz odpowiedni plik mapping dla **M3**.

![Strona Mappings w ION Desk z polem wyszukiwania, elementami filtrowania i przyciskiem Add](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_3.png)

4. Po zaimportowaniu plików zatwierdź mappings, aby je aktywować.

![Zaimportowane mapowanie ze źródłem Sync.CaptureDocument i celem Process.SupplierInvoice](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_4.png)

## Krok 3: Utwórz Data Flow

1. Przejdź do **OS** -> **ION** -> **Connect** -> **Data Flows**.
2. Kliknij **Add** i wybierz **Document Flow**.
3. Wypełnij szczegóły:
   * **Name**: `DocBits_Export_to_M3`
4. Dodaj węzły do przepływu:

#### Węzeł aplikacji

1. Dodaj **Application Node** do przepływu.
   * **Name**: `DocBits` lub `DocBits-Export`.
2. Kliknij **Add** i wybierz **Connection Point** utworzony w Kroku 1.

![Przepływ danych w ION Desk z paletą węzłów u góry i panelem Application Activity Properties po prawej z nazwą DocBits-Dev-Demo-Export](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_5.png)

3. Kliknij **Document Icon** obok Application Node.
   * Kliknij **Add** i wybierz `Sync.CaptureDocument`.

![Przepływ danych w ION Desk z wybranym węzłem aplikacji i otwartym panelem Documents z pozycją Sync.CaptureDocument](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_6.png)

#### Węzeł mapowania

1. Dodaj **Mapping Node** po prawej stronie Application Node.
   * **Name**: `Capt2process`.
   * **Mapping**: `CaptureDocument_to_ProcessSupplierInvoice`.

![Przepływ danych w ION Desk z wybranym węzłem mapowania i panelem Mapping Properties po prawej z nazwą i mapowaniem SyncCaptDoc_SyncSuppInv](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_7.png)

#### Węzeł aplikacji

1. Dodaj **Application Node** po prawej stronie poprzedniego Mapping Node.
   * **Name**: `M3`.
2. Kliknij **Add** i wybierz **M3 Application** klienta.

![Przepływ danych w ION Desk z wybranym węzłem aplikacji M3 i panelem Application Activity Properties po prawej z pozycją M3 BODs](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_8.png)

3. Kliknij **Document Icon** obok Application Node.
   * Kliknij **Add** i wybierz `Acknowledge.SupplierInvoice`.

![Przepływ danych w ION Desk z wybranym węzłem aplikacji M3 i otwartym panelem Documents z pozycją Acknowledge.SupplierInvoice](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_9.png)

#### Węzeł API

1. Dodaj **API Node** po prawej stronie Application Node.
   * **Name**: `DocBits-Error`.
   * **ION API Connector**: `DocBits_Import`.
   * Jeśli `DocBits_Import` nie istnieje, zapoznaj się z **Krokiem 1** i **Krokiem 2** dokumentacji Import from M3, aby utworzyć Connection Point.

![Przepływ danych w ION Desk z wybranym węzłem API i panelem ION API Activity Properties po prawej z ION API Connector DocBits Dev Demo-Import](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_10.png)

#### Zapisz i aktywuj Flow

* Po dodaniu i skonfigurowaniu wszystkich węzłów kliknij **Save**.
* Aktywuj przepływ, aby zakończyć konfigurację.

![Przepływ danych w ION Desk z połączonymi w rzędzie węzłami DocBits_Demo_to_M3, węzłem mapowania, węzłem M3 i węzłem błędu oraz przyciskiem REMOVE CONNECTION POINTS nad obszarem roboczym](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/export_to_m3_from_docbits_11%20\(1\).png)

## Krok 4: Skonfiguruj Export w DocBits

### Lokalnie:

1. Otwórz **DocBits**.
2.  Przejdź do **Ustawienia > Przetwarzanie dokumentów > Eksportuj**.

    ![Strona ustawień DocBits z rozwiniętą grupą nawigacji Document Processing i pozycjami Documents, Expiry, Import, Rule Management, OCR Settings, Classification and Extraction, Master Data Lookup, List of Values i Module](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/settings_export.png)
3. Utwórz nowy eksport:
   * **Wybierz**: **Infor IDM + ION BOD**.
   * **Tytuł**: Wybierz znaczący tytuł.
   * **Typ dokumentu**: Ustaw na **Faktura**.
   * **Podorganizacja**: Może być pozostawione puste lub ustawione na konkretną podorganizację, jeśli jest to wymagane.
4. **Prześlij wymagane pliki**:
   * **ION Mapping File**: Można go znaleźć w **Infor OS → API Gateway → Authorized Apps**. Wyszukaj aplikację **DocBits**, otwórz ją i pobierz dane uwierzytelniające.
   * **IDM Mapping File**: (Podaj odpowiednią ścieżkę pliku lub lokalizację).
   * **BOD Mapping File**: (Podaj odpowiednią ścieżkę pliku lub lokalizację).

### Chmura:

1. Otwórz **DocBits**.
2.  Przejdź do **Ustawienia > Przetwarzanie dokumentów > Eksportuj**.

    ![Strona ustawień DocBits z rozwiniętą grupą nawigacji Document Processing i pozycjami Documents, Expiry, Import, Rule Management, OCR Settings, Classification and Extraction, Master Data Lookup, List of Values i Module](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/settings_export.png)
3. Utwórz nowy eksport:
   * **Wybierz**: **Infor IDM + M3 (API)**.
   * **Tytuł**: Wybierz znaczący tytuł.
   * **Typ dokumentu**: Ustaw na **Faktura**.
   * **Podorganizacja**: Może być pozostawione puste lub ustawione na konkretną podorganizację, jeśli jest to wymagane.
4. **Prześlij wymagane pliki**:
   * **ION Mapping File**: Można go znaleźć w **Infor OS → API Gateway → Authorized Apps**. Wyszukaj aplikację **DocBits**, otwórz ją i pobierz dane uwierzytelniające.
   * **IDM Mapping File**: (Podaj odpowiednią ścieżkę pliku lub lokalizację).
   * **M3 Mapping File**: (Podaj odpowiednią ścieżkę pliku lub lokalizację).

### Cloud z toml:

1. Otwórz **DocBits**.
2.  Przejdź do **Ustawienia > Przetwarzanie dokumentów > Eksportuj**.

    ![Strona ustawień DocBits z rozwiniętą grupą nawigacji Document Processing i pozycjami Documents, Expiry, Import, Rule Management, OCR Settings, Classification and Extraction, Master Data Lookup, List of Values i Module](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/settings_export.png)
3. Utwórz nowy eksport:
   * **Wybierz**: **Infor IDM + M3 (API)**.
   * **Tytuł**: Wybierz znaczący tytuł.
   * **Typ dokumentu**: Ustaw na **Faktura**.
   * **Podorganizacja**: Może być pozostawione puste lub ustawione na konkretną podorganizację, jeśli jest to wymagane.
4. **Prześlij wymagane pliki**:
   * **ION Mapping File**: Można go znaleźć w **Infor OS → API Gateway → Authorized Apps**. Wyszukaj aplikację **DocBits**, otwórz ją i pobierz dane uwierzytelniające.
   * **IDM Mapping File**: (Podaj odpowiednią ścieżkę pliku lub lokalizację).
   * **M3 toml Mapping File**: (Podaj odpowiednią ścieżkę pliku lub lokalizację).
