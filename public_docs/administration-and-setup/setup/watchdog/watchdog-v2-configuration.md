# Configuración de WatchDog

**Configuración V2 anterior y configuración V3 actual**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part1/v1/es.mp4" %}

**Importar un archivo V2 y crear una configuración de importación**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part2/v1/es.mp4" %}

**Mapeo BOD, solapamientos y ajustes de exportación**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part3/v1/es.mp4" %}

**Cómo WatchDog obtiene y recarga la configuración**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-configuration-management-part4/v1/es.mp4" %}

Abra **Ajustes → Sistema y administración → Watchdog**. La interfaz actual tiene cuatro pestañas: **General**, **Configuraciones**, **Registros** y **Plantillas XSLT**. El estado del servicio está en General y las exportaciones se gestionan desde Configuraciones.

<figure><img src="../../../.gitbook/assets/watchdog-configuration-es.svg" alt="Configuración de WatchDog: funciones de las cuatro pestañas."><figcaption><p>Configuración de WatchDog: funciones de las cuatro pestañas.</p></figcaption></figure>

## 1. General: servicio, descarga y conexión

**La idea, la pestaña General y los comandos**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part1/v1/es.mp4" %}

**Reinicio, actualización y cómo viajan los comandos**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part2/v1/es.mp4" %}

**Reglas de seguridad, archivos de reinicio y registro de auditoría**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-remote-management-part3/v1/es.mp4" %}

**De dónde vienen las actualizaciones y el canal de publicación**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part1/v1/es.mp4" %}

**Actualizaciones automáticas y manuales, paso a paso**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part2/v1/es.mp4" %}

**Comprobación de estado, reversión y tras la actualización**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-auto-update-part3/v1/es.mp4" %}

Consulte el estado de conexión y la información de versión disponible. Esta pestaña también ofrece la descarga y las instrucciones de configuración para el entorno actual. Un estado **Desconectado** no acredita una instalación correcta.

<figure><img src="../../../.gitbook/assets/site-complete-watchdog-general-safe-es.png" alt="Vista General de WatchDog con las cuatro pestañas actuales y el estado Desconectado del entorno de prueba. Los comandos con la clave de API y la ruta de instalación están ocultos. Esta imagen no acredita una instalación ni una conexión correcta."><figcaption><p>Vista General de WatchDog con las cuatro pestañas actuales y el estado Desconectado del entorno de prueba. Los comandos con la clave de API y la ruta de instalación están ocultos. Esta imagen no acredita una instalación ni una conexión correcta.</p></figcaption></figure>

Descargue el ejecutable correspondiente a su entorno y utilice una clave de API autorizada de su organización. Ejecute el comando en un Símbolo del sistema de administrador, sustituyendo el marcador de posición:

```powershell
WatchDog.exe -api YOUR_API_KEY
```

No publique claves ni comandos que las contengan. La programación de actualización se ajusta en General; revise las opciones de su versión antes de elegir la frecuencia.

## 2. Configuraciones: importación y exportación

La pestaña reúne las configuraciones de importación y exportación. Los recuentos y estados que aparecen corresponden a su organización; no son valores predeterminados del producto.

<figure><img src="../../../.gitbook/assets/site-complete-watchdog-configurations-es.png" alt="Pestaña Configuraciones con las acciones Nueva configuración de importación y Nueva configuración de exportación. Las listas contienen configuraciones existentes; sus nombres y valores están ocultos."><figcaption><p>Pestaña Configuraciones con las acciones Nueva configuración de importación y Nueva configuración de exportación. Las listas contienen configuraciones existentes; sus nombres y valores están ocultos.</p></figcaption></figure>

### 2.1 Nueva configuración de importación

**Configurar una importación y cómo WatchDog detecta los archivos**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part1/v1/es.mp4" %}

**Archivos completos, reintentos y tipos de archivo**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part2/v1/es.mp4" %}

**Archivos Infor BOD y adónde van después**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part3/v1/es.mp4" %}

**Comprobaciones de carpetas y resumen**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-import-part4/v1/es.mp4" %}

Abra **Nueva configuración de importación** y elija la acción para crear una configuración nueva. El formulario inicial permite indicar el nombre, la suborganización, el tipo de documento y las rutas de vigilancia y éxito. Las opciones globales de los selectores tienen un alcance distinto de seleccionar una suborganización o un tipo concreto: compruebe ese alcance antes de guardar.

<figure><img src="../../../.gitbook/assets/site-complete-watchdog-import-dialog-es.png" alt="Formulario inicial de importación con Nombre de la configuración y las rutas de vigilancia y éxito. El título Nueva configuración Importar es la redacción actual de la interfaz. Las rutas visibles son ejemplos del formulario; no se guardó una configuración."><figcaption><p>Formulario inicial de importación con Nombre de la configuración y las rutas de vigilancia y éxito. El título Nueva configuración Importar es la redacción actual de la interfaz. Las rutas visibles son ejemplos del formulario; no se guardó una configuración.</p></figcaption></figure>

| Campo | Uso |
| --- | --- |
| Nombre de la configuración | Identifica esta configuración en la lista. |
| Suborganización | Limita el ámbito cuando se selecciona una suborganización. |
| Tipo de Documento | Define qué tipo de documento corresponde a la importación. |
| Ruta de la carpeta de vigilancia | Carpeta donde WatchDog busca los archivos entrantes. |
| Ruta de la carpeta de éxito | Destino de los archivos importados correctamente. |

Las rutas `C:\WatchDog\import` y `C:\WatchDog\success` del formulario son ejemplos. Las carpetas deben existir y la cuenta del servicio debe tener los permisos adecuados. El título **Nueva configuración Importar** es la redacción que muestra actualmente la interfaz; se refiere al formulario de importación.

### 2.2 Nueva configuración de exportación

**Bases de la exportación: encontrar trabajo y asignar configuraciones**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part1/v1/es.mp4" %}

**Exportaciones a carpeta y a Infor**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part2/v1/es.mp4" %}

**Exportaciones GLS840MI y API REST**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part3/v1/es.mp4" %}

**Estado de la exportación y resumen**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-file-export-part4/v1/es.mp4" %}

**Nueva configuración de exportación** abre el asistente de ajustes de exportación. Empiece por **Información básica**: título, ámbito de suborganización, **Tipo de Documento** y método del selector **Exportar**.

<figure><img src="../../../.gitbook/assets/site-complete-watchdog-export-draft-es.png" alt="Primer paso de una nueva exportación: Información básica, Título de configuración, Tipo de Documento y selector Exportar. Los campos posteriores dependen del método elegido. No se seleccionó un método ni se guardó el borrador."><figcaption><p>Primer paso de una nueva exportación: Información básica, Título de configuración, Tipo de Documento y selector Exportar. Los campos posteriores dependen del método elegido. No se seleccionó un método ni se guardó el borrador.</p></figcaption></figure>

El tipo de documento (`doc_type`) es obligatorio para una configuración de exportación. Los campos siguientes dependen del método elegido; la carpeta de destino, la transformación XSLT o las credenciales no se introducen necesariamente en este primer paso. Revise el destino y el ámbito antes de guardar.

Entre los métodos de integración se encuentran la carpeta local (`Folder`/`watcher`), Infor IDM, Infor BOD, ION API, GLS840MI y REST API. Son nombres técnicos. Su disponibilidad y sus campos dependen de la configuración y versión del entorno. Infor BOD requiere un BOD y un flujo adecuados para el sistema de destino; elegirlo no convierte automáticamente un documento para cualquier ERP. En una integración REST, compruebe el contrato de la API y su autenticación específica.

Opciones como **Barcode Divider** o **DocBits Operator** pertenecen a su configuración correspondiente; no son pestañas adicionales de WatchDog.

## 3. Registros: diagnóstico

**Heartbeat y la tarjeta de estado**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part1/v1/es.mp4" %}

**Registros locales y qué se envía a DocBits**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part2/v1/es.mp4" %}

**Detección de fallos, alertas y la pestaña Registros**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-monitoring-logging-part3/v1/es.mp4" %}

Use **Nivel de registro**, **Intervalo de tiempo** y la búsqueda para acotar los registros disponibles. El intervalo seleccionado se aplica a esta consulta, no establece una regla universal de retención.

<figure><img src="../../../.gitbook/assets/site-complete-watchdog-logs-es.png" alt="Pestaña Registros con Nivel de registro, Intervalo de tiempo y búsqueda. El intervalo visible pertenece a esta consulta; los datos de los registros están ocultos y no acreditan una conexión correcta del servicio."><figcaption><p>Pestaña Registros con Nivel de registro, Intervalo de tiempo y búsqueda. El intervalo visible pertenece a esta consulta; los datos de los registros están ocultos y no acreditan una conexión correcta del servicio.</p></figcaption></figure>

Los identificadores técnicos de eventos pueden aparecer en los mensajes: `FILE_IMPORT_STARTED`, `FILE_IMPORT_COMPLETED`, `FILE_IMPORT_FAILED`, `EXPORT_STARTED`, `EXPORT_COMPLETED`, `EXPORT_FAILED`, `FOLDER_VALIDATION_FAILED`, `CONFIG_LOADED`, `SERVICE_RESTART_INITIATED` y `SERVICE_RESTART_COMPLETED`. Su presencia en esta referencia no significa que se haya ejecutado cada evento en su entorno. No confunda la búsqueda de texto con un selector independiente de tipo de evento.

## 4. Plantillas XSLT: gestión y editor

**Qué es una plantilla, crearla y validarla**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part1/v1/es.mp4" %}

**Análisis de campos, seguridad y entrada de la plantilla**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part2/v1/es.mp4" %}

**Asignar plantillas, proceso en la exportación y API**

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/watchdog-xslt-templates-part3/v1/es.mp4" %}

La pestaña **Plantillas XSLT** muestra las plantillas disponibles. **Nueva plantilla** abre el administrador; dentro del administrador, **Nueva plantilla** permite iniciar un editor vacío.

<figure><img src="../../../.gitbook/assets/site-complete-watchdog-templates-es.png" alt="Pestaña Plantillas XSLT con Nueva plantilla y una lista existente cuyos nombres están ocultos. No se abrió ningún menú de fila ni se ejecutó una transformación."><figcaption><p>Pestaña Plantillas XSLT con Nueva plantilla y una lista existente cuyos nombres están ocultos. No se abrió ningún menú de fila ni se ejecutó una transformación.</p></figcaption></figure>

Indique **Nombre de la plantilla** y **Contenido XSLT**. **Validar contra** selecciona el contexto para **Validar XSLT**. La validación debe evaluarse con datos y una estructura compatibles; abrir el editor o ver un botón no demuestra una transformación correcta.

<figure><img src="../../../.gitbook/assets/site-complete-watchdog-xslt-new-dialog-es.png" alt="Editor inicial sin guardar de Administrar plantillas XSLT, con Nombre de la plantilla, Contenido XSLT y Validar contra. Los nombres de las plantillas existentes están ocultos; el editor está vacío y no se ejecutó una validación."><figcaption><p>Editor inicial sin guardar de Administrar plantillas XSLT, con Nombre de la plantilla, Contenido XSLT y Validar contra. Los nombres de las plantillas existentes están ocultos; el editor está vacío y no se ejecutó una validación.</p></figcaption></figure>

Vincule la plantilla desde la configuración de exportación cuando el método lo requiera. Revise su uso antes de modificar una plantilla compartida. Las imágenes muestran los formularios iniciales; no representan una configuración guardada ni una exportación realizada.

**Guías relacionadas** · [WatchDog](README.md)
