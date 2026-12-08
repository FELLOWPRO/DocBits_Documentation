# Importar

## Descripción general

Use **Import** para configurar cómo llegan los documentos a DocBits automáticamente, sin carga manual: desde un servidor FTP/SFTP, desde un buzón conectado o por correo electrónico a la dirección entrante de DocBits. Para crear una conexión se necesita una cuenta de administrador. Compruebe la organización y el entorno actuales antes de introducir los datos de conexión.

| Si sus documentos... | Use |
| --- | --- |
| se depositan como archivos en un servidor FTP, FTPS o SFTP | [FTP Import](#ftp-import) |
| llegan a un buzón de su propiedad (IMAP o Microsoft 365) | [Email Import](#email-import) |
| pueden enviarse sin más a una dirección de DocBits por remitentes aprobados | [Inbound Emails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-settings-overview-es-20261109.png" alt="Página de ajustes Import con la lista FTP Import y la lista Email Import, cada una con su propio botón New"><figcaption><p>La página Import: la lista FTP Import y la lista Email Import, cada una con su propio botón <strong>New</strong>.</p></figcaption></figure>

## Cómo acceder

1. Vaya a **Settings** → **Document Processing** → **Import**.
2. Despliegue la sección necesaria. **FTP Import** y **Email Import** tienen cada una su propio botón **New**. La sección **Inbound Emails** solo se muestra cuando la opción Inbound Emails está habilitada para su organización (véase [Inbound Emails](#inbound-emails)).

## View import flow

El botón **View import flow**, en la esquina superior derecha, abre **Settings** → **System & Administration** → **Infrastructure** en la pestaña **Import channels**. Ofrece una vista general de solo lectura de sus carpetas FTP y buzones de correo configurados, incluido si cada uno está activo. El botón **Edit** de esa página le devuelve a esta. Véase [Infraestructura](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-overview-en-20261030.png" alt="Tabla FTP Import con el botón New y columnas para tipo, servidor, nombre de usuario, puerto, suborganización y directorio"><figcaption><p>Use New en FTP Import para añadir una conexión de servidor. En este ejemplo, las filas de conexiones existentes están ocultas.</p></figcaption></figure>

### Requisitos

* Un servidor FTP, FTPS o SFTP accesible por el servicio de importación.
* La dirección del servidor, el protocolo, el puerto, el nombre de usuario y la contraseña facilitados por su administrador.
* Un directorio de importación y, si se requiere archivado, un directorio de archivo aprobado.

### Añadir nueva conexión

Haga clic en **New** en **FTP Import**. La conexión se crea en un asistente de tres pasos (**Server Configuration**, **Options**, **Config**). Use **Next** y **Back** para moverse entre los pasos; **Save** solo está disponible en el último paso. Los campos obligatorios están marcados con un asterisco. **Cancel** o el icono de cierre abandonan el asistente sin guardar.

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-blank-form-en-20261030.png" alt="Asistente de nueva conexión FTP con SFTP, puerto 22 y campos de directorio"><figcaption><p>El asistente de conexión FTP. Los campos de contraseña y de clave API están ocultos; este ejemplo no se ha guardado.</p></figcaption></figure>

**Paso 1: Server Configuration**

* **Type**: el protocolo de transferencia (**FTP**, **FTPS** o **SFTP**). Valor predeterminado: **SFTP**. Elija el protocolo que exija su proveedor del servidor. El FTP simple envía los datos sin cifrar, así que use SFTP o FTPS siempre que el servidor lo admita.
* **Port**: valor predeterminado **22** (el puerto SFTP estándar). Cámbielo cuando su servidor use otro puerto, por ejemplo el puerto FTP habitual 21 o el puerto FTPS 990. El asistente muestra un **Connection Tip** con esta orientación.
* **Server name**: nombre de host o dirección del servidor.
* **Username** y **Password**: el inicio de sesión de la cuenta técnica en el servidor. Use una cuenta dedicada que solo vea la carpeta de importación.
* **Ignore certificate** (solo para **FTP** y **FTPS**): omite la comprobación del certificado de seguridad del servidor. Valor predeterminado: desactivado. Actívelo solo para un servidor con un certificado autofirmado en el que confíe; elimina la protección frente a un servidor suplantado.

**Paso 2: Options**

* **Primary Directory**: el directorio base del servidor.
* **Import Directory**: la carpeta que lee DocBits. La lista de carpetas se carga desde el servidor, por lo que solo está disponible una vez guardada la conexión. Guarde la conexión y abra después **Edit** para seleccionar la carpeta.
* **Include Subfolder Files**: lee también los archivos de las subcarpetas. Valor predeterminado: desactivado.
* **After Import** decide qué ocurre con un archivo una vez importado. Las dos opciones se excluyen entre sí:
  * **Archive after Import** mueve el archivo a un **Archive directory** que usted selecciona. Recomendado, porque siempre puede comprobar el original. Con **Include Subfolder Files** activado, el directorio de archivo no debe estar dentro de la carpeta de importación; de lo contrario, el asistente muestra un error.
  * **Delete after Import** elimina el archivo del servidor y muestra una advertencia. Úselo solo cuando el sistema de origen conserve su propia copia, porque después el archivo no se puede recuperar del servidor.
  * Si ninguna está activada, los archivos permanecen donde están.
* **Document Type**: el tipo de documento asignado a los archivos importados.
* **File name matching patterns**: limita qué nombres de archivo se importan. Déjelo vacío para tener en cuenta todos los archivos.
* **Retry interval (min)** y **Retry duration (hours)**: con qué frecuencia y durante cuánto tiempo DocBits reintenta una conexión que falla. Valores predeterminados: **60** minutos y **48** horas. Valores permitidos: de 5 a 1440 minutos y de 1 a 168 horas. Cuando transcurre la duración de reintento sin éxito, DocBits desactiva la conexión automáticamente y, al abrirla de nuevo, muestra un aviso con el último error de conexión.
* **Notification emails (comma-separated)**: direcciones a las que se notifican los problemas de conexión, por ejemplo la desactivación automática. Las direcciones no válidas se rechazan al guardar.

**Paso 3: Config**

* **Sub-Organizations**: asigna los documentos importados a una suborganización.
* **API Key**: la clave de suscripción de aplicación existente de su organización. El icono del ojo la muestra u oculta; **Copy** la copia al portapapeles. Estos controles no crean una clave nueva. Manténgala confidencial; no la incluya en capturas de pantalla ni en mensajes de soporte.
* En una conexión ya guardada, el paso 3 ofrece además **Test connection** (comprueba ahora el inicio de sesión) e **Import** (inicia una importación de inmediato; úselo de forma deliberada).

Haga clic en **Save** para crear la conexión. En el menú **Actions** de la fila guardada, elija **Activate** cuando las importaciones estén autorizadas a ejecutarse.

### FTP Import Log

El botón de registro junto a **New** en **FTP Import** abre el **Import Log** de todas las conexiones FTP. Enumera cada archivo con su estado (**Completed**, **Failed** o en curso), el paso alcanzado, el nombre del archivo, la ruta de origen y de destino, la conexión (configuración) a la que pertenece, la hora de creación y el error, si lo hay. Use el filtro de estado y el campo de búsqueda para acotar la lista. Compruebe la columna de errores antes de reintentar una importación.

### Acciones para FTP

El menú **Actions** de la conexión guardada ofrece:

* **Test connection**: contacta con el servidor configurado para comprobar la conexión.
* **Connection Logs**: inspeccione los intentos de conexión y los errores.
* **Import Log**: muestra los archivos importados de esta conexión.
* **Activate/Deactivate**: habilita o detiene el procesamiento automático de esta conexión.
* **Edit**: cambia su configuración.
* **Delete**: elimina la conexión.

Las pruebas, la activación, la edición y la eliminación afectan a una conexión real. Verifique la fila y la organización seleccionadas antes de usarlas.

## Email Import

Un buzón conectado es distinto de la dirección de correo entrante de DocBits que se describe en [Inbound Emails](#inbound-emails). Elija el método que se ajuste a su proceso.

La lista muestra, por conexión, el nombre de usuario, la dirección de correo, la dirección de correo compartida, el protocolo, el cifrado, las suborganizaciones, la carpeta, el enrutamiento de documentos, quién la modificó por última vez (**Updated By**) y cuándo (**Last Modified On**). El texto introductorio enlaza con más información en el sitio web de DocBits.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-overview-en-20261030.png" alt="Tabla Email Import con New, el icono del registro de importación y columnas de configuración del buzón"><figcaption><p>Use New para una conexión de buzón o el icono de registro para revisar las importaciones. En este ejemplo, las filas de conexiones existentes y el enlace informativo están ocultos.</p></figcaption></figure>

{% hint style="warning" %}
**Note**: Solo se importarán documentos con los siguientes tipos de archivo.
{% endhint %}

* `.pdf`
* `.tiff` / `.tif`
* `.eml`
* `.dat`
* `.xml`
* `.edi`
* `.purchaseorder`

{% hint style="info" %}
**Cómo se reconocen los archivos adjuntos**

Además de las extensiones de archivo indicadas arriba, DocBits también identifica un documento por su **contenido real** (firma de archivo), no solo por el tipo de contenido declarado por el sistema de correo emisor. Esto es relevante en los correos **reenviados**: los servidores y pasarelas de correo intermedios suelen reetiquetar un archivo adjunto con un tipo genérico (`application/octet-stream`) en lugar de, por ejemplo, `application/pdf` o `application/xml`. DocBits sigue reconociendo e importando estos archivos adjuntos correctamente.

* Los mensajes **`.eml` reenviados** y los archivos adjuntos **`winmail.dat`** (TNEF) de Outlook se descomprimen y los documentos que contienen se importan.
* **Codificación XML:** cuando una factura XML se reetiqueta con un tipo genérico (`application/octet-stream`), DocBits la reconoce por su declaración `<?xml`, tolerando una marca de orden de bytes (BOM) inicial **UTF-8** o **UTF-16** (LE/BE); actualmente solo estas codificaciones BOM se detectan automáticamente a partir del contenido. Un archivo adjunto que conserva un nombre de archivo `.xml` se importa independientemente de su codificación.
* **Ignorados:** las imágenes en línea que viajan en un correo (logotipos de firma o gráficos incrustados: PNG, JPG, GIF, BMP) se omiten de forma silenciosa y **no** se cuentan como importaciones fallidas.

Si un archivo adjunto no se puede importar y la opción **“Reply to this email if import can not be done”** está habilitada para la dirección de entrada, se notifica a la dirección de respuesta configurada.
{% endhint %}

### Añadir nueva conexión IMAP

1. Haga clic en **New** en **Email Import** y seleccione **IMAP** en **Protocol**.
2. En **Email Server Setup**, introduzca el nombre del servidor, el puerto, el cifrado (**SSL** o **TLS**), el nombre de usuario, la dirección de correo y la contraseña. Use los valores que exija su proveedor de correo; el puerto 993 es el habitual para IMAP sobre SSL, pero debe coincidir con su proveedor.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="Email Server Setup de IMAP con protocolo, servidor, puerto, cifrado, credenciales de cuenta y Next"><figcaption><p>Complete los campos necesarios de servidor y cuenta antes de Next. El área de contraseña está oculta; en este ejemplo no se han enviado credenciales de buzón.</p></figcaption></figure>

El icono de copia junto a **Password** copia al portapapeles la contraseña introducida. **Cancel** o el icono de cierre abandonan este asistente de conexión nueva sin guardarla.

3. Haga clic en **Next** para abrir **Options**. Elija si desea **Merge attached documents** o **Block duplicate filename import**. **Email Notification** habilita un correo de confirmación tras la importación; actívelo solo cuando ese comportamiento sea el deseado.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="Paso Options de IMAP con Merge attached documents, filtrado de nombres de archivo duplicados, Email Notification, Back y Next"><figcaption><p>Options separa el comportamiento de importación de la notificación por correo. En este ejemplo sin guardar, ambas casillas y el conmutador de notificación están desactivados.</p></figcaption></figure>

4. Haga clic en **Next** para abrir **Config**. Seleccione las **Sub-Organizations** necesarias, revise la **API Key** existente, defina el destinatario de los errores de importación y compruebe **Document Routing**. Despliegue **Advanced Settings** solo cuando el proceso necesite opciones adicionales.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="Paso Config de IMAP con organización, clave API oculta, notificaciones de error, Document Routing, Advanced Settings y Save"><figcaption><p>Config reúne la asignación de organización, la clave existente, las notificaciones de error y el enrutamiento. La clave está oculta y no se ha usado Save.</p></figcaption></figure>

En **Config**, el icono del ojo muestra u oculta la **API Key** existente, y **Copy** la copia al portapapeles. Ninguno de los dos controles genera una clave nueva.

5. Haga clic en **Save** cuando la configuración esté lista. A continuación, use **Activate** en el menú **Actions** de la conexión guardada para iniciar el procesamiento automático.

En una conexión IMAP guardada, **Edit** ofrece opciones de carpeta y de tratamiento posterior a la importación. Seleccione la carpeta de origen y la carpeta de destino de los correos movidos solo después de crear la conexión y de que se puedan cargar las carpetas disponibles.

### Acciones para IMAP

El menú **Actions** de la conexión guardada ofrece **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** y **Delete**. La prueba de conexión contacta con el buzón configurado; la activación habilita el procesamiento. Revise los registros antes de reintentar una importación fallida.

### Añadir nueva conexión OAuth Office365

1. Haga clic en **New** en **Email Import** y seleccione **OAuth Office365** en **Protocol**. Para una aplicación de inquilino gestionada por el administrador, seleccione **OAuth Office365 - Tenant** y siga [O365 Tenant](o365-tenant.md).
2. Revise **Document Routing** antes de la autenticación.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="Configuración de OAuth Office365 con Document Routing y el botón Authenticate antes de la autenticación de Microsoft"><figcaption><p>Seleccione la ruta antes de Authenticate. Esta vista es anterior al inicio de sesión; no se ha iniciado ninguna autenticación de Microsoft.</p></figcaption></figure>

3. Haga clic en **Authenticate** cuando la conexión del buzón esté autorizada. Complete el inicio de sesión de Microsoft con código de dispositivo usando el código que muestra DocBits y, después, vuelva y seleccione **Finish Authentication**.
4. Tras la autenticación, revise las opciones de organización, carpeta, buzón compartido, carpeta de destino y notificación de errores que se ofrecen para la conexión. Use **Next** para continuar a **Config** cuando esté disponible y, a continuación, guarde los ajustes deseados.
5. Active la conexión guardada cuando deban ejecutarse importaciones automáticas. **Import**, cuando se ofrece para una conexión guardada, inicia una importación real; úselo de forma deliberada.

### Acciones para OAuth Office365

El menú **Actions** de la conexión guardada ofrece **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** y **Delete**. La desactivación detiene el procesamiento automático; la eliminación suprime la configuración.

### Import Log

Use el icono de registro en la esquina superior derecha de **Email Import** para revisar las importaciones de todas las conexiones de buzón configuradas. Use la acción **Import Log** de una fila guardada para esa conexión. Inspeccione el asunto, el remitente, el estado y los detalles de error disponibles antes de decidir si desea reintentar.

## Inbound Emails

Inbound Emails es la forma más sencilla de recibir documentos: cada organización tiene su propia dirección de recepción de DocBits y cualquier persona que usted apruebe puede enviarle documentos. No hace falta iniciar sesión en ningún buzón. Es independiente de las conexiones de buzón anteriores.

La sección **Inbound Emails** solo se muestra cuando la opción Inbound Emails está activada para su organización. Un administrador puede habilitarla en los ajustes de módulo de la organización (**Document Integration**); si no ve la sección, consulte a su administrador o al soporte de DocBits.

* **Info / E-Mail**: la dirección de recepción de la organización y el entorno actuales. El icono de copia la copia. Use exactamente la dirección que se muestra aquí.
* **Senders**: actívelo para restringir la dirección a remitentes aprobados. Los correos de un remitente no aprobado se rechazan y aparecen como errores en el registro. Use **Add new** para incluir otro remitente aprobado y, opcionalmente, asignar una suborganización. Elimine una fila con su botón de eliminar.
* **Receiver**: actívelo para introducir una dirección de receptor para esta organización. El campo de dirección no debe estar vacío cuando el conmutador está activado.
* **Notify sender** y **Notify sender on receipt**: conmutadores para los mensajes automáticos al remitente (el segundo, al recibir el correo). Ambos están desactivados de forma predeterminada en una configuración nueva; actívelos solo cuando los remitentes deban recibir correos automáticos.
* **Notify error recipients**: cuando está activado, introduzca las direcciones a las que se informa de las importaciones fallidas.
* **Save** guarda la configuración. Añadir una fila o cambiar un conmutador por sí solo no la guarda. **Logs** abre el registro de correos entrantes.

En el registro, **Errors** muestra solo los mensajes fallidos, **Inbound** y **Outbound** seleccionan la dirección de los mensajes y el campo de búsqueda acota la lista. Despliegue una fila con su chevron para ver cada archivo adjunto con su estado, el documento creado y el motivo de un fallo. El icono de copia junto al identificador de seguimiento copia ese identificador para la resolución de problemas. **Original email**, cuando está disponible para una fila de entrada, descarga el mensaje original seleccionado como archivo `.eml`; no reintenta la importación.

<figure><img src="../../../../.gitbook/assets/admin-save-en-accounting-email-v1.png" alt="Remitente permitido guardado con las notificaciones desactivadas"><figcaption><p>Remitente permitido guardado con las notificaciones desactivadas</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-error-en-accounting-email-v1.png" alt="Importación fallida con adjunto, motivo e identificador de seguimiento"><figcaption><p>Importación fallida con adjunto, motivo e identificador de seguimiento</p></figcaption></figure>

## Videotutorial: Inbox de correo y resolución de errores

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/es.mp4" %}
Inbox de correo y resolución de errores
{% endembed %}

[Ver con subtítulos y navegación por capítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/es.html)

El vídeo muestra la dirección entrante de DocBits (distinta de un buzón conectado). Puntos clave:

* Compruebe la dirección de recepción mostrada. Pertenece exactamente a esta organización y a su entorno; utilice la dirección que se muestra allí.
* Restrinja la Inbox a los remitentes aprobados, guarde y vuelva a abrir el ajuste para confirmar que se ha conservado la lista de remitentes.
* En el registro, compruebe el asunto, el remitente y el archivo adjunto; después abra el documento creado y compare el nombre del archivo, el número de factura, el proveedor y el importe. Una importación correcta no dice nada sobre una aprobación ni sobre una contabilización en el ERP.
* Ante un mensaje rechazado, busque en el registro de entrada con el filtro de errores. Los detalles indican la causa (por ejemplo, un remitente no aprobado). Compruebe la lista de remitentes y, ante errores técnicos, entregue al soporte el identificador de seguimiento y el mensaje de error en lugar de desencadenar la importación varias veces.
