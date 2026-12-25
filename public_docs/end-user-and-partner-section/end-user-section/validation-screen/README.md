# Pantalla de Validación

[Videoteca](../../../video-library.md) · Usuarios · 1:41 · [Capítulos y subtítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/es.html) · [Transcripción](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/es.txt)

Compare el texto OCR con el original y localice la regla que marcó el campo.

[Su primera factura en 15 minutos](../../../practice/first-invoice.md) · [Comprobación de campos de cabecera: de dónde vienen los datos](header-field-check.md) · [Registros de ejecución de reglas](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

## Corregir y guardar una factura como revisora

Compare la factura original con los campos y sus tres líneas, corrija el número, guarde y recargue para comprobar el valor almacenado. La grabación utiliza una factura electrónica sintética y una cuenta de revisión normal. Guardar esta corrección es distinto del entrenamiento de extracción, la aprobación y la exportación.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/es.mp4" %}

[Ver con subtítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/es.html)

## Revisar una factura y completar su comprobación

Sigue una factura desde el panel hasta su entrega al siguiente paso: compara proveedor, fechas, número, importes y moneda con el original y consulta un aviso de campo obligatorio. Selecciona el número directamente en el documento, confirma su asociación y conserva la regla de extracción con **Guardar reglas**. En este ejemplo, la factura revisada se envía después para su aprobación. Las acciones disponibles dependen de tus permisos y del proceso de tu empresa.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-review-customer/v2/es.mp4" %}

## Abrir y utilizar la pantalla de validación

Abre un documento desde el panel. En la **Validación de campos**, compara los campos editables con el documento original mostrado al lado. El tipo de documento y el diseño configurado determinan los campos, tablas y botones disponibles. Mueve el separador para dar más espacio a los campos o al documento.

Utiliza los controles de página para documentos de varias páginas y el zoom para leer texto pequeño. Las flechas inferiores cambian de documento; son distintas de los controles de página.

### Origen del documento

Comprueba el **Origen del documento** antes de revisar fechas e importes. Determina cómo se interpretan sus formatos; no traduce el documento ni cambia el idioma de la interfaz. Elige el origen correspondiente al documento y compara los valores con el original.

Al cambiar el origen se abre un diálogo de confirmación. Si continúas, se reinicia el procesamiento del documento. Cuando termine, revisa los valores extraídos de nuevo.

## Corregir un campo y enseñar a DocBits dónde leerlo

Si el número de factura no se ha leído correctamente:

1. Selecciona el campo **Número de factura**.
2. Haz doble clic en el número completo del original o selecciona el área que lo contiene.
3. Revisa el campo propuesto y confirma la asociación con la marca de verificación cuando se solicite.
4. Comprueba el valor y el área de origen resaltada. Repite la selección si el número está incompleto o corresponde a otro campo.
5. Guarda el documento. Para conservar el aprendizaje de extracción, utiliza también **Guardar reglas** y confirma el diálogo.

<figure><img src="../../../.gitbook/assets/validation-source-selection-es-2026.png" alt="El número seleccionado en el original y su asociación al campo. Confirma la asociación antes de guardar la regla."><figcaption><p>El número seleccionado en el original y su asociación al campo. Confirma la asociación antes de guardar la regla.</p></figcaption></figure>

{% hint style="info" %}
Escribir un valor de reemplazo corrige este documento, pero no crea la asociación al área de origen necesaria para este aprendizaje. Selecciona el valor en el original, confirma la asociación y guarda la regla para reutilizarla en documentos que DocBits asigne al mismo layout. Normalmente proceden del mismo proveedor. Este aprendizaje a partir de la imagen no está disponible para documentos leídos directamente como datos de factura electrónica.
{% endhint %}

### Los botones de la ventana emergente del valor del campo

Al seleccionar un área del documento se abre una pequeña ventana emergente con botones redondos sobre la selección. Pasa el cursor sobre un botón para leer qué hace: eliminar el valor extraído, borrarlo o confirmar la asignación. La información sobre herramientas aparece tras una breve pausa y utiliza el mismo texto que el nombre accesible del botón.

## Guardar, conservar las reglas y continuar

| Acción | Resultado |
| --- | --- |
| **Guardar** — disquete encima de los campos | Guarda los cambios del documento actual. Por sí sola no lo aprueba ni lo exporta. |
| **Guardar reglas** | Conserva reglas de extracción basadas en el documento y sus asociaciones al original. Es distinto de guardar los valores. |
| **Exportar**, aprobación u otra acción configurada | Envía el documento al siguiente paso configurado tras los controles pertinentes. La acción y el estado resultante dependen del proceso y de tus permisos. |

En el vídeo, la factura revisada se envía para su aprobación. Un botón **Exportar** no garantiza que la factura ya haya llegado al ERP de destino. Comprueba su nuevo estado en el panel y los posibles errores de procesamiento.

## Campos obligatorios y mensajes de validación

Un borde rojo o un icono de aviso llama la atención sobre un campo. Lee su mensaje: puede faltar un valor obligatorio, ser necesario revisar la extracción o haber fallado un control configurado. Que un valor sea visible no demuestra por sí solo que sea válido.

Compara proveedor, número, fechas, importes y moneda con el original. Para los totales, revisa los campos de cabecera afectados y las líneas correspondientes. Corrige la causa indicada antes de continuar.

Algunos mensajes proceden de una regla con la gravedad **Advertencia**. No desaparecen por sí solos: selecciona **Reconocer** bajo el campo para confirmar el valor y el mensaje se sustituye por **Entendido. Cambiar el valor vuelve a preguntar.** Si modificas el valor después, la advertencia vuelve y tienes que confirmarla de nuevo. Un campo que muestra un error estricto debe corregirse: no hay botón para él.

Si solo las advertencias impiden guardar o exportar, la pantalla muestra el texto de advertencia del campo en un aviso ámbar con el botón **Reconocer**, y se desplaza hasta ese campo. El mismo botón confirma de una vez todos los campos advertidos, como el enlace bajo un campo. Un error real sigue generando el mensaje rojo **Uno o más campos necesitan validación.**

Los controles dependen del tipo de documento y de la configuración de la organización; consulta [Comprobaciones automáticas](automatic-checks-on-the-validation-screen.md).

## Utilizar el asistente

El botón **Asistente** situado encima de los campos muestra los problemas de validación pendientes. Ábrelo y utiliza **Ir al campo** para revisar el campo afectado. Las preguntas y sugerencias IA dependen de su activación para la organización y de tus permisos. Si no están disponibles, lee el aviso del panel. Las sugerencias cambian el formulario: revísalas y guarda el documento para conservar los cambios.

## Seleccionar datos maestros

Los campos con una búsqueda configurada pueden consultar proveedores, pedidos u otros datos maestros. Abre la búsqueda del campo, filtra los resultados y selecciona el registro correcto. La selección puede rellenar varios campos relacionados: revísalos también. Estos valores proceden de los datos maestros y pueden diferir del texto impreso. Consulta [Datos difusos](fuzzy-data.md).

### Campos de solo lectura

Un campo de solo lectura no ofrece el control de búsqueda. El modo de solo lectura puede deberse a un documento bloqueado, a tus permisos de campo o a la propia configuración del campo. Ese campo conserva el valor que le escribe una regla o el diseño; comprueba ese valor en lugar de volver a buscarlo.

## Líneas de factura en la pantalla de validación: revisar la tabla extraída <a id="review-line-items"></a>

La tabla de la pantalla de validación muestra las líneas de factura que DocBits ha leído del documento. Compara filas, descripciones, cantidades, precios e importes con el original.

<figure><img src="../../../.gitbook/assets/ai-table-overview-es.png" alt="Área de la tabla con las pestañas TABLA AI EXTRAÍDA y TABLA EXTRAÍDA y cuatro líneas"><figcaption><p>El área de la tabla: arriba las pestañas, debajo los encabezados de columna y una fila por línea.</p></figcaption></figure>

### Pestañas encima de la tabla

* **TABLA AI EXTRAÍDA:** la tabla que ha leído la IA. Se abre primero cuando el documento tiene una tabla de IA. Si la pestaña aparece atenuada con el tooltip *IA de Tabla Desactivada: Se está utilizando una tabla entrenada personalizada.*, este documento no tiene tabla de IA: o bien la generaron las reglas guardadas, o bien la IA no devolvió ninguna.
* **TABLA EXTRAÍDA:** la tabla clásica de las reglas de tabla entrenadas.
* **Número de pedido:** las líneas de un pedido, si el diseño incluye la tabla de pedidos.

Las pestañas que aparecen dependen de los métodos de extracción activados y del diseño. Una pestaña vacía o ausente no explica por sí sola un problema de extracción; consulta [¿Qué ruta de extracción se usó?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).

### Corregir la tabla con la barra de herramientas

Haz clic en una celda para cambiar su valor. En la tabla de IA, la **x** al inicio de una fila elimina la fila. Los iconos de la tabla están en la barra inferior de la pantalla; pasa el cursor por encima de un icono para leer su nombre.

| Icono (tooltip) | Uso | Disponible |
| --- | --- | --- |
| **Ir a la vista de extracción de tabla** | Abrir el entrenamiento de tablas de este documento. | Siempre |
| **Añadir columnas vacías** | Añadir columnas configuradas que la IA no ha rellenado, para escribir los valores. | Tabla de IA |
| **Mostrar columnas no asignadas** / **Ocultar columnas no asignadas** | Mostrar u ocultar las columnas que no están asignadas a una columna configurada. | Cualquier tabla |
| **Extracción de la tabla de bloque para este proveedor** | Desactivar la extracción de tablas para el layout de este documento. También vacía su tabla. | Siempre |
| **Eliminar tabla** | Vaciar la tabla en el editor. | Tabla de IA |
| **Agregar nueva columna de tabla** | Añadir una columna propia. | Tabla de IA, solo administradores |
| **Añadir nueva fila de tabla** | Añadir una fila vacía. | Tabla de IA |
| **Ignorar validación de tabla** | Ignorar las comprobaciones de tabla de este documento. | Siempre |
| **Restaurar columna de tabla** | Recuperar las columnas eliminadas. | Tabla de IA |

Si la extracción de tablas está desactivada para el layout, la barra muestra *La extracción de tabla está deshabilitada* y el icono **Desbloquear proveedor** en lugar de estos iconos.

Estos cambios afectan al documento actual; guárdalo para conservarlos. El entrenamiento reutilizable de tablas, las etiquetas de IA y el entrenamiento de cabeceras son operaciones distintas. Consulta [Columnas y correcciones](../ai-table/columns-and-corrections.md), [Etiquetas de tablas IA](../ai-table/ai-table-tags.md) y [Entrenamiento de tablas](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md). Para que la IA vuelva a leer la tabla, consulta [Volver a extraer la tabla AI](../ai-table/README.md#re-extract-the-ai-table).

### Símbolos de la tabla

* **Signo de exclamación rojo en una celda o al inicio de una fila:** un valor o la fila no supera una comprobación. Pasa el cursor por encima para leer el mensaje.
* **Marca verde o triángulo de advertencia en una celda:** la búsqueda ha encontrado o no un registro coincidente en los datos maestros.
* **Símbolo pequeño junto al nombre de una columna en la tabla de IA:** indica cómo ha asignado la IA la columna. Solo lo ves si tienes acceso a los análisis.
* **Entrenamiento aplicado** o **Ningún entrenamiento aplicado** debajo de la tabla de IA: indica si la última ejecución usó un entrenamiento guardado.

### Qué bloquea la aprobación

La tabla retiene el documento en estos casos:

* Una columna obligatoria está vacía en una fila, o no se ha confirmado una celda que requiere confirmación.
* Una fecha, un número o un importe no se puede interpretar como tal.
* El total de línea no coincide con la cantidad, el precio unitario, los cargos y el descuento.
* Una columna con datos no está asignada mientras se muestran las columnas no asignadas. Asigna la columna u oculta las columnas no asignadas.

Si la suma de los totales de línea difiere del importe neto de la cabecera, una advertencia puede retener el documento hasta que selecciones **Reconocer**.

**Ignorar validación de tabla** permite que este documento pase sin las comprobaciones de tabla. Un administrador puede hacer lo mismo para todo un tipo de documento con **Saltar validación de tabla** en los ajustes del tipo de documento. Los mensajes pueden seguir apareciendo en las filas y las comprobaciones de cabecera se mantienen. Consulta los mensajes y cómo resolverlos en [Solución de problemas de extracción de tablas](../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md).

Antes de aplicar otra extracción de IA, lee la confirmación: las asociaciones existentes con pedidos pueden eliminarse y habrá que rehacerlas.

## Visor y colaboración

Pasa el cursor sobre un icono para leer su nombre. Algunas herramientas dependen de módulos, tipos de documento o permisos.

| Herramienta | Uso |
| --- | --- |
| **Gafas de aumento** y zoom | Examinar detalles pequeños del original. |
| **Abra la imagen en la nueva ventana** | Mostrar la misma imagen en otra ventana, por ejemplo en un segundo monitor. La interfaz la identifica como función de Chrome. |
| **Atajos de teclado** | Abrir la ayuda; consulta [Atajos de teclado](keyboard-shortcuts.md). |
| **Tareas** | Crear y seguir trabajo interno asignado a una persona o grupo. |
| **Actividad** | Consultar las actividades registradas del documento. |
| **Historial de aprobaciones** | Consultar aprobaciones y rechazos cuando la función esté activada. |
| **Modo de anotación** | Añadir notas al documento si las anotaciones están activadas. |
| **Merge / add pages** | Combinar documentos o añadir páginas que falten mediante el diálogo disponible. Revisar las páginas seleccionadas antes de confirmar. |
| **Vista de OCR** | Consultar texto ya reconocido. Abrirla no inicia otra extracción OCR. No está disponible para ciertos documentos electrónicos. |
| **Crear billete** | Preparar una solicitud de soporte con el contexto del documento y la descripción del problema. Las tareas internas se gestionan aparte. |
| **Documento Script Logs** | Consultar mensajes de los scripts del documento si el módulo está activado. Es un visor de registros, no un editor de scripts. |

## Más opciones y ajustes de administración

En las facturas, **Más opciones → Flujo de documentos** abre el recorrido de procesamiento. Según permisos y configuración, el menú también puede incluir división de documentos, acceso a la plantilla de diseño y ajustes de extracción para el layout de este documento.

**Utilice E-Text si está disponible**, **Utilizar extracción estructurada (IA)** y **Modelo de IA** son ajustes de extracción para el layout que DocBits ha reconocido en este documento, no correcciones normales de campos. Solo los administradores autorizados pueden modificarlos. Sigue la confirmación de reinicio cuando sea necesario volver a procesar el documento. Una plantilla de diseño configura el formulario de validación; no modifica el diseño impreso de la factura. Consulta [Modelo IA por proveedor](supplier-specific-ai-model-for-field-and-table-extraction.md).

## Si no puedes editar o continuar

Lee el motivo mostrado: el documento puede estar bloqueado, ser de solo lectura, estar en otro estado o tener restricciones por tu rol. Resuelve los mensajes y consulta a la persona responsable o al administrador sobre acceso y configuración. Si el error persiste, consulta [Solución de problemas](troubleshooting/README.md) o prepara un ticket con el documento y el mensaje exacto.

Para organizar las páginas, consulta [Dividir un PDF y organizar sus páginas](../dashboard/manual-pdf-splitting.md).
