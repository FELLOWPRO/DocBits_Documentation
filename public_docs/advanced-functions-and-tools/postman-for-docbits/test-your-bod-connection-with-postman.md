# Przetestuj swoje połączenie BOD za pomocą Postman

## Przegląd

Ta strona wyjaśnia, jak zweryfikować pomyślne przetworzenie twojego BOD (Business Object Document) za pomocą Postman. Przetestujesz odpowiedni punkt końcowy API, wysyłając żądanie z plikiem mapowania BOD. Wykonaj poniższe kroki, aby zakończyć proces.

## Dostęp do klucza API i pliku mapowania BOD

### Pobieranie klucza API

1.  Przejdź do **Settings → System & Administration → Integration & SSO**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-integration-sso-20261014.png" alt="The API Keys table on the Integration &amp; SSO settings page, showing each key's masked prefix, name, expiry, last use, status, copy icon and three-dot Actions menu."><figcaption><p>Tabela <strong>API Keys</strong> na stronie <strong>Integration &amp; SSO</strong>. Każdy wiersz pokazuje zamaskowany prefiks klucza, nazwę, datę wygaśnięcia, ostatnie użycie i status.</p></figcaption></figure>
2.  Możesz ręcznie skopiować swój **API key** lub kliknąć przycisk kopiowania, aby skopiować go do schowka.

    <figure><img src="../../.gitbook/assets/test-bod-connection-api-key-copy-20261014.png" alt="Close-up of an API key row in the API Keys table: the masked key prefix, its copy icon, the key name and the three-dot Actions menu."><figcaption><p>Kliknij ikonę kopiowania obok klucza, aby skopiować jego wartość. Ze względów bezpieczeństwa tabela pokazuje tylko prefiks klucza, po którym następuje `****`; pełny klucz jest wyświetlany jednokrotnie, podczas tworzenia klucza. Jeśli nie masz już pełnego klucza, utwórz nowy zgodnie z opisem na stronie <a href="../../administration-and-setup/settings/global-settings/integration/api-key-management.md">Zarządzanie kluczami API</a>.</p></figcaption></figure>

    Lista kluczy, ikona kopiowania oraz menu trzech kropek **Actions** są opisane w całości na stronie [Zarządzanie kluczami API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md).

### **Pobieranie pliku mapowania BOD**

1.  Przejdź do **Settings → Document Processing → Export**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export settings list with one Infor ION export configuration and its row action menu open, showing Deactivate, Edit and Delete."><figcaption><p>Lista <strong>Export</strong>. Każdy wiersz to jedna konfiguracja eksportu; kolumna <strong>Export Method</strong> pokazuje, w jaki sposób dokumenty są wysyłane.</p></figcaption></figure>
2.  W kolumnie **Actions** odpowiedniego wpisu eksportu kliknij menu trzech kropek i wybierz **Edit**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export list with the three-dot Actions menu open on the first row, showing Deactivate, Edit and Delete."><figcaption><p>Menu <strong>Actions</strong> wiersza jest otwarte z dostępną opcją <strong>Edit</strong>. <strong>Edit</strong> otwiera konfigurację eksportu; <a href="../../administration-and-setup/settings/document-processing/export/README.md">Eksport</a> wyjaśnia każdą kolumnę i każdą akcję.</p></figcaption></figure>
3.  Znajdź **BOD Mapping File** i kliknij przycisk **Download**, aby go zapisać.

    <figure><img src="../../.gitbook/assets/test-bod-connection-bod-mapping-20261014.png" alt="The Infor IDM + ION BOD export configuration form in edit mode, showing the ION API File, IDM Mapping File and BOD Mapping File fields, each with a Download button."><figcaption><p>Konfiguracja eksportu w trybie edycji. W sekcji <strong>Export Configuration</strong> pole <strong>BOD Mapping File</strong> ma przycisk <strong>Download</strong>, który zapisuje plik mapowania (BOD-Mapping.properties) na twoim komputerze. Aby edytować ten plik, zobacz <a href="../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md">Tworzenie pliku mapowania BOD</a>.</p></figcaption></figure>

## Przetestuj punkt końcowy w Postman

1.  **Wklej polecenie cURL w Postman**

    Otwórz Postman i wklej poniższe polecenie cURL w sekcji **Import**. Postman automatycznie skonfiguruje żądanie.

    ```bash
    curl -X 'POST' \
      'https://api.docbits.com/prod-api/import/purchase_order_bod' \
      -H 'accept: application/json' \
      -H 'X-API-KEY:' \
      -H 'Content-Type: multipart/form-data' \
      -F 'org_id=' \
      -F 'sub_org_id=' \
      -F 'file=@file.xml;type=text/xml' \
      -F 'custom_fields_mapping='
    ```

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_4.png" alt="Postman's start screen with the Import and New buttons in the top bar."><figcaption><p>W Postman przycisk <strong>Import</strong> znajduje się na górnym pasku okna.</p></figcaption></figure>

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_5.png" alt="Postman's Import dialog with the 'Paste cURL to import' field."><figcaption><p>W oknie dialogowym <strong>Import</strong> wklej powyższe polecenie cURL w pole <strong>Paste cURL to import</strong>. Postman zamieni je w gotowe żądanie.</p></figcaption></figure>
2.  **Ustaw klucz API**\
    Przejdź do zakładki **Headers**, znajdź nagłówek `X-API-KEY` i wklej swój klucz API w kolumnę **Value**.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_6.png" alt="The imported Postman request with the Headers tab open and the X-API-KEY header row."><figcaption><p>Zakładka <strong>Headers</strong> zaimportowanego żądania. Wklej klucz API skopiowany w DocBits w kolumnę <strong>Value</strong> wiersza <code>X-API-KEY</code>.</p></figcaption></figure>
3.  **Prześlij plik BOD**\
    Przejdź do zakładki **Body**, znajdź klucz `file`, a następnie kliknij **Select Files** w kolumnie **Value** i prześlij swój plik BOD XML.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_7.png" alt="The Postman request with the Body tab open in form-data mode and the Select Files button on the file row."><figcaption><p>Zakładka <strong>Body</strong> w trybie <strong>form-data</strong>. W wierszu <code>file</code> kliknij <strong>Select Files</strong> i wybierz plik BOD XML, który chcesz przetestować.</p></figcaption></figure>
4.  **Wyślij żądanie**\
    Kliknij **Send**, aby wykonać wywołanie API.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_8.png" alt="The completed Postman request with the Send button in the request bar."><figcaption><p>Po ustawieniu klucza i pliku kliknij <strong>Send</strong>, aby wysłać żądanie do API DocBits.</p></figcaption></figure>
5.  **Zweryfikuj odpowiedź**\
    Sprawdź odpowiedź, aby potwierdzić, że twój BOD został pomyślnie przetworzony.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_9.png" alt="The Postman response pane showing Status 200 OK and a JSON body with success true."><figcaption><p>Udane wywołanie zwraca <strong>200 OK</strong> i treść JSON z <code>"success": true</code> — BOD został przetworzony.</p></figcaption></figure>
