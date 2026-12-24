# DocBits MCP

El puesto no otorga permisos. Necesita acceso a la configuración y el asistente habilitado. En el documento, el asistente de validación explica los campos que bloquean el proceso. MCP usa los permisos de la cuenta conectada.

[Ejemplos](examples.md) · [50 casos prácticos por tarea](../../practice/50-cases.md) · [Asistente de configuración](../../administration-and-setup/settings/settings-assistant/README.md)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/docbits-mcp-admin/v1/es.mp4" %}

DocBits expone un servidor de **Model Context Protocol (MCP)** que permite a los asistentes de IA trabajar con sus documentos, la extracción, la búsqueda, los análisis y la configuración, directamente desde un chat o una sesión de programación. Cualquier cliente compatible con MCP puede conectarse: **Claude Code**, **Claude Desktop**, **Google Gemini CLI**, **OpenAI Codex** o cualquier integración personalizada.

El servidor está montado en la API de DocBits en `/v3/mcp` y está limitado a su organización: cada llamada se ejecuta con los permisos del usuario (o de la clave de API) que se conectó.

{% hint style="info" %}
**Endpoint: utilice su región (EU o US):**

- Production (EU) — `https://eu.api.docbits.com/v3/mcp`
- Production (US) — `https://us.api.docbits.com/v3/mcp`

Consulte [Setup & Configuration](setup-and-configuration.md) para ver la matriz completa de hosts y cómo iniciar sesión con OAuth.
{% endhint %}

## ¿Qué puede hacer?

Con DocBits MCP, un asistente puede, en su nombre:

- **Buscar y leer documentos**: listar, buscar (texto completo y por campos), abrir un documento y leer su estado, registros, imágenes de página y vista previa de exportación
- **Trabajar con los datos extraídos**: leer campos y tablas extraídos, corregir valores de campos, extraer tablas con IA, validar, aprobar y exportar a su ERP
- **Consultar el panel**: ejecutar consultas del panel en lenguaje natural e inspeccionar las capacidades de búsqueda
- **Obtener analíticas**: resúmenes ejecutivos, tasas de éxito, tendencias de volumen, tipos de documento principales y detalle de tareas pendientes
- **Gestionar facturas electrónicas (eDocs)**: listar tipos de documentos electrónicos, probar y verificar documentos electrónicos, gestionar atributos de extracción personalizados
- **Leer y modificar la configuración**: preferencias de la organización, tipos de documento, ajustes de campos, usuarios y caché
- **Comprobar el estado**: estado de la API y de Celery, usuario actual e información de la API

## Resumen de herramientas

DocBits MCP agrupa bastante más de un centenar de herramientas en las categorías siguientes (el número exacto crece con cada versión; su asistente lista el conjunto actual). La mayoría reflejan endpoints REST existentes de DocBits; consulte la [API Reference](../../README.md) para ver el detalle de solicitudes y respuestas. Un asistente elige automáticamente la herramienta adecuada a partir de su solicitud; las tablas son un mapa de lo que está disponible.

**Efecto** indica si una herramienta solo lee datos (*Lectura*) o puede cambiar algo (*Escritura*). Las herramientas de escritura modifican documentos, ajustes o reglas de su organización, o inician un procesamiento. **Parámetros principales** recoge los parámetros más importantes; `*` señala un parámetro obligatorio.

### Documentos y procesamiento

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `list_documents` | Lista los documentos de la organización (filtrable) | Lectura | `limit`, `skip` |
| `get_document`<br>`get_document_by_name` | Abre un documento por ID o nombre de archivo | Lectura<br>Lectura | `doc_id`\*<br>`name`\* |
| `upload_document` | Sube un documento nuevo para su procesamiento | Escritura | `file_content_base64`, `file_name`, `doc_type`, `source` |
| `get_document_status` | Estado actual del pipeline de un documento | Lectura | `doc_id`\* |
| `get_document_logs` | Entradas del registro de procesamiento de un documento | Lectura | `doc_id`\*, `hours`, `services`, `log_level`, `limit` |
| `query_org_logs` | Recorre página a página los registros de servicio de la organización | Lectura | `page` |
| `restart_document` | Vuelve a ejecutar el pipeline de procesamiento | Escritura | `doc_id`\* |
| `delete_document` | Elimina un documento | Escritura | `doc_id`\* |
| `get_pending_documents_count` | Cuántos documentos esperan validación | Lectura | – |

### Extracción y validación

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `get_extracted_fields`<br>`get_document_fields` | Lee los campos de cabecera extraídos | Lectura<br>Lectura | `doc_id`\*<br>`doc_id`\* |
| `get_document_for_validation`<br>`get_next_document` | Abre un documento tal como lo hace la pantalla de validación; obtiene el siguiente de la cola | Lectura<br>Lectura | `doc_id`\*<br>`current_doc_id`\*, `status`, `doc_type` |
| `get_page_image` | Imagen de página para comprobaciones visuales | Lectura | `doc_id`\*, `page` |
| `update_document_fields` | Corrige o establece valores de campos | Escritura | `doc_id`\*, `fields`\*, `tables` |
| `validate_document` | Ejecuta las reglas de validación de campos | Escritura | `doc_id`\* |
| `approve_document` | Aprueba un documento validado | Escritura | `doc_id`\*, `notes` |
| `validate_and_export` | Valida y después exporta al ERP | Escritura | `doc_id`\*, `ignore_field_validation_errors`, `status_after_export` |
| `get_export_preview` | Resumen de los campos de cabecera y las líneas emparejadas antes de la exportación; no es el archivo que se envía al ERP | Lectura | `doc_id`\* |

### Extracción de tablas

Todo lo que la pantalla de validación y los ajustes de columnas de tabla pueden hacer con las tablas de líneas. Las herramientas de configuración modifican los tipos de documento de la organización; las herramientas de extracción y corrección trabajan sobre un documento; las herramientas de reglas almacenan lo que DocBits aprendió para un diseño reconocido.

#### Configuración

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `list_tables` | Todas las tablas de líneas de la organización, incluidas las tablas predeterminadas heredadas | Lectura | – |
| `get_table_config` | Columnas de un tipo de documento, con los indicadores Required / Read Only / Hidden / Use AI | Lectura | `doc_type`\* |
| `create_table` | Añade una segunda tabla de líneas a un tipo de documento | Escritura | `doc_type_name`\*, `table_name`\* |
| `delete_table` | Elimina una tabla de líneas y sus columnas de un tipo de documento; las tablas predeterminadas no se pueden eliminar | Escritura | `table_id`\* |
| `add_table_column` | Añade una columna a una tabla | Escritura | `table_name`\*, `column_name`\*, `title`\*, `column_type`, `is_required`, `is_hidden` |
| `delete_table_column` | Elimina una columna de una tabla | Escritura | `column_id`\* |
| `set_ai_table_config` | Activa o desactiva la extracción de tablas y la extracción de tablas con IA para la organización y define el modo de visión (`off`, `vision`, `hybrid`, `auto`) | Escritura | `enabled`, `use_vision`, `vision_mode` |

#### Extracción

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `extract_table_ai` | Ejecuta la extracción de tablas con IA en un documento (texto o visión) | Escritura | `doc_id`\*, `table_name` |
| `extract_table_only` | Extrae la tabla sin tocar los campos de cabecera (reglas o IA) | Escritura | `doc_id`\*, `mode`, `table_name` |
| `extract_table_nonai` | Extracción basada en reglas a partir de las coordenadas que usted indique; es el primer paso de un entrenamiento de tablas mediante la API | Escritura | `doc_id`\*, `table_extraction_data`\*, `table_name` |
| `get_extracted_tables` | Lee las tablas de líneas extraídas | Lectura | `doc_id`\*, `table_name` |

#### Corrección

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `preview_ai_table_formatting` | Muestra qué haría un cambio de formato en una tabla de IA, sin guardar el documento ni una regla | Lectura | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_ai_table_formatting` | Reformatea una tabla de IA: añade instrucciones de IA, reasigna u oculta columnas | Escritura | `doc_id`\*, `data`\*, `ai_tags`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |
| `apply_table_feedback` | Aplica la corrección de un usuario a una tabla de IA o a una tabla basada en reglas | Escritura | `doc_id`\*, `table`\*, `mode`, `table_name`, `feedback`, `ai_tags` |
| `remap_table_columns` | Cambia qué columna extraída alimenta qué columna configurada; solo para tablas basadas en reglas | Escritura | `doc_id`\*, `data`\*, `table_name`, `column_mapping_indexes`, `column_origins`, `columns_to_hide` |

#### Reglas

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `list_table_rules` | Todas las reglas de tabla guardadas que se aplican a un documento | Lectura | `doc_id`\* |
| `save_table_rules` | Guarda las reglas de coordenadas de `extract_table_nonai` para el diseño reconocido | Escritura | `doc_id`\*, `tables`\*, `doc_type`\* |
| `save_table_training_rules` | Guarda la tabla final corregida como regla, para que el siguiente documento de este diseño se extraiga de la misma manera | Escritura | `doc_id`\*, `table`\*, `doc_type` |
| `delete_table_training_rules` | Elimina las reglas guardadas para el diseño del documento; el siguiente documento con ese diseño vuelve a usar la IA | Escritura | `doc_id`\* |

#### Informe

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `get_table_extraction_report` | Cómo se extrajo la tabla de un documento o las tablas de un proveedor (reglas, IA, modelo), con vista previa | Lectura | `doc_id`, `supplier_number`, `scope`, `mode`, `start_date` |
| `list_table_report_suppliers` | Proveedores para los que puede generar el informe | Lectura | `limit`, `include_configuration` |
| `explain_table_extraction` | Explica cómo obtuvo sus valores la tabla de IA de un documento: configuración, ejecución, asignación de columnas y recomendaciones | Lectura | `doc_id`\*, `table_name`, `language` |
| `compare_table_extraction_models` | Extrae un documento de un proveedor con los niveles Full, Fast y Nexus y compara las tablas; no se guarda nada y las llamadas de IA son facturables | Lectura | `supplier_number`\*, `doc_id`, `table_name`, `page` |

### Búsqueda y panel

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `search_documents`<br>`search_documents_by_name` | Búsqueda de texto completo y por nombre de archivo | Lectura<br>Lectura | `keyword`, `limit`, `raw_query`, `is_fulltext`<br>`name`\*, `limit` |
| `query_document_dashboard` | Consulta del panel en lenguaje natural | Lectura | `order_by_field`, `search`, `doc_type`, `limit` |
| `explain_document_dashboard_query` | Muestra cómo se interpretó una consulta | Lectura | `order_by_field`, `search`, `doc_type` |
| `get_search_capabilities` | Qué funciones de búsqueda tiene activadas la organización | Lectura | – |
| `diagnose_document_search` | Por qué un documento aparece o no en una búsqueda determinada, clásica frente a texto completo, lado a lado | Lectura | `doc_id`\*, `raw_query`\*, `expected_org_id`\* |
| `inspect_document_search_index` | Si un documento está presente en los índices de documento, texto y vectorial, y cuándo se escribió cada uno | Lectura | `doc_id`\*, `expected_org_id`\* |
| `get_dashboard_columns` | Lee las columnas que se muestran en el panel de documentos | Lectura | `dashboard_type`, `doc_type` |

### Touchless Intelligence

Por qué los documentos necesitan intervención humana y qué cambiar para que lo necesiten menos. Todas las herramientas de esta sección son de solo lectura excepto `touchless_apply_change`, que escribe exactamente un cambio de ajuste previsualizado.

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `touchless_get_summary` | Cuadro de mando touchless de la organización: cuántos documentos pasaron sin intervención, por período y segmento | Lectura | `period`, `doc_type` |
| `touchless_list_segments` | Valores por los que puede segmentar las cifras (proveedor, tipo de documento, …) | Lectura | `field`, `period`, `doc_type` |
| `touchless_rank_supplier_opportunities` | Proveedores ordenados según cuánto trabajo manual causan | Lectura | `period`, `limit`, `offset`, `order_by_field` |
| `touchless_diagnose_supplier` | Por qué los documentos de un proveedor se detienen para una persona | Lectura | `supplier_key`\*, `period`, `window` |
| `touchless_get_issue_cluster` | Un problema recurrente y los documentos a los que afectó | Lectura | `issue_signature`\*, `window`, `limit`, `offset` |
| `touchless_get_document_trace` | Historial touchless completo de un documento | Lectura | `doc_id`\* |
| `touchless_explain_pipeline` | En qué punto del pipeline se detuvo un documento o un clúster | Lectura | exactamente uno de `doc_id`, `issue_signature`; `window` |
| `touchless_explain_po_match`<br>`touchless_get_po_match_evidence` | Por qué la coincidencia de pedidos de compra tuvo éxito o falló, con el conjunto de reglas y el cálculo de tolerancias | Lectura<br>Lectura | exactamente uno de `doc_id`, `issue_signature`; `window`<br>`issue_signature`\*, `window` |
| `touchless_get_recommendations` | Qué cambiar, no solo qué salió mal | Lectura | `supplier_key`, `window` |
| `touchless_list_change_proposals` | Cambios de ajustes que aumentarían la tasa touchless, con la mejora esperada | Lectura | `issue_signature`, `window`, `min_lift_pp` |
| `touchless_preview_change` | Simulación de una propuesta: no se escribe nada | Lectura | `proposal_id`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_apply_change` | Aplica a la organización una propuesta previsualizada | Escritura | `proposal_id`\*, `preview_token`\*, `issue_signature`\*, `overrides`, `window` |
| `touchless_verify_change` | Qué valor aportó finalmente un cambio aplicado | Lectura | `change_id`\*, `window` |

El ciclo completo, desde encontrar un problema hasta comprobar un cambio aplicado, se describe en [Touchless MCP](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-mcp.md).

### Análisis e inteligencia empresarial

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `get_executive_summary` | KPI de alto nivel de la organización | Lectura | `period` |
| `get_success_rates` | Tasas touchless / de procesamiento directo | Lectura | `period` |
| `get_volume_trends` | Volumen de documentos a lo largo del tiempo | Lectura | `period`, `step` |
| `get_top_document_types` | Tipos de documento más frecuentes | Lectura | `period` |
| `get_pending_tasks_detail` | Detalle del trabajo pendiente | Lectura | `max_age_hours` |

### Documentos electrónicos (facturas electrónicas)

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `list_electronic_document_types` | Formatos de factura electrónica admitidos (ZUGFeRD, XRechnung, Factur-X, UBL, …) | Lectura | – |
| `test_electronic_document` | Clasifica y extrae un documento electrónico de muestra | Lectura | `file_content_base64`, `file_name`, `doc_type` |
| `verify_electronic_documents`<br>`validate_all_edocs` | Verifica la extracción de documentos electrónicos | Escritura<br>Lectura | `limit`, `fixture_filter`, `pdf_only`<br>`fixture_filter`, `limit` |
| `list_edoc_custom_attributes`<br>`create_edoc_custom_attribute` | Gestiona atributos de extracción personalizados | Lectura<br>Escritura | `electronic_document_type`\*, `doc_type_key`<br>`electronic_document_type`\*, `attribute_name`\*, `attribute_value`\*, `doc_type_key` |

### Datos maestros

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `get_supplier_invoice` | Lee los datos persistidos de la factura de proveedor (BOD) por factura, proveedor o documento | Lectura | exactamente uno de `invoice_id`, `supplier_id`, `document_id` |

### Configuración, administración y estado del sistema

| Herramienta | Descripción | Efecto | Parámetros principales |
| --- | --- | --- | --- |
| `get_preferences`<br>`get_preference`<br>`set_preference` | Lee y modifica las preferencias de la organización | Lectura<br>Lectura<br>Escritura | –<br>`key`\*<br>`key`\*, `value`\* |
| `list_document_types`<br>`get_field_settings` | Inspecciona la configuración de tipos de documento y campos | Lectura<br>Lectura | –<br>`doc_type`\*, `profile` |
| `list_users` | Lista los usuarios de la organización | Lectura | – |
| `clear_org_cache` | Borra la configuración almacenada en caché | Escritura | – |
| `check_api_health`<br>`check_celery_health` | Estado de los servicios | Lectura<br>Lectura | –<br>– |
| `get_current_user`<br>`get_api_info` | Identidad y metadatos de la API | Lectura<br>Lectura | –<br>– |

Las claves para la extracción de documentos figuran en [Claves de preferencia](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#claves-de-preferencia).

## Siguientes pasos

- [**Setup & Configuration**](setup-and-configuration.md) — conecte Claude Code, Gemini CLI o Codex (con inicio de sesión o clave de API)
- [**Examples**](examples.md) — cosas reales que los clientes piden al asistente
- [**Electronic Documents (eDocs)**](../edocs-mcp/README.md) — análisis detallado de las herramientas de eDoc: inspeccione y pruebe el procesamiento de facturas electrónicas y gestione reglas personalizadas de extracción y vista previa (mismo endpoint, mismo inicio de sesión)
- [**Workflows & Cards (DocFlow)**](docflow-mcp/README.md) — gestione flujos de trabajo avanzados y tarjetas de socios

{% hint style="info" %}
**Un único MCP para todo.** Las herramientas de eDoc y las de **Workflows & Cards (DocFlow)** se ejecutan en el **mismo** endpoint `api.docbits.com/v3/mcp` con el mismo inicio de sesión de DocBits. Las herramientas de DocFlow aparecen allí con el prefijo `docflow_` (por ejemplo, `docflow_list_workflows`); la página de DocFlow las documenta con sus nombres sin prefijo. Conectarse directamente al host de DocFlow sigue siendo posible, pero ya no es necesario.
{% endhint %}

[Configurar DocBits con Claude o Codex](configuration-with-claude-or-codex.md): conexión, prompts, vistas previas, cambios con versiones, comprobaciones y reversión.
