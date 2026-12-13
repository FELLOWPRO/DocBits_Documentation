# Prueba tu conexión BOD con Postman

## Visión general

Esta página explica cómo verificar el procesamiento exitoso de tu BOD (Documento de Objeto de Negocio) utilizando Postman. Probarás el endpoint de API relevante enviando una solicitud con tu archivo de mapeo de BOD. Sigue los pasos a continuación para completar el proceso.

## Accediendo a tu Clave API y Archivo de mapeo de BOD

### Recuperando tu Clave API

1.  Ve a **Settings → System & Administration → Integración y SSO**.

    Abra los ajustes de integración · [Integración y SSO](../../administration-and-setup/settings/global-settings/integration/README.md)
2.  Puedes copiar manualmente tu **clave API** o hacer clic en el botón de copiar para copiarla en tu portapapeles.

    Copie solo la clave del sistema de destino. No la incluya en ejemplos ni capturas. · [Administración de claves API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md)

### **Descargando el Archivo de mapeo de BOD**

1.  Ve a **Settings → Document Processing → Exportar**.

    Compare la configuración de exportación con la guía · [Exportar](../../administration-and-setup/settings/document-processing/export.md)
2.  En la columna de **Comportamiento** de la entrada de exportación relevante, haz clic en el menú de tres puntos y selecciona **Edit**.

    Compruebe que la entrada corresponda al tipo de documento y al sistema de destino.
3.  Localiza el **Archivo de mapeo de BOD** y haz clic en el botón **Descargar** para guardarlo.

    Compare la asignación descargada con la guía · [Crear un archivo de asignación BOD](../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md)

## Prueba el Endpoint en Postman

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

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_4.png)

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_5.png)
2.  **Configura la Clave API**\
    Ve a la pestaña **Headers**, localiza el encabezado `X-API-KEY` y pega tu clave API en la columna **Value**.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_6.png)
3.  **Sube el archivo BOD**\
    Ve a la pestaña **Body**, localiza la clave `file`, luego haz clic en **Select Files** en la columna **Value** y sube tu archivo BOD XML.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_7.png)
4.  **Envía la solicitud**\
    Haz clic en **Send** para realizar la llamada a la API.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_8.png)
5.  **Verifica la respuesta**\
    Revisa la respuesta para confirmar que tu BOD fue procesado exitosamente.

    ![](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/test_bod_connection_postman_9.png)

**Guías relacionadas** · [Postman para DocBits](README.md)
