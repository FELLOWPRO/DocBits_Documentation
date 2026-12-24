# ¿Qué ruta de extracción se utilizó?

"¿Por qué esta tabla se ve así?" se responde averiguando *qué* hizo DocBits con este documento: reglas guardadas, la tabla AI, qué nivel de IA y dónde salió mal. Esta página es la lista de comprobación que usan soporte y los partners antes de cambiar cualquier configuración.

## 1. Mira las pestañas de la pantalla de validación

Abre el documento y mira las pestañas encima de la tabla de líneas de detalle:

| Qué ves | Ruta |
|---|---|
| Filas en la pestaña **Tabla extraída** (*Extracted table*) | Ruta basada en reglas. El proveedor tiene una tabla entrenada; las filas proceden de las reglas de coordenadas guardadas y la IA no ha intervenido (salvo en las columnas marcadas como *Usar IA*). |
| Filas en la pestaña **Tabla extraída por IA** (*AI Extracted table*), campo *Etiquetas* debajo | Ruta de IA. Ninguna regla guardada coincidió; la extracción de tablas por IA generó las filas, usando el nivel de IA de la organización o el nivel establecido para este proveedor en *More Settings* → *Modelo de IA basado en proveedor*. |
| La pestaña **TABLA AI EXTRAÍDA** aparece atenuada, tooltip *IA de Tabla Desactivada: Se está utilizando una tabla entrenada personalizada.* | Este documento no tiene tabla de IA. O bien las reglas guardadas generaron la tabla, o bien la IA no devolvió ninguna. El tooltip es el mismo en ambos casos; comprueba las filas de la otra pestaña. |
| Ninguna pestaña de tabla | Ambos ajustes de tabla están desactivados para la organización; nada extrajo la tabla. |
| *No se encuentran líneas de pedido* | La ruta se ejecutó pero no encontró filas (sin texto legible, sin tabla en la página, o las reglas no coincidieron con este diseño). |

Los campos de cabecera llevan su propio icono de origen junto al valor. El texto aparece al pasar el ratón por encima. Describe el campo de cabecera, no la tabla.

| Texto del icono | De dónde procede el valor |
|---|---|
| *Reconocido por la IA* | La IA leyó el valor en el documento. |
| *Encontrado por una regla entrenada* | DocBits aprendió el valor de un documento o una selección anterior. |
| *Regla entrenada* | Una regla de extracción guardada leyó el valor en su posición entrenada. |
| *Tomado de la factura electrónica* | El valor procede de los datos XML o EDI del documento, no se leyó en la página. |
| *Calculado a partir de otros campos* | DocBits calculó el valor. |
| *Rellenado a partir de los datos maestros* | El valor procede de los datos maestros. Un texto más concreto puede indicar la tabla de datos maestros o que el valor se tomó del pedido. |
| *No registrado* | No se guardó ningún origen para este valor. |

## 2. Comprueba la configuración del proveedor

* **Settings → Document Processing → Classification and Extraction → Modelo de IA**: la tabla debajo del selector lista todos los proveedores con un modelo o un entrenamiento almacenado. Un proveedor de esta lista con *datos de entrenamiento* tiene reglas guardadas; *restablecer los datos de entrenamiento* las elimina.
* **Settings → Document Processing → OCR Settings**: *Usar E-Text si está disponible* y *Usar datos de IA para tablas* cambian el texto que ve la extracción. Un proveedor puede sobrescribir E-Text en *More Settings* de la pantalla de validación.
* **Settings → Document Processing → Document Types → Table Columns**: indicadores de oculta, obligatoria y *Usar IA*. Una columna oculta nunca se rellena; una columna con *Usar IA* la rellena la IA incluso en proveedores con reglas.

## 3. Reproducir sin la interfaz (API / MCP)

Con acceso a la API o al MCP puedes hacer las mismas preguntas de forma programática:

| Pregunta | Herramienta |
|---|---|
| ¿Qué extrajo DocBits en total? | `get_document(doc_id)`: estado y los `extracted_data` completos con campos de cabecera y tablas. |
| ¿Esta tabla la generó la IA? | `get_extracted_tables(doc_id)`: cada tabla lleva `is_ai_table: true/false`. |
| ¿Qué dan las reglas y qué da la IA? | `get_table_extraction_report(doc_id, mode="nonai")` y de nuevo con `mode="ai"`; el informe muestra la estructura configurada, las filas extraídas y la vista previa de la página para cada ruta. Compara ambos. |
| ¿Qué ejecución generó la tabla y con qué ajustes? | `extraction_evidence` en la respuesta de `get_table_extraction_report(doc_id)`: `saved_document_runs` contiene los datos guardados con el documento, `report_runs` las ejecuciones hechas para este informe y `current_organization_policy` el ajuste actual. En documentos antiguos, `historic_evidence_available` puede ser `false`; en ese caso se desconoce la ejecución guardada. |
| ¿Cómo se extraen en general las tablas de este proveedor? | `get_table_extraction_report(supplier_number="…", scope="supplier")`, sin `doc_id`: resumen de los documentos del proveedor, que se puede limitar con `start_date`, `end_date` y `limit`. |
| ¿Qué columnas están configuradas y con qué indicadores? | `get_table_config(doc_type)` |
| ¿Influye el nivel de IA? | `compare_table_extraction_models(supplier_number, doc_id)` ejecuta Full, Fast y Nexus sobre el mismo documento del proveedor. No se guarda nada; las llamadas de IA son facturables. |
| Repetir la extracción en este documento | `extract_table_ai(doc_id)` (IA) o `restart_document(doc_id)` (todo el pipeline). |
| ¿Qué registró el pipeline para este documento? | `get_document_logs(doc_id)` |

Las herramientas del DocBits MCP se describen en [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md).

## 4. Lee los registros

Abre **Ajustes → Sistema y administración**. Según tu DocBits, el menú muestra una de estas dos páginas:

* **Registro de actividad** muestra los eventos de los servicios de DocBits. Filtra por el nombre de archivo o el ID del documento en *Buscar registros* y usa el filtro *Servicio*.
* **Actividad y auditoría** sustituye a Registro de actividad. En la pestaña *Sistema*, *Problemas con los documentos* muestra qué falló y en qué documento. Esta página no tiene búsqueda de registros ni filtro de servicio.

Si has configurado una conexión DocBits MCP, `get_document_logs(doc_id, hours=24, services="api-celery,extraction-service")` devuelve las líneas de registro de estos servicios, sea cual sea la página que muestre tu menú. Sin `hours`, solo busca en la última hora; el máximo son 168 horas.

Para una pregunta sobre tablas:

* Los pasos del documento se ejecutan en `api-celery`, la extracción de tablas en `extraction-service` y el reconocimiento de texto en los servicios cuyo nombre empieza por `ocr`. Si solo miras el servicio `api`, no los verás. El filtro *Servicio* solo muestra los servicios que registraron algo para tu organización en los últimos 30 días.
* Una ejecución normal registra, en este orden: documento recibido → OCR / E-Text → clasificación → extracción de campos → extracción de tablas (búsqueda de reglas y, si ninguna coincide, IA) → validación → cambio de estado. El paso que falta o que informa de un error es el que hay que revisar.

## 5. Decide: configuración, datos o error

| Síntoma | Causa más probable | Siguiente paso |
|---|---|---|
| Tabla correcta para el proveedor A, incorrecta para el proveedor B, mismo tipo de documento | Específico del diseño: el diseño de B no tiene reglas, o tiene reglas antiguas que ya no coinciden con él | Entrena la tabla de B una vez (o elimina las reglas de B para que la IA tome el relevo). |
| Tabla incorrecta para todos los proveedores desde una fecha concreta | Cambió un ajuste de la organización (nivel de IA, extracción estructurada, vision, columnas de tabla) | Compara los ajustes con la fecha del cambio; reinicia un documento para confirmarlo. |
| Mismo documento: ruta de reglas vacía, ruta de IA correcta | Las reglas no coinciden con esta variante del diseño | Vuelve a entrenar con este documento o elimina las reglas. |
| Mismo documento: ambas rutas vacías | Sin texto legible (escaneo sin texto OCR, PDF solo imagen) | Vista OCR en la pantalla de validación; activa E-Text si el PDF tiene capa de texto; prueba otra versión de OCR. |
| Una columna incorrecta en todas las filas, el resto bien | Asignación de columnas o indicador *Usar IA* | Configuración de Columnas de tabla; reasigna en el entrenamiento de tablas. |
| Faltan filas en los saltos de página o después de un subtotal | Diseño que la IA o las reglas no siguieron | Entrena la tabla con un documento de varias páginas; añade una etiqueta como *"la tabla continúa en la página 2"*. |
| Falta el paso de extracción en los registros, documento atascado en *running* | Infraestructura (cola de workers), no configuración | Comprueba las tareas pendientes (`get_pending_tasks_detail` a través del MCP) y contacta con soporte indicando el ID del documento. |

## Qué enviar a soporte

* ID del documento y organización
* Qué pestaña contiene las filas (Tabla extraída / Tabla extraída por IA / ninguna) y el nivel de IA en uso
* Si el proveedor tiene reglas guardadas y cuándo se guardaron por última vez
* Un documento de ejemplo en el que funciona y otro en el que no, si tienes ambos

## Páginas relacionadas

* [Solución de problemas de extracción de tablas](table-extraction-troubleshoot.md): calidad de extracción, OCR, E-Text, mensajes de la tabla
* [Entrenamiento de Campos de Línea / Tabla de Entrenamiento](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md)
* [Tabla AI](../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Registro de actividad](../../../administration-and-setup/settings/log-settings/README.md)

**¿Qué método extrajo el valor?** · [Diagnóstico](../../../practice/50-cases.md#set-6)
