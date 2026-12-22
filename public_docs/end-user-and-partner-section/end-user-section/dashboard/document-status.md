# Estado del documento

Las responsabilidades son orientativas. Los nombres y estados visibles dependen de los módulos y el flujo de trabajo.

| Estado | Comprobación | Responsable | Siguiente paso |
| --- | --- | --- | --- |
| `new` · `classified` · `running` · `validating` · `restarted` · `restart_in_progress` | Procesamiento | Administración | [Flujo de documentos](document-flow.md) |
| `ready_for_review` · `in_review` · `ready_for_validation` | Listo para validar | Contabilidad | [Pantalla de Validación](../validation-screen/README.md) |
| `workflow` · `pending_workflow_execution` · `pending_data_fetch` | Procesamiento | Administración | [Flujo de trabajo](../../../administration-and-setup/workflow/README.md) |
| `on_hold` · `pending_confirmation` | Pendiente de respuesta | Usuarios | [Flujo de documentos](document-flow.md) |
| `Pending Input` | Pendiente de respuesta | Usuarios | [Pending Input](../pending-input.md) |
| `validated_pending_approval` · `approved_pending_second_approval` · `pending_erp_approval` | Aprobación | Usuarios | [Historial de aprobaciones](../../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| `rejected` | Error | Contabilidad | [Historial de aprobaciones](../../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| `validated_pending_export` · `approved_pending_export` · `pending_export` · `pending_watcher_export` · `pending_watcher_alternate_export` | Exportación | Administración | [Exportar](../../../administration-and-setup/settings/document-processing/export/README.md) |
| `exporting` · `ai_exporting` · `restart_export` | Exportación | Administración | [Flujo de documentos](document-flow.md) |
| `pending_vertex_verification` · `vertex_invoice_verification` | Impuesto | Contabilidad | [Flujo de documentos](document-flow.md) |
| `vertex_tax_rejected` | Error | Contabilidad | [Flujo de documentos](document-flow.md) |
| `error` · `export_error` | Error | Administración | [Vista de errores](../error-page.md) |
| `finished` · `exported` · `archived` | Finalizado | Contabilidad | [Lista de verificación de integraciones LN y CSD](../../../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) |

Compare destino, hora e ID externo antes de reenviar. [Diagnóstico por síntoma](../../../practice/diagnosis.md)

## Tres preguntas sobre el estatus en lugar de una única cadena de estatus

<figure><img src="../../../.gitbook/assets/process-status-es-20261028.png" alt="Clasificar el estado del documento correctamente: El procesamiento, la aprobación y la exportación son estados diferentes."><figcaption><p>El procesamiento, la aprobación y la exportación son estados diferentes. El diagrama es esquemático; La configuración activa de su organización determina el comportamiento real.</p></figcaption></figure>

Es posible que un documento aún esté esperando una decisión de aprobación comercial aunque el reconocimiento haya finalizado. Lea el estado mostrado en el contexto del paso de procesamiento y su proceso de aprobación.

| Pregunta | Significado | Siguiente paso |
| --- | --- | --- |
| **¿Está completo el procesamiento?** | OCR, clasificación y extracción preparan el documento para su revisión. "Listo para validación" no es una aprobación comercial. | Abra el documento, compare la información con el original y edite los errores de los campos obligatorios. |
| **¿Se ha completado la decisión de aprobación?** | Una aprobación puede tener varios niveles. Una aprobación inicial no completa automáticamente todas las etapas. | Consulta el nivel actual, el revisor responsable y el historial de aprobaciones. |
| **¿Se ha transferido el documento?** | El estado de exportación y los comentarios describen la entrega técnica. Un valor almacenado o una entrada de aprobación no prueba el procesamiento de ERP. | Lea los detalles de la exportación y, si es necesario, reproduzca el proceso en el sistema de destino. |

El gráfico organiza estas preguntas en tres pistas. No es una lista exhaustiva de códigos de estado técnico y no establece un orden universal. Las transiciones reales dependen del tipo de documento, el flujo de trabajo y la ruta de exportación.

### Si se producen errores, comience en el paso afectado

Abra el estado de error y lea el mensaje. Si falta un valor requerido, compruébelo y corríjalo con el original. Si el destinatario informa un error de exportación, resuelva la causa antes de volver a intentarlo. Utilice [Flujo de documentos](document-flow.md) para los pasos de procesamiento y la guía [Aprobación](../approve-or-reject-invoices.md) para las decisiones de aprobación comercial.

Los estados de procesamiento indican pasos como OCR, clasificación o exportación. **Listo para la validación** significa que puede revisar el documento. Los estados de aprobación indican una aprobación pendiente. **Exportado** indica que la exportación del documento terminó. Pulse el estado **Error** para consultar los detalles disponibles.

Si hay tiempos de procesamiento, sitúe el puntero sobre el estado para ver las fases y su duración. Los documentos con posibles duplicados muestran un icono de duplicado naranja (información emergente **Mostrar facturas duplicadas**); ábralo para comparar los documentos relacionados.

Un documento también puede esperar la respuesta de un compañero. En ese caso muestra el estado **Pending Input** y permanece fuera de la cola activa hasta que la persona consultada haya respondido y la persona asignada cierre la solicitud. Consulte [Pending Input](../pending-input.md).

Abra la fila para trabajar en la pantalla de validación. El menú de acciones ofrece las operaciones permitidas, como asignar, descargar, consultar el historial o reiniciar el procesamiento. Las variantes de descarga dependen del documento y pueden incluir anotaciones o formatos de factura electrónica. Cada entrada del menú, con sus condiciones y efectos, se explica en [Acciones de fila](row-actions.md).

Marque varios documentos y abra el menú de la cabecera para las acciones masivas permitidas, como asignar, fusionar, reiniciar, reiniciar la exportación o eliminar. Compruebe la selección y cada confirmación. Estas acciones pueden modificar documentos; guardar una vista solo cambia la presentación de la lista.

Consulte búsqueda, acciones y vistas guardadas en la [guía del panel](README.md).

## Videotutorial: Resolver facturas bloqueadas

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/blocked-invoices-customer/v1/es.mp4" %}
Resolver facturas bloqueadas
{% endembed %}

[Ver con subtítulos y capítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/blocked-invoices-customer/v1/es.html)

Algunas etiquetas nativas pueden permanecer en otro idioma. Se conservan los identificadores técnicos de los campos.

Abro la factura en la validación de campos. En este ejemplo, falta el número de factura. Los demás valores ya están rellenados. Los comparo con el original antes de cambiar nada.

Ahora introduzco el número de factura y salgo del campo. Después, guardo la factura. Espero la respuesta y vuelvo a cargar el documento. Así veo si la corrección realmente se mantiene.

El número sigue ahí después de abrirlo de nuevo. El error del campo obligatorio está resuelto. Sin embargo, guardar no significa que la factura haya sido aprobada o exportada al ERP.

Para una segunda factura, la lista muestra un error de exportación. Abro el estado y leo los detalles. El receptor de prueba rechazó los datos transmitidos con el código de error 422. Aquí hay que comprobar el mapeo técnico. No me limito a reiniciar la exportación varias veces.

<figure><img src="../../../.gitbook/assets/customer-error-es-recovery-export-v1.png" alt="Error de exportación y respuesta del receptor"><figcaption><p>Error de exportación y respuesta del receptor</p></figcaption></figure>

En las tareas del documento, creo una tarea concreta para nuestro administrador de pruebas. Indico el código de error y le pido que revise el número de factura en el mapeo. Para esta formación, el envío de correos electrónicos permanece desactivado.

Tras volver a cargar, compruebo que la tarea está guardada y asignada a la persona adecuada. La tarea permanece abierta hasta que se aclare la causa. Crear una tarea no es todavía una exportación exitosa.

<figure><img src="../../../.gitbook/assets/customer-verify-es-recovery-export-v1.png" alt="Tarea guardada y asignada al administrador"><figcaption><p>Tarea guardada y asignada al administrador</p></figcaption></figure>

**¿Qué significa el estado actual?** · [Importación y búsqueda](../../../practice/50-cases.md#set-1)
