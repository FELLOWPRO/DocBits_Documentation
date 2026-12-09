# Exportar

Las capturas muestran borradores sin guardar. La traducción española del producto muestra actualmente SMB como **PYMES** e Infor como **Información** en algunos selectores. Conserve el protocolo SMB y los nombres técnicos Infor/ION/IDM al preparar la integración. Algunos placeholders y **Deployment Type** siguen en inglés.

Las exportaciones envían los documentos aprobados y sus datos extraídos a un sistema de destino: su ERP, un archivo como Infor IDM, un servidor de archivos o cualquier sistema que acepte un webhook. Aquí define una o varias configuraciones de exportación por tipo de documento. Qué configuración se ejecuta para un documento depende de su tipo de documento y, opcionalmente, de su suborganización.

## Dónde encontrarlo

**Configuración** → **Procesamiento de documentos** → **Exportar** (grupo **Procesamiento de documentos** de la barra lateral).

<figure><img src="../../../.gitbook/assets/s150-export_settings_menu_access-es.png" alt="La entrada Exportar en el grupo Procesamiento de documentos de la barra lateral de ajustes"><figcaption><p>Abra las configuraciones de exportación desde el grupo Procesamiento de documentos en Ajustes.</p></figcaption></figure>

## La lista de exportaciones

La página de Exportación muestra todas las exportaciones configuradas y si están activas. Cada fila muestra:

* **Indicador de estado**: verde significa que la exportación está activa y rojo, que está desactivada.
* **Nombre**: el nombre de la configuración de exportación.
* **Tipo de documento**: el tipo de documento para el que está configurada la exportación.
* **Suborganización**: se indica si la exportación está limitada a una suborganización.
* **Método de exportación**: adónde se envía el documento (por ejemplo, Infor, IDM, SFTP).
* **Acciones**: editar, eliminar o activar/desactivar la configuración.

### Reglas para las exportaciones activas

Para cada tipo de documento dentro de una organización o suborganización:

* Solo puede haber **una exportación Infor activa**.
* Solo puede haber **una exportación no Infor activa** (por ejemplo, Webhook o SFTP).

Puede tener a la vez una exportación Infor activa y una exportación no Infor activa para el mismo tipo de documento. También puede configurar exportaciones distintas para distintas suborganizaciones; por ejemplo, una exportación Infor para la Sub-Org A y otra para la Sub-Org B.

## Activación desde la pantalla de edición

Una configuración existente tiene un interruptor **Activo** en el pie de su pantalla de edición, justo al lado de **Guardar**.

1. Abra la configuración para editarla (**Editar**).
2. Ponga el interruptor **Activo** en el estado que quiera y seleccione **Guardar**.

DocBits activa o desactiva entonces la configuración con la misma comprobación que usa la lista: si ya hay otra configuración activa para el mismo tipo de documento, la activación se rechaza. Guardar el formulario ya no cambia por sí solo el estado guardado; el interruptor del pie y el estado que muestra la lista siempre coinciden.

<figure><img src="../../../.gitbook/assets/core2163-export-edit-active-toggle-es.png" alt="Pantalla de edición de una configuración de exportación con el interruptor Activo en el pie entre Cancelar y Guardar"><figcaption><p>El interruptor Activo junto a Guardar en la pantalla de edición de la configuración de exportación.</p></figcaption></figure>

## Crear una nueva exportación

1. Seleccione **Nuevo**.
2. Seleccione el **Tipo de exportación** (véase la tabla siguiente).
3. Rellene los campos comunes y los campos específicos del tipo de exportación.
4. Guarde la configuración.

<figure><img src="../../../.gitbook/assets/s150-export_create_new_button-es.png" alt="El formulario de una nueva configuración de exportación con su información básica"><figcaption><p>El formulario de una nueva configuración de exportación.</p></figcaption></figure>

## ¿Qué tipo de exportación necesito?

| Tipo de exportación | Úselo cuando |
| --- | --- |
| **Webhook** | Un sistema suyo acepta documentos mediante una URL HTTP. |
| **SFTP** | Entrega archivos en un servidor SFTP, opcionalmente transformados con un archivo XSLT. |
| **SMB** | Entrega archivos en un recurso compartido de red de Windows, opcionalmente transformados con un archivo de mapeo JPL. |
| **Infor Export to SFTP** | Envía la salida de mapeo de Infor (IDM y BOD) a una carpeta SFTP. |
| **Infor IDM** | Archiva documentos en Infor IDM. |
| **Infor ION** | Envía documentos a Infor mediante ION como BOD. |
| **Infor IDM + ION BOD** | Archiva en IDM y envía un BOD mediante ION en una sola configuración. |
| **Infor IDM + LN** | Archiva en IDM y contabiliza en Infor ERP (LN) para CloudSuite. |
| **Infor IDM + M3** | Archiva en IDM y contabiliza en Infor M3 para CloudSuite. |
| **Infor IDM + M3 (toml)** | Como el anterior, pero el mapeo de M3 es un archivo TOML (por ejemplo, creado con el gestor de reglas). |

## Campos comunes

Estos campos existen en todos los tipos de exportación:

| Campo | Descripción |
| --- | --- |
| **Title** | Nombre de la configuración de exportación, que se muestra en la lista de exportaciones. |
| **Sub-Organization** (opcional) | Si está vacío, la exportación se aplica a la organización principal. Si se selecciona, se aplica solo a esa suborganización. |
| **Document Type** | El tipo de documento al que se aplica esta exportación. |

## Campos por tipo de exportación

### Webhook

<figure><img src="../../../.gitbook/assets/prior-t006-es.png" alt="Configuración de exportación Webhook"><figcaption><p>Configuración de exportación Webhook</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **Export URL** | La URL de destino a la que se envía el documento. |

### SFTP

<figure><img src="../../../.gitbook/assets/prior-t007-es.png" alt="Configuración de exportación SFTP"><figcaption><p>Configuración de exportación SFTP</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **Username** | Nombre de usuario del servidor SFTP. |
| **Password** | Contraseña de la cuenta SFTP. La cuenta necesita acceso de escritura a la carpeta. |
| **Server URL** | Nombre de host o dirección IP del servidor SFTP. |
| **Port** | Puerto del servidor SFTP. |
| **Folder** | Ruta del servidor a la que se cargan los documentos (por ejemplo, `/incoming/invoices/`). La carpeta debe existir y permitir la escritura. |
| **XSLT File (opcional)** | Transforma el formato de exportación predeterminado de DocBits. Úselo solo si el sistema receptor necesita una estructura distinta. Déjelo vacío si el formato predeterminado es suficiente. |

**Ajustes avanzados**

| Ajuste | Descripción |
| --- | --- |
| **Filename Export Mode** | Si el archivo exportado conserva su nombre de archivo original o se renombra con el ID de documento de DocBits. |
| **Include Document History** | Si está activado, el archivo exportado incluye el historial del documento, basado en los logs disponibles en el panel. |

<figure><img src="../../../.gitbook/assets/prior-u016-es.png" alt="Opciones avanzadas de la exportación SFTP"><figcaption><p>Opciones avanzadas de la exportación SFTP.</p></figcaption></figure>

### Infor Export to SFTP

<figure><img src="../../../.gitbook/assets/prior-u017-es.png" alt="Configuración de Infor Export to SFTP"><figcaption><p>Configuración de Infor Export to SFTP</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **IDM Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. Consulte la [guía de mapeo de IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. Consulte la [guía de mapeo de BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Folder** | Ruta del servidor a la que se cargan los documentos (por ejemplo, `/incoming/invoices/`). La carpeta debe existir y permitir la escritura. |

### SMB

<figure><img src="../../../.gitbook/assets/prior-u018-es.png" alt="Configuración de exportación SMB"><figcaption><p>Configuración de exportación SMB</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **Username** | Nombre de usuario del recurso compartido SMB. |
| **Password** | Contraseña de la autenticación SMB. |
| **Server URL** | Dirección del servidor SMB. |
| **Port** | Puerto del recurso compartido SMB. |
| **Folder** | Ruta de carpeta dentro del recurso compartido donde se guardan los documentos (por ejemplo, `/incoming/invoices/`). La carpeta debe existir y permitir la escritura. |
| **JPL Mapping File (opcional)** | Transforma los datos exportados antes de escribirlos en el recurso compartido. Úselo solo si los datos deben ajustarse a un formato externo o a las expectativas del sistema. Déjelo vacío si no hace falta ninguna transformación. |

### Infor IDM

<figure><img src="../../../.gitbook/assets/prior-u019-es.png" alt="Configuración de exportación Infor IDM"><figcaption><p>Configuración de exportación Infor IDM</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. |
| **IDM Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. Consulte la [guía de mapeo de IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selecciónelo para Infor CloudSuite. On-Prem: selecciónelo si Infor está alojado por su cuenta. |

### Infor ION

<figure><img src="../../../.gitbook/assets/prior-u020-es.png" alt="Configuración de exportación Infor ION"><figcaption><p>Configuración de exportación Infor ION</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. |
| **BOD Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. Consulte la [guía de mapeo de BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selecciónelo para Infor CloudSuite. On-Prem: selecciónelo si Infor está alojado por su cuenta. |

### Infor IDM + ION BOD

<figure><img src="../../../.gitbook/assets/prior-u021-es.png" alt="Configuración de exportación Infor IDM + ION BOD"><figcaption><p>Configuración de exportación Infor IDM + ION BOD</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. |
| **IDM Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. Consulte la [guía de mapeo de IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. Consulte la [guía de mapeo de BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selecciónelo para Infor CloudSuite. On-Prem: selecciónelo si Infor está alojado por su cuenta. |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../.gitbook/assets/prior-u022-es.png" alt="Configuración de exportación Infor IDM + LN"><figcaption><p>Configuración de exportación Infor IDM + LN</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. |
| **IDM Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. Consulte la [guía de mapeo de IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **LN Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. Consulte el [ejemplo de mapeo de LN](../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/). |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../.gitbook/assets/prior-u023-es.png" alt="Configuración de exportación Infor IDM + M3"><figcaption><p>Configuración de exportación Infor IDM + M3</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. |
| **IDM Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. Consulte la [guía de mapeo de IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. Consulte el [ejemplo de mapeo de M3](../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md). |

### Infor IDM + M3 (toml) (CloudSuite)

[Exportar a M3 con un mapeo TOML](../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md)

<figure><img src="../../../.gitbook/assets/prior-u024-es.png" alt="Configuración de exportación Infor IDM + M3 con TOML"><figcaption><p>Configuración de exportación Infor IDM + M3 con TOML</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. |
| **IDM Mapping File** | Seleccione un archivo de mapeo del administrador de archivos. Consulte la [guía de mapeo de IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 toml Mapping File** | Seleccione un archivo de mapeo del administrador de archivos o use la opción **Select TOML** para usar un archivo TOML creado con el gestor de reglas. Consulte la [guía del gestor de reglas](rule-manager/). |

## Videotutorial: Configurar y probar la exportación al ERP

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/es.mp4" %}
Configurar y probar la exportación al ERP
{% endembed %}

[Ver con subtítulos y capítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/es.html)

El vídeo utiliza una configuración de prueba propia con facturas sintéticas y un receptor de prueba que no realiza ninguna contabilización en un ERP de producción. Algunas etiquetas nativas del producto pueden permanecer en otro idioma; se conservan los identificadores técnicos de los campos.

### Pasos que muestra el vídeo

1. En la configuración de exportación, compruebe el tipo de documento, la organización y el tipo de exportación. El ejemplo utiliza una exportación Generic API en la nube. Las credenciales (JSON) y el mapeo de campos TOML son archivos separados.
2. Suba el archivo de mapeo TOML corregido y guarde la configuración. Vuelva a abrirla para confirmar que el cambio se ha guardado.
3. Vuelva a la factura cuya exportación ha fallado y reinicie la exportación una sola vez. Espere a que termine el procesamiento; que se acepte la solicitud no demuestra por sí solo que la transmisión haya sido correcta.
4. Compruebe que DocBits muestra la factura como finalizada y que el justificante de recepción del receptor coincide con la factura (número de factura, proveedor, importe, moneda).

<figure><img src="../../../.gitbook/assets/admin-configuration-es-recovery-export-v1.png" alt="Configuración de exportación limitada al tipo de documento de formación"><figcaption><p>Configuración de exportación limitada al tipo de documento de formación.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/admin-receipt-es-recovery-export-v1.png" alt="Justificante de recepción en el receptor de pruebas; sin contabilización en el ERP"><figcaption><p>Justificante de recepción en el receptor de pruebas. Un justificante confirma la transmisión, no una contabilización en el ERP.</p></figcaption></figure>

## Facturas para Infor LN y CSD

Consulte las guías de [Infor LN](../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md), [Infor CSD](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) y la [lista de verificación](../../../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md). Seleccione la interfaz y el mapping acordados para el ERP de destino.
