# Testa la tua connessione BOD con Postman

## Panoramica

Questa pagina mostra come verificare l'elaborazione corretta del tuo BOD (Business Object Document) con Postman. Metterai alla prova l'endpoint API pertinente inviando una richiesta con il tuo file di mappatura BOD. Segui i passaggi seguenti per completare la procedura.

## Accesso alla tua Chiave API e al File di mappatura BOD

### Recupero della tua Chiave API

1.  Vai a **Settings → System & Administration → Integration & SSO**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-integration-sso-20261014.png" alt="The API Keys table on the Integration &amp; SSO settings page, showing each key's masked prefix, name, expiry, last use, status, copy icon and three-dot Actions menu."><figcaption><p>La tabella <strong>API Keys</strong> nella pagina <strong>Integration &amp; SSO</strong>. Ogni riga mostra il prefisso mascherato della chiave, il nome, la scadenza, l'ultimo utilizzo e lo stato.</p></figcaption></figure>
2.  Puoi copiare manualmente la tua **API key** oppure cliccare sul pulsante di copia per copiarla negli appunti.

    <figure><img src="../../.gitbook/assets/test-bod-connection-api-key-copy-20261014.png" alt="Close-up of an API key row in the API Keys table: the masked key prefix, its copy icon, the key name and the three-dot Actions menu."><figcaption><p>Clicca sull'icona di copia accanto a una chiave per copiarne il valore. Per sicurezza, la tabella mostra solo il prefisso della chiave seguito da `****`; la chiave completa viene visualizzata una sola volta, al momento della creazione. Se non disponi più della chiave completa, creane una nuova come descritto in <a href="../../administration-and-setup/settings/global-settings/integration/api-key-management.md">Gestione delle chiavi API</a>.</p></figcaption></figure>

    L'elenco delle chiavi, l'icona di copia e il menu a tre punti **Actions** sono descritti in dettaglio nella pagina [Gestione delle chiavi API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md).

### **Scaricare il file di mappatura BOD**

1.  Vai a **Settings → Document Processing → Export**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export settings list with one Infor ION export configuration and its row action menu open, showing Deactivate, Edit and Delete."><figcaption><p>L'elenco <strong>Export</strong>. Ogni riga è una configurazione di esportazione; la colonna <strong>Export Method</strong> mostra come vengono inviati i documenti.</p></figcaption></figure>
2.  Nella colonna **Actions** della voce di esportazione pertinente, clicca sul menu a tre punti e seleziona **Edit**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export list with the three-dot Actions menu open on the first row, showing Deactivate, Edit and Delete."><figcaption><p>Il menu <strong>Actions</strong> della riga è aperto con <strong>Edit</strong> disponibile. <strong>Edit</strong> apre la configurazione di esportazione; <a href="../../administration-and-setup/settings/document-processing/export/README.md">Export</a> spiega ogni colonna e azione.</p></figcaption></figure>
3.  Individua il **BOD Mapping File** e clicca sul pulsante **Download** per salvarlo.

    <figure><img src="../../.gitbook/assets/test-bod-connection-bod-mapping-20261014.png" alt="The Infor IDM + ION BOD export configuration form in edit mode, showing the ION API File, IDM Mapping File and BOD Mapping File fields, each with a Download button."><figcaption><p>La configurazione di esportazione in modalità di modifica. Sotto <strong>Export Configuration</strong>, il campo <strong>BOD Mapping File</strong> dispone di un pulsante <strong>Download</strong> che salva il file di mappatura (BOD-Mapping.properties) sul tuo computer. Per modificare questo file, vedi <a href="../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md">Creazione di un file di mappatura BOD</a>.</p></figcaption></figure>

## Testa l'Endpoint in Postman

1.  **Incolla il comando cURL in Postman**

    Apri Postman e incolla il seguente comando cURL nella sezione **Import**. Postman configurerà automaticamente la richiesta.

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

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_4.png" alt="Postman's start screen with the Import and New buttons in the top bar."><figcaption><p>In Postman, il pulsante <strong>Import</strong> si trova nella barra superiore della finestra.</p></figcaption></figure>

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_5.png" alt="Postman's Import dialog with the 'Paste cURL to import' field."><figcaption><p>Nella finestra di dialogo <strong>Import</strong>, incolla il comando cURL qui sopra nel campo <strong>Paste cURL to import</strong>. Postman lo trasforma in una richiesta già pronta.</p></figcaption></figure>
2.  **Imposta la chiave API**\
    Vai alla scheda **Headers**, individua l'intestazione `X-API-KEY` e incolla la tua chiave API nella colonna **Value**.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_6.png" alt="The imported Postman request with the Headers tab open and the X-API-KEY header row."><figcaption><p>La scheda <strong>Headers</strong> della richiesta importata. Incolla la chiave API che hai copiato in DocBits nella colonna <strong>Value</strong> della riga <code>X-API-KEY</code>.</p></figcaption></figure>
3.  **Carica il file BOD**\
    Vai alla scheda **Body**, individua la chiave `file`, quindi clicca su **Select Files** nella colonna **Value** e carica il tuo file XML BOD.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_7.png" alt="The Postman request with the Body tab open in form-data mode and the Select Files button on the file row."><figcaption><p>La scheda <strong>Body</strong> in modalità <strong>form-data</strong>. Sulla riga <code>file</code>, clicca su <strong>Select Files</strong> e scegli il file XML BOD che vuoi testare.</p></figcaption></figure>
4.  **Invia la richiesta**\
    Clicca su **Send** per effettuare la chiamata API.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_8.png" alt="The completed Postman request with the Send button in the request bar."><figcaption><p>Con la chiave e il file impostati, clicca su <strong>Send</strong> per eseguire la richiesta verso l'API di DocBits.</p></figcaption></figure>
5.  **Verifica la risposta**\
    Controlla la risposta per confermare che il tuo BOD sia stato elaborato correttamente.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_9.png" alt="The Postman response pane showing Status 200 OK and a JSON body with success true."><figcaption><p>Una chiamata riuscita restituisce <strong>200 OK</strong> e un corpo JSON con <code>"success": true</code> — il BOD è stato elaborato.</p></figcaption></figure>
