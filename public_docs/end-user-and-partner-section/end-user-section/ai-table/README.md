# AI Table

Con AI Table puede revisar las posiciones extraídas, corregir columnas y guardar instrucciones adecuadas para el diseño de un proveedor. Elija la guía para su tarea. Structured Output tiene su propia guía de configuración, con Predeterminado/Sí/No, anulaciones, la vista previa y un ejemplo completo.

* [Ajustes y anulaciones](configuration.md)
* [Structured Output para tablas](structured-output.md)
* [Columnas y correcciones](columns-and-corrections.md)
* [Instrucciones de IA](ai-instructions.md)
* [Etiquetas de la tabla AI](ai-table-tags.md)
* [Explicar la extracción y diagnosticar](explain-extraction.md)
* [Asistente y permisos](assistant-and-permissions.md)
* [Vídeos](videos.md)

<figure><img src="../../../.gitbook/assets/anatomy-ai-table.svg" alt="Ilustración isométrica de un lector de tablas: un cabezal lector con un cartucho de instrucciones escanea la tabla de un documento, un panel de conexiones enchufa cada columna devuelta en una columna configurada, y las columnas configuradas se alzan como contenedores con un mando Use AI de tres posiciones cada una."><figcaption><p>La IA lee la tabla y devuelve columnas. Cada columna devuelta se asigna a una columna de tabla configurada (una columna devuelta sin asignación permanece oculta), cada columna configurada tiene su propio ajuste "Utilizar IA" (Predeterminado, Sí o No), y las instrucciones de IA y <strong>Guardar como entrenamiento</strong> determinan cómo se leen los siguientes documentos del diseño del proveedor.</p></figcaption></figure>

## Cuándo aparece la tabla AI

* Un administrador ha activado **Extracción de tabla de IA** (Ajustes → Procesamiento de documentos → Clasificación y extracción; consulte [Ajustes para administradores](.#settings-for-admins)). Si está desactivada, el área de la tabla muestra _La tabla AI se mostrará aquí. Habilitar en …_.
* Compruebe el texto legible o la entrada Vision seleccionada. Las reglas de tabla clásicas guardadas todavía pueden determinar la ruta efectiva de la tabla; verifique [qué ruta de extracción se usó realmente](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).
* Cada columna tiene su propia selección "Utilizar IA" de tres estados. Compruebe también el origen efectivo y las reglas guardadas para el diseño; activar Structured Output no sustituye todas las tablas basadas en reglas.

El nivel de IA que lee la tabla (Fast, Full, Nexus) se define por organización y puede sobrescribirse por layout; consulte [Modelo de IA específico del proveedor](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

## La tabla AI de un vistazo

<figure><img src="../../../.gitbook/assets/ai-table-overview-es.png" alt="Tabla AI extraída con sus encabezados de columna y cuatro filas"><figcaption><p>Las dos pestañas, la tabla AI extraída y sus encabezados de columna.</p></figcaption></figure>

* **Pestañas.** _TABLA AI EXTRAÍDA_ es lo que ha leído la IA. _TABLA EXTRAÍDA_ es la tabla clásica de las reglas entrenadas. La pestaña AI se abre por defecto cuando el documento tiene una tabla AI.
* **Encabezado de columna.** Cada columna muestra su nombre, un pequeño símbolo de **origen** (pase el cursor por encima: _IA · cartografía_, _IA · sinónimo_, etc. indican cómo ha emparejado la IA la columna), un menú de **tres puntos** y, en una columna asignada, un **botón con el nombre** en el que puede hacer clic para cambiar de qué columna se trata.
* **Botones de fila.** La **x** al inicio de una fila elimina esa fila. Haga clic con el botón derecho en una fila para _Seleccionar como costo adicional_ / _Remove as additional cost_.
* **Barra de herramientas del pie.** Los iconos de la parte inferior de la pantalla añaden u ocultan columnas y filas; consulte [Barra de herramientas del pie](columns-and-corrections.md#barra-de-herramientas-del-pie).
* **Tarjeta de instrucciones de IA** debajo de la tabla: prompt, columnas adicionales, **Cambio de prueba**, **Aplicar**, **Guardar como entrenamiento**, **Borrar**, **Exportar**; consulte [Dar instrucciones a la IA](.#give-the-ai-instructions).

{% hint style="info" %}
Los controles de columna solo funcionan cuando puede editar el documento. Si aparecen en gris, el documento es de solo lectura o está bloqueado en otra sesión. Cuando el banner rojo indica que el documento está bloqueado por su propio usuario en otra sesión, **Desbloquear** toma el bloqueo.
{% endhint %}

## Volver a extraer la tabla AI <a id="re-extract-the-ai-table"></a>

No hay un único botón para una nueva ejecución de la IA. Lo que ocurre depende de lo que cambie:

| Quiere | Use | Qué ocurre |
| --- | --- | --- |
| Que la IA lea la tabla de otra forma | **Prompt para la IA** o **Columnas adicionales para la IA** y, después, **Aplicar** | La IA vuelve a leer la tabla de este documento. |
| Cambiar la asignación de columnas, las columnas ocultas o **Extract From** | Los controles de columna | DocBits reconstruye la tabla a partir del resultado de IA guardado. No hay una nueva ejecución de la IA. |
| Ver antes el resultado | **Cambio de prueba** (aparece tras un cambio) | Muestra una comparación. No se escribe nada. |
| Extraer sin las reglas guardadas | **Borrar** en la tarjeta de instrucciones de IA | Elimina las reglas de tabla guardadas de este layout, también para los próximos documentos, y vuelve a extraer la tabla. |
| Usar otro modelo de IA, extracción estructurada o E-Text | **Más opciones** (solo administradores) | Guarda el ajuste para este layout y reinicia el documento. |
| Volver a procesar todo el documento | [Reiniciar el documento](../dashboard/row-actions.md) | Vuelve a leer todos los campos y la tabla con los ajustes actuales y el entrenamiento guardado. |

{% hint style="info" %}
**Aplicar** no inicia una nueva ejecución de la IA si el prompt y las columnas adicionales no han cambiado. También después de **Borrar** o de un reinicio, DocBits puede reutilizar una respuesta de IA guardada para este documento si el contenido, las instrucciones y los ajustes son los mismos. La tabla puede quedar entonces igual que antes.
{% endhint %}

Pasos: [Volver a extraer la tabla AI paso a paso](ai-instructions.md#re-extract-the-ai-table-step-by-step).


## Ajustes para administradores <a id="settings-for-admins"></a>

Continúe aquí: [Ajustes y anulaciones](configuration.md).

### Usar IA por columna

Continúe aquí: [Structured Output para tablas](structured-output.md).

<a id="pick-the-right-column-remap"></a>
<a id="the-three-dots-menu"></a>
<a id="footer-toolbar"></a>

## Cambiar una columna

Continúe aquí: [Columnas y correcciones](columns-and-corrections.md).

<a id="suggest-with-nexus"></a>
<a id="test-apply-save-what-each-button-does"></a>

## Dar instrucciones a la IA <a id="give-the-ai-instructions"></a>

Continúe aquí: [Instrucciones de IA](ai-instructions.md).


## Ver qué ha hecho la IA

Continúe aquí: [Explicar la extracción y diagnosticar](explain-extraction.md).


## Ejemplos prácticos

Continúe aquí: [Explicar la extracción y diagnosticar](explain-extraction.md).

<a id="suggest-a-rule-to-your-admin"></a>

## El Asistente y la tabla AI

Continúe aquí: [Asistente y permisos](assistant-and-permissions.md).


## Quién puede hacer qué

Continúe aquí: [Asistente y permisos](assistant-and-permissions.md).

<a id="1-read-the-ai-table"></a>
<a id="2-fix-a-column-and-teach-docbits"></a>
<a id="3-three-typical-problems"></a>
<a id="4-discount-tax-and-zero-quantity-lines"></a>
<a id="5-what-the-ai-already-reads-correctly"></a>
<a id="6-the-assistant-and-who-can-change-what"></a>

## Serie de vídeos

Continúe aquí: [Vídeos](videos.md).


## Vídeo para administradores: cambiar una columna

Continúe aquí: [Vídeos](videos.md).

## Páginas relacionadas

* [Etiquetas de la tabla AI](ai-table-tags.md)
* [Entrenamiento de líneas de campo / Entrenamiento de tablas](../../../administration-and-setup/setup/document-training/training-line-fields-table-training)
* [Modelo de IA específico del proveedor](../validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md)
* [¿Qué ruta de extracción se usó?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md)
* [Touchless Intelligence](../../../administration-and-setup/analytics-dashboard/touchless-intelligence)
