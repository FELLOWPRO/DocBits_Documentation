# Prueba tu conexión BOD con Postman

## Visión general

Esta página explica cómo verificar el procesamiento correcto de tu BOD (Business Object Document) con Postman. Probarás el endpoint de API correspondiente enviando una solicitud con tu archivo de mapeo de BOD. Sigue los pasos que aparecen a continuación para completar el proceso.

## Accediendo a tu clave API y a tu archivo de mapeo de BOD

### Recuperando tu clave API

1.  Ve a **Settings → System & Administration → Integration & SSO**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-integration-sso-20261014.png" alt="The API Keys table on the Integration &amp; SSO settings page, showing each key's masked prefix, name, expiry, last use, status, copy icon and three-dot Actions menu."><figcaption><p>La tabla <strong>API Keys</strong> en la página <strong>Integration &amp; SSO</strong>. Cada fila muestra el prefijo enmascarado de la clave, el nombre, la caducidad, el último uso y el estado.</p></figcaption></figure>
2.  Puedes copiar manualmente tu **API key** o hacer clic en el botón de copiar para copiarla en tu portapapeles.

    <figure><img src="../../.gitbook/assets/test-bod-connection-api-key-copy-20261014.png" alt="Close-up of an API key row in the API Keys table: the masked key prefix, its copy icon, the key name and the three-dot Actions menu."><figcaption><p>Haz clic en el icono de copiar junto a una clave para copiar su valor. Por seguridad, la tabla muestra solo el prefijo de la clave seguido de `****`; la clave completa se muestra una sola vez, cuando se crea la clave. Si ya no tienes la clave completa, crea una nueva como se describe en <a href="../../administration-and-setup/settings/global-settings/integration/api-key-management.md">Gestión de claves API</a>.</p></figcaption></figure>

    La lista de claves, el icono de copiar y el menú de tres puntos **Actions** se describen en detalle en la página [Gestión de claves API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md).

### **Descargando el archivo de mapeo de BOD**

1.  Ve a **Settings → Document Processing → Export**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export settings list with one Infor ION export configuration and its row action menu open, showing Deactivate, Edit and Delete."><figcaption><p>La lista <strong>Export</strong>. Cada fila es una configuración de exportación; la columna <strong>Export Method</strong> muestra cómo se envían los documentos.</p></figcaption></figure>
2.  En la columna **Actions** de la entrada de exportación correspondiente, haz clic en el menú de tres puntos y selecciona **Edit**.

    <figure><img src="../../.gitbook/assets/test-bod-connection-export-list-20261014.png" alt="The Export list with the three-dot Actions menu open on the first row, showing Deactivate, Edit and Delete."><figcaption><p>El menú <strong>Actions</strong> de la fila está abierto con <strong>Edit</strong> disponible. <strong>Edit</strong> abre la configuración de exportación; <a href="../../administration-and-setup/settings/document-processing/export/README.md">Exportar</a> explica cada columna y acción.</p></figcaption></figure>
3.  Localiza el **BOD Mapping File** y haz clic en el botón **Download** para guardarlo.

    <figure><img src="../../.gitbook/assets/test-bod-connection-bod-mapping-20261014.png" alt="The Infor IDM + ION BOD export configuration form in edit mode, showing the ION API File, IDM Mapping File and BOD Mapping File fields, each with a Download button."><figcaption><p>La configuración de exportación en modo de edición. En <strong>Export Configuration</strong>, el campo <strong>BOD Mapping File</strong> tiene un botón <strong>Download</strong> que guarda el archivo de mapeo (BOD-Mapping.properties) en tu ordenador. Para editar este archivo, consulta <a href="../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md">Crear un archivo de mapeo BOD</a>.</p></figcaption></figure>

## Prueba el endpoint en Postman

1.  **Pega el comando cURL en Postman**

    Abre Postman y pega el siguiente comando cURL en la sección **Import**. Postman configurará automáticamente la solicitud.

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

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_4.png" alt="Postman's start screen with the Import and New buttons in the top bar."><figcaption><p>En Postman, el botón <strong>Import</strong> está en la barra superior de la ventana.</p></figcaption></figure>

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_5.png" alt="Postman's Import dialog with the 'Paste cURL to import' field."><figcaption><p>En el diálogo <strong>Import</strong>, pega el comando cURL anterior en el campo <strong>Paste cURL to import</strong>. Postman lo convierte en una solicitud lista para usar.</p></figcaption></figure>
2.  **Configura la clave API**\
    Ve a la pestaña **Headers**, localiza el encabezado `X-API-KEY` y pega tu clave API en la columna **Value**.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_6.png" alt="The imported Postman request with the Headers tab open and the X-API-KEY header row."><figcaption><p>La pestaña <strong>Headers</strong> de la solicitud importada. Pega la clave API que copiaste en DocBits en la columna <strong>Value</strong> de la fila <code>X-API-KEY</code>.</p></figcaption></figure>
3.  **Sube el archivo BOD**\
    Ve a la pestaña **Body**, localiza la clave `file`, luego haz clic en **Select Files** en la columna **Value** y sube tu archivo BOD XML.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_7.png" alt="The Postman request with the Body tab open in form-data mode and the Select Files button on the file row."><figcaption><p>La pestaña <strong>Body</strong> en modo <strong>form-data</strong>. En la fila <code>file</code>, haz clic en <strong>Select Files</strong> y elige el archivo BOD XML que quieres probar.</p></figcaption></figure>
4.  **Envía la solicitud**\
    Haz clic en **Send** para realizar la llamada a la API.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_8.png" alt="The completed Postman request with the Send button in the request bar."><figcaption><p>Con la clave y el archivo configurados, haz clic en <strong>Send</strong> para ejecutar la solicitud contra la API de DocBits.</p></figcaption></figure>
5.  **Verifica la respuesta**\
    Revisa la respuesta para confirmar que tu BOD se procesó correctamente.

    <figure><img src="../../.gitbook/assets/test_bod_connection_postman_9.png" alt="The Postman response pane showing Status 200 OK and a JSON body with success true."><figcaption><p>Una llamada correcta devuelve <strong>200 OK</strong> y un cuerpo JSON con <code>"success": true</code> — el BOD se ha procesado.</p></figcaption></figure>
