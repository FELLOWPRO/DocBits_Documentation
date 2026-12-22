# Test uw BOD-verbinding met Postman

## Overzicht

Deze pagina legt uit hoe u de succesvolle verwerking van uw BOD (Business Object Document) met Postman kunt verifiëren. U test de relevante API-endpoint door een verzoek te sturen met uw BOD-mappingbestand. Volg de onderstaande stappen om het proces te voltooien.

## Toegang tot uw API key en BOD-mappingbestand

### Ophalen van uw API key

1.  Ga naar **Settings → System & Administration → Integration & SSO**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-integration-sso-20261014.png" alt="The API Keys table on the Integration &amp; SSO settings page, showing each key's masked prefix, name, expiry, last use, status, copy icon and three-dot Actions menu."><figcaption><p>De tabel <strong>API Keys</strong> op de pagina <strong>Integration &amp; SSO</strong>. Elke rij toont de gemaskeerde prefix van de sleutel, de naam, de vervaldatum, het laatste gebruik en de status.</p></figcaption></figure>
2.  U kunt uw **API key** handmatig kopiëren of op de kopieerknop klikken om deze naar uw klembord te kopiëren.

    <figure><img src="../../.gitbook/assets/test-bod-connection-api-key-copy-20261014.png" alt="Close-up of an API key row in the API Keys table: the masked key prefix, its copy icon, the key name and the three-dot Actions menu."><figcaption><p>Klik op het kopieerpictogram naast een sleutel om de waarde ervan te kopiëren. Uit veiligheidsoverwegingen toont de tabel alleen de prefix van de sleutel gevolgd door `****`; de volledige sleutel wordt één keer getoond, wanneer de sleutel wordt aangemaakt. Als u de volledige sleutel niet meer hebt, maakt u een nieuwe aan zoals beschreven in <a href="../../administration-and-setup/settings/global-settings/integration/api-key-management.md">API Key Management</a>.</p></figcaption></figure>

    De sleutellijst, het kopieerpictogram en het menu met drie stippen (**Actions**) worden volledig beschreven op de pagina [API Key Management](../../administration-and-setup/settings/global-settings/integration/api-key-management.md).

### **Het BOD-mappingbestand downloaden**

1.  Ga naar **Settings → Document Processing → Export**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export settings list with one Infor ION export configuration and its row action menu open, showing Deactivate, Edit and Delete."><figcaption><p>De lijst <strong>Export</strong>. Elke rij is één exportconfiguratie; de kolom <strong>Export Method</strong> laat zien hoe de documenten worden verzonden.</p></figcaption></figure>
2.  In de kolom **Actions** van de betreffende exportvermelding klikt u op het menu met drie stippen en selecteert u **Edit**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export list with the three-dot Actions menu open on the first row, showing Deactivate, Edit and Delete."><figcaption><p>Het menu <strong>Actions</strong> van de rij is geopend, met <strong>Edit</strong> als beschikbare optie. <strong>Edit</strong> opent de exportconfiguratie; <a href="../../administration-and-setup/settings/document-processing/export/README.md">Exporteren</a> legt elke kolom en actie uit.</p></figcaption></figure>
3.  Zoek het **BOD Mapping File** en klik op de knop **Download** om het op te slaan.

    <figure><img src="../../.gitbook/assets/test-bod-connection-bod-mapping-20261014.png" alt="The Infor IDM + ION BOD export configuration form in edit mode, showing the ION API File, IDM Mapping File and BOD Mapping File fields, each with a Download button."><figcaption><p>De exportconfiguratie in bewerkingsmodus. Onder <strong>Export Configuration</strong> heeft het veld <strong>BOD Mapping File</strong> een knop <strong>Download</strong> waarmee u het mappingbestand (BOD-Mapping.properties) op uw computer opslaat. Raadpleeg <a href="../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md">Een BOD-mappingbestand maken</a> om dit bestand te bewerken.</p></figcaption></figure>

## De endpoint in Postman testen

1.  **Plak de cURL-opdracht in Postman**

    Open Postman en plak de volgende cURL-opdracht in de sectie **Import**. Postman configureert het verzoek automatisch.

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

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_4.png" alt="Postman's start screen with the Import and New buttons in the top bar."><figcaption><p>In Postman staat de knop <strong>Import</strong> in de bovenbalk van het venster.</p></figcaption></figure>

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_5.png" alt="Postman's Import dialog with the 'Paste cURL to import' field."><figcaption><p>Plak in het venster <strong>Import</strong> de cURL-opdracht hierboven in het veld <strong>Paste cURL to import</strong>. Postman zet deze om in een kant-en-klaar verzoek.</p></figcaption></figure>
2.  **Stel de API key in**\
    Ga naar het tabblad **Headers**, zoek de header `X-API-KEY` en plak uw API key in de kolom **Value**.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_6.png" alt="The imported Postman request with the Headers tab open and the X-API-KEY header row."><figcaption><p>Het tabblad <strong>Headers</strong> van het geïmporteerde verzoek. Plak de API key die u in DocBits hebt gekopieerd in de kolom <strong>Value</strong> van de rij <code>X-API-KEY</code>.</p></figcaption></figure>
3.  **Upload het BOD-bestand**\
    Ga naar het tabblad **Body**, zoek de sleutel `file`, klik vervolgens op **Select Files** in de kolom **Value** en upload uw BOD XML-bestand.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_7.png" alt="The Postman request with the Body tab open in form-data mode and the Select Files button on the file row."><figcaption><p>Het tabblad <strong>Body</strong> in de modus <strong>form-data</strong>. Klik op de rij <code>file</code> op <strong>Select Files</strong> en kies het BOD XML-bestand dat u wilt testen.</p></figcaption></figure>
4.  **Verzend het verzoek**\
    Klik op **Send** om de API-aanroep te doen.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_8.png" alt="The completed Postman request with the Send button in the request bar."><figcaption><p>Klik met de sleutel en het bestand ingesteld op <strong>Send</strong> om het verzoek tegen de DocBits API uit te voeren.</p></figcaption></figure>
5.  **Verifieer de reactie**\
    Controleer de reactie om te bevestigen dat uw BOD succesvol is verwerkt.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_9.png" alt="The Postman response pane showing Status 200 OK and a JSON body with success true."><figcaption><p>Een geslaagde aanroep retourneert <strong>200 OK</strong> en een JSON-body met <code>"success": true</code> — de BOD is verwerkt.</p></figcaption></figure>
