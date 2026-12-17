# Testen Sie Ihre BOD-Verbindung mit Postman

## Übersicht

Diese Seite erklärt, wie Sie die erfolgreiche Verarbeitung Ihres BOD (Business Object Document) mit Postman überprüfen. Sie werden den relevanten API-Endpunkt testen, indem Sie eine Anfrage mit Ihrer BOD-Mapping-Datei senden. Befolgen Sie die folgenden Schritte, um den Prozess abzuschließen.

## Zugriff auf Ihren API-Schlüssel und die BOD-Mapping-Datei

### Abrufen Ihres API-Schlüssels

1.  Gehen Sie zu **Settings → System & Administration → Integration & SSO**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-integration-sso-20261014.png" alt="The API Keys table on the Integration &amp; SSO settings page, showing each key's masked prefix, name, expiry, last use, status, copy icon and three-dot Actions menu."><figcaption><p>Die Tabelle <strong>API Keys</strong> auf der Seite <strong>Integration &amp; SSO</strong>. Jede Zeile zeigt das maskierte Präfix des Schlüssels, den Namen, das Ablaufdatum, die letzte Verwendung und den Status.</p></figcaption></figure>
2.  Sie können Ihren **API key** entweder manuell kopieren oder auf die Schaltfläche zum Kopieren klicken, um ihn in Ihre Zwischenablage zu kopieren.

    <figure><img src="../../.gitbook/assets/test-bod-connection-api-key-copy-20261014.png" alt="Close-up of an API key row in the API Keys table: the masked key prefix, its copy icon, the key name and the three-dot Actions menu."><figcaption><p>Klicken Sie auf das Kopiersymbol neben einem Schlüssel, um seinen Wert zu kopieren. Aus Sicherheitsgründen zeigt die Tabelle nur das Präfix des Schlüssels, gefolgt von `****`; der vollständige Schlüssel wird nur einmal angezeigt, nämlich beim Erstellen. Wenn Sie den vollständigen Schlüssel nicht mehr haben, erstellen Sie einen neuen, wie unter <a href="../../administration-and-setup/settings/global-settings/integration/api-key-management.md">API-Schlüsselverwaltung</a> beschrieben.</p></figcaption></figure>

    Die Schlüsselliste, das Kopiersymbol und das Drei-Punkte-Menü **Actions** werden ausführlich auf der Seite [API-Schlüsselverwaltung](../../administration-and-setup/settings/global-settings/integration/api-key-management.md) beschrieben.

### **Herunterladen der BOD-Mapping-Datei**

1.  Gehen Sie zu **Settings → Document Processing → Export**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export settings list with one Infor ION export configuration and its row action menu open, showing Deactivate, Edit and Delete."><figcaption><p>Die Liste <strong>Export</strong>. Jede Zeile steht für eine Exportkonfiguration; die Spalte <strong>Export Method</strong> zeigt, wie die Dokumente gesendet werden.</p></figcaption></figure>
2.  Klicken Sie in der Spalte **Actions** des relevanten Exporteintrags auf das Drei-Punkte-Menü und wählen Sie **Edit**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export list with the three-dot Actions menu open on the first row, showing Deactivate, Edit and Delete."><figcaption><p>Das Menü <strong>Actions</strong> der Zeile ist geöffnet und <strong>Edit</strong> steht zur Auswahl. <strong>Edit</strong> öffnet die Exportkonfiguration; <a href="../../administration-and-setup/settings/document-processing/export/README.md">Export</a> erklärt jede Spalte und jede Aktion.</p></figcaption></figure>
3.  Suchen Sie die **BOD Mapping File** und klicken Sie auf die Schaltfläche **Download**, um sie zu speichern.

    <figure><img src="../../.gitbook/assets/test-bod-connection-bod-mapping-20261014.png" alt="The Infor IDM + ION BOD export configuration form in edit mode, showing the ION API File, IDM Mapping File and BOD Mapping File fields, each with a Download button."><figcaption><p>Die Exportkonfiguration im Bearbeitungsmodus. Unter <strong>Export Configuration</strong> verfügt das Feld <strong>BOD Mapping File</strong> über eine Schaltfläche <strong>Download</strong>, die die Mapping-Datei (BOD-Mapping.properties) auf Ihrem Computer speichert. Informationen zum Bearbeiten dieser Datei finden Sie unter <a href="../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md">BOD-Mapping-Datei erstellen</a>.</p></figcaption></figure>

## Testen Sie den Endpunkt in Postman

1.  **cURL-Befehl in Postman einfügen**

    Öffnen Sie Postman und fügen Sie den folgenden cURL-Befehl in den Abschnitt **Import** ein. Postman konfiguriert die Anfrage automatisch.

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

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_4.png" alt="Postman's start screen with the Import and New buttons in the top bar."><figcaption><p>In Postman befindet sich die Schaltfläche <strong>Import</strong> in der oberen Leiste des Fensters.</p></figcaption></figure>

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_5.png" alt="Postman's Import dialog with the 'Paste cURL to import' field."><figcaption><p>Fügen Sie im Dialog <strong>Import</strong> den obigen cURL-Befehl in das Feld <strong>Paste cURL to import</strong> ein. Postman macht daraus eine fertige Anfrage.</p></figcaption></figure>
2.  **Setzen Sie den API-Schlüssel**\
    Gehen Sie zum Tab **Headers**, suchen Sie den Header `X-API-KEY` und fügen Sie Ihren API-Schlüssel in die Spalte **Value** ein.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_6.png" alt="The imported Postman request with the Headers tab open and the X-API-KEY header row."><figcaption><p>Der Tab <strong>Headers</strong> der importierten Anfrage. Fügen Sie den in DocBits kopierten API-Schlüssel in die Spalte <strong>Value</strong> der Zeile <code>X-API-KEY</code> ein.</p></figcaption></figure>
3.  **BOD-Datei hochladen**\
    Gehen Sie zum Tab **Body**, suchen Sie den Schlüssel `file`, klicken Sie dann in der Spalte **Value** auf **Select Files** und laden Sie Ihre BOD-XML-Datei hoch.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_7.png" alt="The Postman request with the Body tab open in form-data mode and the Select Files button on the file row."><figcaption><p>Der Tab <strong>Body</strong> im Modus <strong>form-data</strong>. Klicken Sie in der Zeile <code>file</code> auf <strong>Select Files</strong> und wählen Sie die BOD-XML-Datei aus, die Sie testen möchten.</p></figcaption></figure>
4.  **Anfrage senden**\
    Klicken Sie auf **Send**, um den API-Aufruf durchzuführen.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_8.png" alt="The completed Postman request with the Send button in the request bar."><figcaption><p>Wenn Schlüssel und Datei festgelegt sind, klicken Sie auf <strong>Send</strong>, um die Anfrage gegen die DocBits-API auszuführen.</p></figcaption></figure>
5.  **Antwort überprüfen**\
    Überprüfen Sie die Antwort, um zu bestätigen, dass Ihr BOD erfolgreich verarbeitet wurde.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_9.png" alt="The Postman response pane showing Status 200 OK and a JSON body with success true."><figcaption><p>Ein erfolgreicher Aufruf gibt <strong>200 OK</strong> und einen JSON-Body mit <code>"success": true</code> zurück — der BOD wurde verarbeitet.</p></figcaption></figure>
