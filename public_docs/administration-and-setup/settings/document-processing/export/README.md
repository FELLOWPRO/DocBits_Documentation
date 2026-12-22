# Exportar

Para la configuración y las comprobaciones de aceptación específicas de ERP, consulta la [Infor LN Integration](../../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md) y la [Infor CSD Integration](../../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md). Estas exportaciones de documentos son independientes de la [Supplier Portal export](../../supplier-setting/README.md).

Las exportaciones envían los documentos aprobados y sus datos extraídos a un sistema de destino: su ERP, un archivo como Infor IDM, un servidor de archivos o cualquier sistema que acepte un webhook. Aquí se definen una o más configuraciones de exportación por tipo de documento. La configuración que se ejecuta para un documento depende de su tipo de documento y, opcionalmente, de su suborganización.

## Dónde encontrarlo

**Settings → Document Processing → Export** (grupo **Document Processing** de la barra lateral).

<figure><img src="../../../../.gitbook/assets/s150-export_settings_menu_access-es.png" alt="The Export entry in the Document Processing group of the settings sidebar"><figcaption><p>Abre las configuraciones de exportación desde el grupo Document Processing de Settings.</p></figcaption></figure>

## La lista de exportaciones

La página Export muestra todas las exportaciones configuradas y si están activas. Cada fila muestra:

* **Status indicator**: verde significa que la exportación está activa y rojo, que está desactivada.
* **Name**: el nombre de la configuración de exportación.
* **Document Type**: el tipo de documento para el que está configurada la exportación.
* **Sub-Organization**: se indica si la exportación está limitada a una suborganización.
* **Export Method**: adónde se envía el documento (por ejemplo, Infor, IDM, SFTP).
* **Actions**: editar, eliminar o activar/desactivar la configuración.

### Reglas para las exportaciones activas

Para cada tipo de documento dentro de una organización o suborganización:

* Solo puedes tener **una exportación Infor activa**.
* Solo puedes tener **una exportación no Infor activa** (por ejemplo, Webhook o SFTP).

Puedes tener a la vez una exportación Infor activa y una exportación no Infor activa para el mismo tipo de documento. También puedes configurar exportaciones distintas para distintas suborganizaciones; por ejemplo, una exportación Infor para Sub-Org A y otra para Sub-Org B.

## Crear una nueva exportación

1. Selecciona **New**.
2. Selecciona el **Export Type** (consulta la tabla siguiente).
3. Rellena los campos comunes y los campos específicos del tipo de exportación.
4. Guarda la configuración.

<figure><img src="../../../../.gitbook/assets/s150-export_create_new_button-es.png" alt="The New export configuration form with its basic information"><figcaption><p>El formulario de una nueva configuración de exportación.</p></figcaption></figure>

## ¿Qué tipo de exportación necesito?

| Export type | Use it when |
| --- | --- |
| **Webhook** | Un sistema suyo acepta documentos mediante una URL HTTP. |
| **SFTP** | Entrega archivos a un servidor SFTP, opcionalmente transformados con un archivo XSLT. |
| **SMB** | Entrega archivos a un recurso compartido de red de Windows, opcionalmente transformados con un archivo de mapeo JPL. |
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
| **Sub-Organization** (optional) | Si está vacío, la exportación se aplica a la organización principal. Si se selecciona, se aplica solo a esa suborganización. |
| **Document Type** | El tipo de documento al que se aplica esta exportación. |

## Campos por tipo de exportación

### Webhook

<figure><img src="../../../../.gitbook/assets/prior-t006-es.png" alt="Webhook export configuration"><figcaption><p>Configuración de exportación Webhook</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **Export URL** | La URL de destino a la que se envía el documento. |

### SFTP

<figure><img src="../../../../.gitbook/assets/prior-t007-es.png" alt="SFTP export configuration"><figcaption><p>Configuración de exportación SFTP</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **Username** | Nombre de usuario del servidor SFTP. |
| **Password** | Contraseña de la cuenta SFTP. La cuenta necesita acceso de escritura a la carpeta. |
| **Server URL** | Nombre de host o dirección IP del servidor SFTP. |
| **Port** | Puerto del servidor SFTP. |
| **Folder** | Ruta del servidor en la que se cargan los documentos (por ejemplo, `/incoming/invoices/`). La carpeta debe existir y tener permisos de escritura. |
| **XSLT File (optional)** | Transforma el formato de exportación predeterminado de DocBits. Úsalo solo si el sistema receptor necesita una estructura distinta. Déjalo vacío si el formato predeterminado es suficiente. |

**Advanced settings**

| Ajuste | Descripción |
| --- | --- |
| **Filename Export Mode** | Si el archivo exportado conserva su nombre de archivo original o se renombra con el ID de documento de DocBits. |
| **Include Document History** | Si está habilitado, el archivo exportado incluye el historial del documento, basado en los registros disponibles en el Dashboard. |

<figure><img src="../../../../.gitbook/assets/prior-u016-es.png" alt="Advanced SFTP export options"><figcaption><p>Opciones avanzadas de la exportación SFTP.</p></figcaption></figure>

### Infor Export to SFTP

<figure><img src="../../../../.gitbook/assets/prior-u017-es.png" alt="Infor Export to SFTP configuration"><figcaption><p>Configuración de Infor Export to SFTP</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **IDM Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. Consulta la [guía de mapeo de IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. Consulta la [guía de mapeo de BOD](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Folder** | Ruta del servidor en la que se cargan los documentos (por ejemplo, `/incoming/invoices/`). La carpeta debe existir y tener permisos de escritura. |

### SMB

<figure><img src="../../../../.gitbook/assets/prior-u018-es.png" alt="SMB export configuration"><figcaption><p>Configuración de exportación SMB</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **Username** | Nombre de usuario del recurso compartido SMB. |
| **Password** | Contraseña para la autenticación SMB. |
| **Server URL** | Dirección del servidor SMB. |
| **Port** | Puerto del recurso compartido SMB. |
| **Folder** | Ruta de carpeta dentro del recurso compartido en la que se guardan los documentos (por ejemplo, `/incoming/invoices/`). La carpeta debe existir y tener permisos de escritura. |
| **JPL Mapping File (optional)** | Transforma los datos exportados antes de escribirlos en el recurso compartido. Úsalo solo si los datos deben coincidir con un formato externo o con las expectativas del sistema. Déjalo vacío si no hace falta ninguna transformación. |

### Infor IDM

<figure><img src="../../../../.gitbook/assets/prior-u019-es.png" alt="Infor IDM export configuration"><figcaption><p>Configuración de exportación Infor IDM</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. |
| **IDM Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. Consulta la [guía de mapeo de IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selecciónalo para Infor CloudSuite. On-Prem: selecciónalo si Infor está autoalojado. |

### Infor ION

<figure><img src="../../../../.gitbook/assets/prior-u020-es.png" alt="Infor ION export configuration"><figcaption><p>Configuración de exportación Infor ION</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. |
| **BOD Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. Consulta la [guía de mapeo de BOD](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selecciónalo para Infor CloudSuite. On-Prem: selecciónalo si Infor está autoalojado. |

### Infor IDM + ION BOD

<figure><img src="../../../../.gitbook/assets/prior-u021-es.png" alt="Infor IDM + ION BOD export configuration"><figcaption><p>Configuración de exportación Infor IDM + ION BOD</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. |
| **IDM Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. Consulta la [guía de mapeo de IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. Consulta la [guía de mapeo de BOD](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selecciónalo para Infor CloudSuite. On-Prem: selecciónalo si Infor está autoalojado. |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u022-es.png" alt="Infor IDM + LN export configuration"><figcaption><p>Configuración de exportación Infor IDM + LN</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. |
| **IDM Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. Consulta la [guía de mapeo de IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **LN Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. Consulta el [ejemplo de mapeo de LN](../../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/). |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u023-es.png" alt="Infor IDM + M3 export configuration"><figcaption><p>Configuración de exportación Infor IDM + M3</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. |
| **IDM Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. Consulta la [guía de mapeo de IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. Consulta el [ejemplo de mapeo de M3](../../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md). |

### Infor IDM + M3 (toml) (CloudSuite)

Para ver la estructura del mapeo, la configuración y la verificación, consulta la [exportación a M3 con un mapeo TOML](../../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md).

<figure><img src="../../../../.gitbook/assets/prior-u024-es.png" alt="Infor IDM + M3 export configuration with TOML"><figcaption><p>Configuración de exportación Infor IDM + M3 con TOML</p></figcaption></figure>

| Campo | Descripción |
| --- | --- |
| **ION Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. |
| **IDM Mapping File** | Selecciona un archivo de mapeo del gestor de archivos. Consulta la [guía de mapeo de IDM](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 toml Mapping File** | Selecciona un archivo de mapeo del gestor de archivos o usa la opción **Select TOML** para usar un archivo TOML creado con el gestor de reglas. Consulta la [guía del gestor de reglas](../rule-manager/). |

## Videotutorial: Configurar y probar una exportación de ERP

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/en.mp4" %}
Configurar y probar una exportación de ERP
{% endembed %}

[Ver con subtítulos y navegación por capítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/en.html)

El vídeo utiliza una configuración de prueba específica con facturas sintéticas y un receptor de pruebas que no realiza ninguna contabilización en un ERP de producción. Algunas etiquetas nativas del producto pueden permanecer en otro idioma; se conservan los identificadores técnicos de los campos.

### Pasos que muestra el vídeo

1. En la configuración de exportación, comprueba el tipo de documento, la organización y el tipo de exportación. El ejemplo utiliza una exportación de API genérica en la nube. Las credenciales (JSON) y el mapeo de campos TOML son archivos separados.
2. Sube el archivo de mapeo TOML corregido y guarda la configuración. Vuelve a abrirla para confirmar que el cambio se ha guardado.
3. Vuelve a la factura cuya exportación ha fallado y reinicia la exportación una sola vez. Espera a que termine el procesamiento; que se acepte la solicitud por sí sola no demuestra que la transferencia haya sido correcta.
4. Comprueba que DocBits muestra la factura como finalizada y que el justificante del receptor coincide con la factura (número de factura, proveedor, importe, moneda).

<figure><img src="../../../../.gitbook/assets/admin-configuration-es-recovery-export-v1.png" alt="Export configuration scoped to the training document type"><figcaption><p>Configuración de exportación limitada al tipo de documento de formación.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-receipt-es-recovery-export-v1.png" alt="Receipt at the test receiver; no ERP posting"><figcaption><p>Justificante en el receptor de pruebas. Un justificante confirma la transferencia, no una contabilización en el ERP.</p></figcaption></figure>

{% hint style="info" %}
En el vídeo, el número de factura enviado al receptor procede del campo `invoice_id` de DocBits. La prueba cubre únicamente los datos de cabecera. Las líneas de pedido y las contabilizaciones de ERP necesitan sus propias comprobaciones de negocio para cada proyecto. En proyectos reales, el sistema de destino, los permisos y la suborganización deben coincidir con el proceso previsto.
{% endhint %}
