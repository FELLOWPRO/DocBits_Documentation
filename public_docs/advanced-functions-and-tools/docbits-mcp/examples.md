# Ejemplos

Una vez conectado DocBits MCP (consulte [Configuración e instalación](setup-and-configuration.md)), usted habla con su asistente en lenguaje natural y este elige por usted las herramientas de DocBits adecuadas. A continuación se muestran tareas reales que realizan los clientes, con el tipo de instrucción que escribiría y las herramientas que el asistente utiliza en segundo plano.

{% hint style="info" %}
Estos ejemplos funcionan igual en Claude Code, Gemini CLI y Codex: las instrucciones están en lenguaje natural, no son comandos.
{% endhint %}

## Ayuda rápida en el chat de DocBits

Abra **Ajustes** en DocBits y pulse la **bombilla**. Escriba una pregunta breve en la página correspondiente y pulse **Enter**. No necesita saber el nombre de la herramienta. Estas capturas muestran la navegación en una organización de prueba y no acreditan la ejecución de herramientas MCP.

El perfil orienta la pregunta. El chat requiere acceso a los ajustes y que el asistente esté activado. Solo los administradores de la organización pueden confirmar los cambios disponibles. Si no tiene acceso, envíe la pregunta a su administrador. El asistente de validación del documento explica los campos que bloquean el proceso y no puede cambiar la configuración.

### Cliente · faltan facturas

> ¿Dónde reviso los errores de importación FTP y el intervalo de reintentos? No muestres datos de conexión ni cambies nada.

Abra **Importar** y pregunte por los errores de FTP. Abra la configuración desde la tarjeta y revise la conexión y la última importación. La ausencia de fallos de autenticación no garantiza que la importación haya terminado correctamente.

<figure><img src="../../.gitbook/assets/mcp-assistant-a04-20261212-es.png" alt="Asistente de configuración · ¿Dónde reviso los errores de importación FTP y el intervalo de reintentos?" width="375"><figcaption><p>Asistente de configuración · ¿Dónde reviso los errores de importación FTP y el intervalo de reintentos?</p></figcaption></figure>

### Consultoría júnior · configurar notas de crédito

> ¿Dónde encuentro los ajustes de campos de las notas de crédito (CREDIT_NOTE)? Muestra el enlace sin cambiar nada.

En **Tipos de documento**, pregunte por los campos de las notas de crédito. Abra la tarjeta **Campos** y busque el grupo correspondiente antes de crear otro campo.

<figure><img src="../../.gitbook/assets/mcp-assistant-a03-20261212-es.png" alt="Asistente de configuración · ¿Dónde encuentro los ajustes de campos de las notas de crédito (CREDIT_NOTE)?" width="375"><figcaption><p>Asistente de configuración · ¿Dónde encuentro los ajustes de campos de las notas de crédito (CREDIT_NOTE)?</p></figcaption></figure>

### Consultoría sénior · comprobar una regla

> ¿Dónde está el registro de ejecución de reglas de validación personalizadas (Rule Execution Log)? Solo muestra el enlace sin cambiar nada.

Abra el registro indicado y busque la ejecución por ID de documento. Identifique la regla que marcó el campo antes de considerar un cambio.

<figure><img src="../../.gitbook/assets/mcp-assistant-u04-20261212-es.png" alt="Asistente de configuración · ¿Dónde está el registro de ejecución de reglas de validación personalizadas (Rule Execution Log)?" width="375"><figcaption><p>Asistente de configuración · ¿Dónde está el registro de ejecución de reglas de validación personalizadas (Rule Execution Log)?</p></figcaption></figure>

### Consultoría sénior · diferencias en un pedido

> ¿Dónde compruebo las tolerancias de cantidad y precio unitario para conciliar pedidos (PO Matching)? No cambies nada.

Abra los ajustes del tipo de documento. Compare las tolerancias de cantidad y precio unitario con el documento. Compruebe la unidad de medida antes de cambiar los límites.

<figure><img src="../../.gitbook/assets/mcp-assistant-s11-20261212-es.png" alt="Asistente de configuración · ¿Dónde compruebo las tolerancias de cantidad y precio unitario para conciliar pedidos (PO Matching)?" width="375"><figcaption><p>Asistente de configuración · ¿Dónde compruebo las tolerancias de cantidad y precio unitario para conciliar pedidos (PO Matching)?</p></figcaption></figure>

### Administración de la organización · cambiar la extracción de códigos QR

> Propón desactivar la extracción de códigos QR (QR_CODE_EXTRACTION). Muéstrame el cambio para confirmarlo.

Pida al asistente que muestre qué ocurriría al desactivar la extracción de códigos QR. El nombre técnico de la captura es opcional. Abrir la configuración lleva a la página. **Aplicar** abre la vista previa.

<figure><img src="../../.gitbook/assets/mcp-assistant-a02-20261212-es.png" alt="Administración de la organización · cambiar la extracción de códigos QR" width="375"><figcaption><p>Administración de la organización · cambiar la extracción de códigos QR</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/mcp-assistant-confirm-20261212-es.png" alt="Vista previa de la extracción de códigos QR para toda la organización" width="375"><figcaption><p>Vista previa de la extracción de códigos QR para toda la organización</p></figcaption></figure>

Compruebe la organización y el cambio de **Activado a Apagado**. Al cancelar, el valor se mantiene, como en este ejemplo. Confirme solo si ha revisado y aprobado el cambio. Vuelva a consultar el valor y revise el plazo para deshacerlo si se ofrece esa opción.

## Vea los ejemplos en vídeo

Consulte [DocBits MCP en la práctica](video-examples/README.md): trabajo diario, administración, planificación de Workflows e información de Infor con gráficos e informes matutinos.

## Priorizar la cola de trabajo

> *"¿Cuántos documentos están esperando validación y de qué tipos son?"*

Utiliza `get_pending_documents_count`, `get_pending_tasks_detail`, `get_top_document_types`. El asistente resume el trabajo pendiente y puede profundizar en cualquier documento.

> *"Muéstrame las facturas que han dado error hoy y dime por qué."*

Utiliza `search_documents` / `query_document_dashboard` + `get_document_logs` para encontrar los documentos con error y explicar el fallo a partir de los registros.

## Buscar e inspeccionar un documento

> *"Abre la factura INV-2026-00231 y muestra los campos extraídos y las líneas."*

Utiliza `get_document_by_name`, `get_extracted_fields`, `get_extracted_tables`. El asistente devuelve los datos de cabecera y la tabla, y puede obtener la imagen de la página con `get_page_image` si desea ver el origen.

> *"Busca todos los documentos del proveedor 'ACME GmbH' del mes pasado por más de €10,000."*

Utiliza `search_documents` / `query_document_dashboard` con filtros por campo.

## Corregir y aprobar

> *"En el documento 84213, establece el número de orden de compra en 4500098123 y la fecha de vencimiento en 2026-07-15, y luego valídalo."*

Utiliza `update_document_fields` y después `validate_document`. El asistente informa de los errores de validación para que pueda corregirlos.

> *"Valida y exporta el documento 84213 al ERP, pero muéstrame primero la vista previa de la exportación."*

Utiliza `get_export_preview` y, una vez que usted lo confirma, `validate_and_export`.

## Corregir una extracción de tabla

> *"A la tabla de líneas de este albarán de entrega le faltan dos filas; vuelve a extraerla con IA, oculta la columna *Charges* y conserva esto para los próximos albaranes con este diseño."*

Utiliza `extract_table_ai` para volver a ejecutar la tabla de IA en el documento, `apply_ai_table_formatting` para ocultar la columna y `save_table_training_rules` para guardar el resultado para el diseño reconocido; el siguiente albarán de entrega con ese diseño se extrae de la misma manera. `get_extracted_tables` muestra la tabla final. Resulta útil en documentos en los que la extracción basada en reglas omitió filas.

## Analítica e informes

> *"Dame un resumen ejecutivo de este mes: tendencia de volumen, tasa de procesamiento sin intervención y los 5 principales tipos de documento."*

Utiliza `get_executive_summary`, `get_volume_trends`, `get_success_rates`, `get_top_document_types`. Ideal para una actualización rápida para la dirección sin abrir el panel.

## Facturación electrónica (eDocs)

> *"¿Qué formatos de factura electrónica tenemos activados y se extrae correctamente este archivo ZUGFeRD?"*

Utiliza `list_electronic_document_types` + `test_electronic_document` y, después, `verify_electronic_documents` para confirmar los campos extraídos.

## Cambios de configuración

> *"Activa la extracción de códigos QR para nuestra organización y confirma que la preferencia está establecida."*

Utiliza `set_preference` (que borra la caché automáticamente) + `get_preference` para confirmar. Las claves para la extracción de documentos figuran en [Claves de preferencia](../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md#claves-de-preferencia).

> *"Enumera nuestros tipos de documento y muestra los ajustes de campo de 'Invoice'."*

Utiliza `list_document_types` + `get_field_settings`.

## Comprobar la configuración y diagnosticar problemas con MCP

Consulte las herramientas que ofrece su conexión. La disponibilidad depende de la versión, los permisos y los módulos activos. Las capturas muestran dónde comprobar los resultados en DocBits. Confirme cada cambio por separado, incluso al deshacerlo.

### ¿Qué tipos de documento cambiarían?

> Muestra la configuración de los abonos y una vista previa de los cambios. Espera mi autorización.

![Tipos de documento con controles independientes para la activación y la extracción](../../.gitbook/assets/doctypes-activation-20261207-es.png)

Compruebe la fila y el control. Si cambia el valor actual, solicite otra vista previa.

| Tarea|Herramientas MCP |
| --- | --- |
| Buscar un ajuste|`find_setting` busca ajustes. `run_config_checks` comprueba la configuración. `search_docs` consulta la ayuda pública. |
| Cambiar un valor|`apply_setting` genera la vista previa. Tras la autorización, `confirm_setting_change` guarda el valor. `undo_setting_change` restaura el valor anterior. |
| Modificar ajustes relacionados|Revise el alcance con `preview_settings_action`. Confirme con `confirm_settings_action` y use `undo_settings_action` si se autoriza deshacer el cambio. |

### ¿Por qué faltan importaciones?

> Compara los fallos de correo y FTP sin revelar los datos de conexión ni modificar nada.

![Opciones de importación FTP para seleccionar archivos y programar reintentos](../../.gitbook/assets/import-ftp-wizard-options-20261207-es.png)

Revise el patrón de nombres y el intervalo entre reintentos. El resumen de conexión omite las rutas y los patrones.

| Tarea|Herramientas MCP |
| --- | --- |
| Comprobar orígenes|`read_import_email` enumera los buzones. `read_import_ftp` muestra el estado de FTP y los intentos fallidos. Compare ambos con la última importación correcta. |

### ¿Por qué se ha marcado un campo?

> Muestra los resultados guardados de esta factura. Prueba una regla sin guardar cambios.

![Registro de ejecución de reglas con filtros de documento y resultado](../../.gitbook/assets/rule-execution-logs-page-20261207-es.png)

En NOVA, busque la ejecución por el ID del documento. Que una regla esté activa no demuestra que se haya ejecutado.

| Tarea|Herramientas MCP |
| --- | --- |
| Revisar resultados|`list_validation_rules` enumera las reglas del tipo de documento. `explain_document_rules` explica los resultados guardados. |
| Probar una regla|Pase `document_id` y una de las opciones `rule_id` o `rule` a `test_validation_rule`. Revise las propuestas de mejora por separado con `list_improvement_requests`. |

### ¿Por qué no se ha conciliado el pedido?

> Comprueba si llegó el pedido y muestra las diferencias recurrentes de este proveedor. Mantén las tolerancias actuales.

![Ajustes del pedido con tolerancias de cantidad y precio unitario](../../.gitbook/assets/doc-type-settings-po-card-20261207-es.png)

Compruebe la unidad de medida antes de plantearse aumentar la tolerancia.

| Tarea|Herramientas MCP |
| --- | --- |
| Comprobar la importación|`get_po_sync_status` busca el número exacto del pedido. `read_po_matching` muestra los ajustes actuales de conciliación. |
| Detectar patrones|`touchless_get_po_match_patterns` utiliza `supplier_key` para analizar los fallos de conciliación automática que se resolvieron manualmente en los últimos 90 días. |

## Estado y diagnóstico

> *"¿Están bien ahora mismo la API de DocBits y el worker de procesamiento? ¿Con qué usuario estoy conectado?"*

Utiliza `check_api_health`, `check_celery_health`, `get_current_user`.

---

## Consejos

- **Sea específico con el documento**: un ID o un nombre de archivo exacto es lo más rápido; de lo contrario, el asistente buscará primero.
- **Pida una vista previa antes de exportar**: `get_export_preview` muestra un resumen de los campos de cabecera y las líneas emparejadas antes de que `validate_and_export` inicie la exportación. No es el archivo que se envía al ERP.
- **Se aplican los permisos**: el asistente solo puede hacer lo que su usuario de DocBits o su clave de API tengan permitido. Las aprobaciones y las exportaciones respetan su rol y sus ACL.
- **Precaución en producción**: el MCP actúa sobre datos reales. En entornos de cliente o de producción, prefiera las acciones de lectura y vista previa y confirme antes de aprobar, exportar o eliminar.
