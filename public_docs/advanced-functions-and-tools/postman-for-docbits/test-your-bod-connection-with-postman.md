# Testa la tua connessione BOD con Postman

## Panoramica

Questa pagina spiega come verificare l'elaborazione riuscita del tuo BOD (Business Object Document) utilizzando Postman. Testerai l'endpoint API pertinente inviando una richiesta con il tuo file di mappatura BOD. Segui i passaggi qui sotto per completare il processo.

## Accesso alla tua Chiave API e File di mappatura BOD

### Recupero della tua Chiave API

1.  Vai a **Settings → Sistema e Amministrazione → Integrazione e SSO**.

    Apri le impostazioni di integrazione · [Integrazione e SSO](../../administration-and-setup/settings/global-settings/integration/README.md)
2.  Puoi copiare manualmente la tua **Chiave API** oppure cliccare sul pulsante di copia per copiarla negli appunti.

    Copia solo la chiave del sistema previsto. Non includerla negli esempi o nelle schermate. · [Gestione delle chiavi API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md)

### **Scaricare il File di mappatura BOD**

1.  Vai a **Settings → Elaborazione dei documenti → Esportazione**.

    Confronta le impostazioni di esportazione con la guida · [Esportazione](../../administration-and-setup/settings/document-processing/export.md)
2.  Nella colonna **Azioni** della voce di esportazione pertinente, clicca sul menu a tre punti e seleziona **Edit**.

    Controlla che la voce corrisponda al tipo di documento e al sistema di destinazione.
3.  Trova il **File di mappatura BOD** e clicca sul pulsante **Scaricare** per salvarlo.

    Confronta il file scaricato con la guida · [Creazione di un file di mappatura BOD](../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md)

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

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_4.png)

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_5.png)
2.  **Imposta la Chiave API**\
    Vai alla scheda **Headers**, trova l'intestazione `X-API-KEY` e incolla la tua chiave API nella colonna **Value**.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_6.png)
3.  **Carica il File BOD**\
    Vai alla scheda **Body**, trova la chiave `file`, quindi clicca su **Select Files** nella colonna **Value** e carica il tuo file XML BOD.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_7.png)
4.  **Invia la Richiesta**\
    Clicca su **Send** per effettuare la chiamata API.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_8.png)
5.  **Verifica la Risposta**\
    Controlla la risposta per confermare che il tuo BOD sia stato elaborato con successo.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_9.png)

**Guide correlate** · [Postman per DocBits](README.md)
