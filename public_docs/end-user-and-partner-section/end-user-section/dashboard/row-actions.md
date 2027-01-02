---
description: "Referencia de todas las acciones de fila del panel: el icono de duplicados y cada entrada del menú Acciones, con finalidad, efecto, visibilidad y riesgos."
---

# Acciones de fila

La columna de acciones del panel contiene dos elementos por cada documento: un icono que señala posibles duplicados y el menú de tres puntos de **Acciones**. Esta página explica cada entrada: para qué sirve, qué hace exactamente con el documento, quién la ve y qué conviene tener en cuenta.

Las entradas que ve dependen de sus permisos, del estado del documento, de los ajustes de su organización y de los módulos activos. Una entrada que no se aplica a un documento no se muestra. Si falta una entrada que esperaba, compruebe primero las condiciones de la tabla siguiente y consulte después a su administrador.

<!-- screenshots pending: duplicate panel, restart workflows confirmation, workflow log panel, e-invoice download options -->

<figure><img src="../../../.gitbook/assets/row-actions-menu-0101-es.png" alt="Acciones de una factura PDF pendiente de validación" width="248"><figcaption><p>Abra el menú de tres puntos de la fila. Esta factura permite diez acciones. Las opciones de flujo de trabajo dependen de las condiciones que se indican más abajo.</p></figcaption></figure>

## Todas las entradas de un vistazo

| Entrada | Qué hace | Se muestra cuando |
| --- | --- | --- |
| Icono de duplicados (naranja) | Abre el panel de duplicados para comparar los documentos relacionados. No modifica nada. | El documento tiene posibles duplicados. |
| **Validar** | Abre el documento en la pantalla de validación. | Puede editar el documento y este no está en procesamiento, en un flujo de trabajo, reiniciándose, terminado, en estado de error ni a la espera de la confirmación de calidad. |
| **Asignar a** | Asigna el documento a un usuario o a un grupo. | Puede actualizar el documento, este no está terminado, en un flujo de trabajo, en procesamiento ni reiniciándose, y el ajuste **Asignar a** se lo permite. |
| **Flujo del documento** | Muestra los pasos de procesamiento como tarjetas numeradas. | Siempre. |
| **Descargar** | Guarda el archivo original. | Puede ver el documento y este no está en procesamiento ni reiniciándose. |
| **Descargar archivos de vista previa** | Guarda el PDF de vista previa legible de un documento electrónico. | El documento tiene un archivo de vista previa. |
| **Reiniciar** | Procesa de nuevo el documento desde el archivo original. Descarta los datos extraídos. | Administradores, o usuarios a quienes el ajuste **Reiniciar** se lo permite, según el estado. |
| **Reiniciar con páginas** | Como **Reiniciar**, pero limitado a las primeras páginas. | Igual que **Reiniciar**, pero no mientras el documento espera la confirmación de calidad. |
| **Reiniciar flujos de trabajo** | Vuelve a ejecutar los flujos de trabajo del estado actual. Conserva todos los datos. | Administradores, con los flujos de trabajo activados y solo en determinados estados. |
| **Registros de documentos** | Muestra el historial registrado del documento. | Siempre. |
| **Registros de flujo de trabajo** | Muestra las ejecuciones de flujos de trabajo del documento. | Administradores, con los flujos de trabajo activados. |
| **Registros de ejecución de reglas** | Muestra lo que hicieron las reglas con el documento. | Administradores, y el tipo de documento utiliza alguna función de reglas. |
| **Analizar** | Abre el análisis del asistente sobre el documento. | El **Validation assistant** (asistente de validación) está activado. |
| **Borrar** | Elimina el documento tras la confirmación. | Puede eliminarlo y este no está terminado, exportado, en un flujo de trabajo, en procesamiento ni reiniciándose. |

Otras entradas aparecen solo en situaciones especiales; consulte [Entradas condicionales](#entradas-condicionales).

## Mostrar facturas duplicadas (icono naranja)

**Finalidad:** averiguar si un documento ya se importó o se registró antes.

El icono naranja de duplicados aparece junto al menú de acciones de un documento que tiene posibles duplicados. Su información emergente dice **Mostrar facturas duplicadas**. Selecciónelo para abrir el panel de duplicados bajo la tabla y comparar los documentos relacionados. El icono solo muestra información y no modifica ningún documento.

Cómo detecta DocBits los duplicados se configura por tipo de documento; consulte [Detección de duplicados](../../../administration-and-setup/settings/global-settings/document-types/more-settings/duplicate-document-handling.md). El icono es un control distinto del signo de exclamación rojo situado tras el menú, que indica que el documento necesita un reinicio.

<figure><img src="../../../.gitbook/assets/row-actions-dup-0102-es.png" alt="Posible duplicado con el nombre del archivo, el número de páginas, la fecha de importación y el estado" width="661"><figcaption><p>Compara el archivo que aparece en la lista con el documento seleccionado. Un resultado por sí solo no confirma que se trate de un duplicado.</p></figcaption></figure>

## Validar

**Finalidad:** revisar y corregir el documento.

**Validar** abre el documento en la pantalla de validación, igual que al seleccionar su fila. Lo ve cuando puede editar el documento y su estado lo permite. No se ofrece para documentos en procesamiento, en un flujo de trabajo, reiniciándose, terminados, en estado de error o a la espera de la confirmación de calidad.

## Asignar a

**Finalidad:** entregar un documento a la persona o al equipo que debe procesarlo.

**Asignar a** abre un diálogo. Si lo desea, seleccione primero una suborganización, elija si el documento va a un **User** (usuario) o a un **Group** (grupo), seleccione después el usuario o el grupo y confirme. A continuación se actualiza la lista.

Ve la entrada si puede actualizar el documento, este no está terminado, en un flujo de trabajo, en procesamiento ni reiniciándose, y el ajuste **Asignar a** de su organización se lo permite: **Solo para Admin** (solo administradores, el valor predeterminado) o **Todos los usuarios**. Consulte [Ajustes del Panel](../../../administration-and-setup/settings/global-settings/dashboard/README.md).

<figure><img src="../../../.gitbook/assets/row-actions-assign-0101-es.png" alt="Selección de suborganización y destinatario" width="400"><figcaption><p>Elija un usuario o un grupo y compruebe el destinatario antes de guardar.</p></figcaption></figure>

## Flujo del documento

**Finalidad:** entender por qué pasos de procesamiento pasó un documento y dónde se ha detenido.

**Flujo del documento** está disponible para todos los documentos y abre el historial de procesamiento en su propia página, como tarjetas numeradas con módulo, estado, duración y registros de cada paso. Consulte [Flujo de documentos](document-flow.md) para saber cómo leer las tarjetas.

<figure><img src="../../../.gitbook/assets/row-actions-flow-0101-es.png" alt="Progreso de la factura en el flujo del documento" width="320"><figcaption><p>De los 15 pasos, 12 han finalizado y 3 están en espera. Por eso el progreso es del 80 %.</p></figcaption></figure>

## Descargar

**Finalidad:** recuperar el archivo original.

**Descargar** guarda el archivo original del documento. Se muestra si puede ver el documento y este no está en procesamiento ni reiniciándose. Otras entradas, como **Download ZUGFeRD**, **Download Peppol** o **Download annotated**, aparecen solo cuando el documento tiene ese formato; consulte [Entradas condicionales](#entradas-condicionales).

## Descargar archivos de vista previa

**Finalidad:** leer un documento electrónico (por ejemplo, una factura electrónica) en una forma legible para las personas.

**Descargar archivos de vista previa** guarda el PDF de vista previa legible que DocBits creó para un documento electrónico. La entrada se muestra solo para los documentos que tienen ese archivo de vista previa; los documentos escaneados o en PDF simple normalmente no lo tienen.

<figure><img src="../../../.gitbook/assets/row-actions-xml-0102-es.png" alt="Menú de acciones de una factura XML con dos opciones de descarga" width="256"><figcaption><p>«Descargar» guarda el archivo XML original. «Descargar archivos de vista previa» guarda una copia de la factura en PDF para que pueda leerla.</p></figcaption></figure>

## Reiniciar

**Finalidad:** procesar un documento de nuevo desde cero, por ejemplo después de modificar ajustes que afectan a la extracción o cuando el procesamiento terminó con un error.

**Reiniciar** procesa el documento de nuevo desde el archivo original. DocBits descarta los datos extraídos, el estado de la coincidencia con pedidos, las advertencias, la asignación de grupo y el registro de exportación del documento, y ejecuta de nuevo todo el procesamiento. Las correcciones que haya hecho no se conservan.

**Quién la ve:** los administradores, u otros usuarios si el ajuste **Reiniciar** de la organización lo permite (**Solo para Admin**, **Solo Admin y Asignado**, **Todos los usuarios**) y pueden actualizar el documento. Para los usuarios no administradores, el estado debe ser **Listo para la validación**, un estado de error o **Error de exportación**, o el documento debe estar marcado como que requiere un reinicio. Los documentos terminados no se pueden reiniciar.

**Límites:** un documento que ya se está procesando no se puede reiniciar, salvo que esté marcado como que requiere un reinicio. Si su organización bloquea los documentos terminados, un documento bloqueado es rechazado. Un documento a la espera de la confirmación de calidad solo se confirma; no se extrae de nuevo.

{% hint style="warning" %}
Reiniciar descarta los datos extraídos y sus correcciones. Revise antes los mensajes de procesamiento (consulte [Flujo de documentos](document-flow.md)) y utilice [Reiniciar flujos de trabajo](#reiniciar-flujos-de-trabajo) si solo es necesario ejecutar de nuevo los flujos de trabajo.
{% endhint %}

## Reiniciar con páginas

**Finalidad:** procesar solo las primeras páginas de un documento muy largo, o todas las páginas de un documento que quedó cortado.

**Reiniciar con páginas** hace lo mismo que **Reiniciar**, pero antes pregunta cuántas páginas procesar. Elija **Todas las páginas** para procesar el archivo completo. Si elige **Rango de**, escriba la última página en el campo derecho. La primera página siempre es la 1 y el valor predeterminado de la última es 5. Pulse **Reiniciar**. El documento se procesa de nuevo desde el archivo original, solo con las páginas hasta ese número. El límite se guarda con el documento, de modo que los reinicios simples posteriores lo conservan hasta que elija **Todas las páginas**. Los valores no válidos se rechazan.

Se aplican las mismas reglas de visibilidad que en **Reiniciar**, y la entrada no está disponible mientras el documento espera la confirmación de calidad. Se aplica la misma advertencia sobre los datos descartados.

<figure><img src="../../../.gitbook/assets/row-actions-range-0101-es.png" alt="Intervalo limitado a la primera página" width="420"><figcaption><p>El intervalo siempre empieza en la página 1. Para procesar solo esa página, escriba 1 en el campo derecho.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/row-actions-all-0101-es.png" alt="Opción de procesar todas las páginas" width="420"><figcaption><p>Seleccione todas las páginas para quitar el límite anterior en el próximo reinicio.</p></figcaption></figure>

## Reiniciar flujos de trabajo

**Finalidad:** volver a ejecutar los flujos de trabajo de un documento sin extraerlo de nuevo.

**Reiniciar flujos de trabajo** conserva los datos capturados tal como están. Se ejecutan de nuevo los flujos de trabajo que corresponden al estado actual del documento. Un diálogo de confirmación indica cuántos documentos se ven afectados; después, un mensaje informa de cuántos flujos de trabajo se iniciaron, se omitieron o fallaron. Un documento cuenta como fallido si no pudo ejecutarse ningún flujo de trabajo, por ejemplo mientras se aplica un tiempo de espera o un límite de ejecución.

Se muestra a los administradores si los flujos de trabajo están activados, y solo para documentos que esperan revisión o aprobación, fueron rechazados o están en un estado de error. Los documentos exportados se excluyen a propósito para evitar exportar dos veces. Los resultados aparecen en [Registros de flujo de trabajo](../../../administration-and-setup/workflow/workflow-logs.md).

En **Todos los flujos de trabajo coincidentes**, desmarca los flujos que no quieras reiniciar. Antes de confirmar, comprueba el número de flujos que indica el botón. Pulsa **Cancelar** para cerrar la ventana sin reiniciar ningún flujo.

<figure><img src="../../../.gitbook/assets/row-actions-bulk-0102-es.png" alt="Dos flujos seleccionados para una factura, «Aprobar factura» y «Verificar el vencimiento»" width="560"><figcaption><p>En este ejemplo, el 1 de la pregunta indica que has seleccionado un documento. El 2 del botón indica cuántos flujos de trabajo se reiniciarán.</p></figcaption></figure>

## Registros de documentos

**Finalidad:** ver qué ocurrió con un documento y quién cambió su estado.

**Registros de documentos** abre una ventana emergente con las entradas registradas (**Modificado Por/El**, **Descripción**, **Estado Anterior**, **Estado Actual**). Consulte [Registros de documentos](README.md#registros-de-documentos) en la guía del panel para conocer los detalles de la ventana. La entrada se muestra siempre.

<figure><img src="../../../.gitbook/assets/row-actions-logs-0101-es.png" alt="Encabezados del registro del documento" width="800"><figcaption><p>Compare las dos últimas columnas para ver cómo cambió el estado. Las primeras indican quién hizo el cambio, cuándo y en qué consistió.</p></figcaption></figure>

## Registros de flujo de trabajo

**Finalidad:** comprobar qué flujos de trabajo se ejecutaron para el documento y con qué resultado.

**Registros de flujo de trabajo** abre un panel lateral junto a la tabla con las ejecuciones de flujos de trabajo del documento; puede abrirse como página completa. Se muestra a los administradores cuando los flujos de trabajo están activados. Consulte [Registros de flujo de trabajo](../../../administration-and-setup/workflow/workflow-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-logs-0102-es.png" alt="Registro de una ejecución correcta de «Aprobar factura» con fecha, hora y duración" width="635"><figcaption><p>La marca verde indica que el flujo se completó correctamente. Haz clic en la flecha a la izquierda del nombre para ver los detalles de esta ejecución.</p></figcaption></figure>

## Registros de ejecución de reglas

**Finalidad:** averiguar por qué una regla de validación, de transformación o de selección de diseño se activó, cambió un valor o no hizo nada.

**Registros de ejecución de reglas** abre el registro de reglas del documento en un diálogo de pantalla completa; el documento y su tipo de documento ya están rellenados. La vista es de solo lectura. Se muestra a los administradores cuando el tipo de documento utiliza Manage Layouts, reglas de transformación o reglas de validación personalizadas. Consulte [Registros de ejecución de reglas](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-rules-0101-es.png" alt="Filtros de ejecución de reglas" width="508"><figcaption><p>Elija el tipo de regla y compruebe si se ejecutó y con qué resultado.</p></figcaption></figure>

## Analizar

**Finalidad:** obtener una explicación de cómo se procesó el documento, incluidos los tiempos.

**Analizar** abre el análisis del asistente sobre el documento en un panel junto a la tabla; en ventanas estrechas el panel se superpone a la tabla. Si selecciona **Analizar** de nuevo para el mismo documento, el análisis se inicia otra vez. La entrada está disponible cuando un administrador ha activado el **Validation assistant** (asistente de validación) en **Ajustes → Organización y Acceso → Información de la empresa → Asistentes**; consulte [Información de la empresa](../../../administration-and-setup/settings/global-settings/company-information/README.md). El mismo análisis se abre desde la ventana emergente del estado. Si no se registraron tiempos de procesamiento para el documento, el panel lo indica.

<figure><img src="../../../.gitbook/assets/row-actions-analysis-0101-es.png" alt="Duración de cada fase del procesamiento" width="380"><figcaption><p>La extracción tardó 4,46 segundos. Los tiempos de espera aparecen por separado. Algunas fases técnicas tienen nombres en inglés.</p></figcaption></figure>

## Borrar

**Finalidad:** eliminar documentos que no necesita, como cargas de prueba o duplicados.

**Borrar** elimina el documento del panel después de confirmar la advertencia **Document will be deleted** (el documento se eliminará). Necesita el permiso para eliminar el documento. Los documentos ya exportados o terminados, y los documentos que se están procesando (en procesamiento, en un flujo de trabajo, reiniciándose), no se pueden eliminar.

La eliminación marca el documento como eliminado (eliminación lógica); consulte [Caducidad de documentos](../../../administration-and-setup/settings/document-processing/documents-expiry.md) para saber cuánto tiempo se conservan los documentos eliminados. Si elimina varios documentos a la vez y algunos no se pueden eliminar, un mensaje indica los motivos.

<figure><img src="../../../.gitbook/assets/row-actions-delete-0101-es.png" alt="Confirmación antes de borrar la factura" width="473"><figcaption><p>Pulse «Cancelar» para conservar el documento.</p></figcaption></figure>

## Entradas condicionales

Estas entradas aparecen solo en situaciones especiales.

| Entrada | Se muestra cuando | Efecto |
| --- | --- | --- |
| **Download ZUGFeRD**, **Download Peppol**, **Download annotated** | Se cumplen las condiciones de **Descargar** y el documento tiene ese formato. | Guarda el archivo en ese formato. |
| **Go to export** | El documento tiene un resultado de exportación con una dirección. | Abre la dirección de exportación en una pestaña nueva del navegador. |
| **Restart export** | Puede actualizar el documento y su estado es **Error de exportación** o está marcado como que requiere un reinicio. | Inicia de nuevo la exportación. |
| **Retry failed export** | Estado **Error de exportación**. | Repite la exportación solo para los destinos que fallaron. |
| **Return to validation** | Es administrador y la opción de la organización **Regresar a Validación (Documentos Exportados)** está activada. | Devuelve a validación un documento exportado. |
| **Unarchive** | El documento está archivado y puede actualizarlo. | Restaura el documento desde el archivo. |
| **Export history** | El estado es **Error de exportación**, **Terminado** o **Exportado**. | Muestra los intentos de exportación del documento. |

Antes de repetir una exportación varias veces, lea primero el error de exportación; la causa suele estar en la asignación (mapeo) o en el sistema receptor.

## Páginas relacionadas

* [Panel](README.md)
* [Estado del documento](document-status.md)
* [Flujo de documentos](document-flow.md)
