# ¿Qué quiere hacer en DocBits?

[Revise una factura en 5 minutos](invoice-check.md) · [20 ejemplos de búsqueda](search-examples.md) · [Diagnóstico por síntoma](diagnosis.md) · [Configuración y aceptación](implementation.md)

[Su primera factura en 15 minutos](first-invoice.md) · [50 casos prácticos por tarea](50-cases.md) · [Ejemplos](../advanced-functions-and-tools/docbits-mcp/examples.md)

## ¿Qué ha fallado?

**Falta una factura** · Revise los filtros y la última importación correcta antes de volver a cargar el archivo. [Importar](../administration-and-setup/settings/document-processing/import/README.md)

**Campo en rojo** · Compare el texto OCR con el original y localice la regla que marcó el campo. [Registros de ejecución de reglas](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

**El pedido no coincide** · Compruebe número, proveedor y unidad. Si se concilian 50 EUR de 118 EUR, quedan 68 EUR. [Pantalla de Coincidencia de Órdenes de Compra](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

**Aprobación pendiente** · Revise la fase actual en el historial y la delegación por separado si está disponible. [Historial de aprobaciones](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

**Exportación sin confirmar** · Compare destino, hora e ID externo antes de repetir la exportación. [Lista de verificación de integraciones LN y CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

## Acceso y cambios

El puesto no otorga permisos. Necesita acceso a la configuración y el asistente habilitado. En el documento, el asistente de validación explica los campos que bloquean el proceso. MCP usa los permisos de la cuenta conectada.

[Control de Acceso](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Asistente de configuración](../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../advanced-functions-and-tools/docbits-mcp/README.md)

## Cliente · Buscar y revisar una factura <a href="#role-1" id="role-1"></a>

Compruebe la organización y el estado de la factura. Abra el documento y compare la zona marcada con el original. Si no tiene acceso a la configuración, envíe al administrador el ID del documento y la hora.

[Su primera factura en 15 minutos](first-invoice.md) · [Búsqueda Rápida Global](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Pantalla de Validación](../end-user-and-partner-section/end-user-section/validation-screen/README.md) · [Pantalla de Coincidencia de Órdenes de Compra](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

[Cliente · faltan facturas](50-cases.md#chat-1)

## Consultor junior · Configurar un tipo de documento <a href="#role-2" id="role-2"></a>

Para una nota de crédito, compruebe el tipo activo, el grupo de campos y los datos maestros. Pruebe el campo obligatorio con y sin pedido y con el número de factura vacío. Deje el borrador inactivo hasta su aprobación.

[Activación](../administration-and-setup/settings/global-settings/document-types/activation.md) · [Agregando y Editando Campos](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) · [Ajustes de datos maestros](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) · [Reglas de validación personalizadas](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) · [Importar](../administration-and-setup/settings/document-processing/import/README.md)

[Consultoría júnior · configurar notas de crédito](50-cases.md#chat-2)

## Consultor sénior · Localizar un fallo <a href="#role-3" id="role-3"></a>

Localice el primer paso inesperado mediante el ID, la hora y la versión de la regla. Compare una factura correcta del mismo proveedor. Revise por separado unidad, cantidad y precio.

[Registros de ejecución de reglas](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) · [¿Qué ruta de extracción se utilizó?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) · [Guía de diagnóstico de exportación de la API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) · [Lista de verificación de integraciones LN y CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

[Consultoría sénior · comprobar una regla](50-cases.md#chat-3)

## Administrador de la organización · Revisar accesos y operaciones <a href="#role-4" id="role-4"></a>

Revise las importaciones y exportaciones pendientes a diario. Agrupe los errores por origen y regla cada semana. Revise permisos de grupo y delegaciones cada mes. Registre organización, valor anterior y efecto previsto de cada cambio.

[Asistente de configuración: qué puede hacer el chat](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) · [Control de Acceso](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Delegación de aprobaciones](../end-user-and-partner-section/end-user-section/approval-delegation.md) · [Registros e historial](../administration-and-setup/setup/testing/testing-module/logs.md)

[Administración de la organización · cambiar la extracción de códigos QR](50-cases.md#chat-5)

Pida al asistente que muestre qué ocurriría al desactivar la extracción de códigos QR. El nombre técnico de la captura es opcional. Abrir la configuración lleva a la página. **Aplicar** abre la vista previa.

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-es.png" alt="Vista previa de la extracción de códigos QR para toda la organización" width="375"><figcaption><p>Vista previa de la extracción de códigos QR para toda la organización</p></figcaption></figure>

Compruebe la organización y el cambio de **Activado a Apagado**. Al cancelar, el valor se mantiene, como en este ejemplo. Confirme solo si ha revisado y aprobado el cambio. Vuelva a consultar el valor y revise el plazo para deshacerlo si se ofrece esa opción.

## Socio · Preparar la aceptación del cliente <a href="#role-5" id="role-5"></a>

Compruebe el entorno, la organización y los módulos habilitados. Use documentos ficticios. Registre el resultado esperado, el real, la versión y el responsable. Verifique los grupos y referencias en cada organización.

[Pruebas de Automatización de Facturas con DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Plantillas](../administration-and-setup/setup/testing/testing-module/templates.md) · [Entradas](../administration-and-setup/setup/testing/testing-module/inputs.md) · [Registros e historial](../administration-and-setup/setup/testing/testing-module/logs.md)

## Tres pruebas de aprobación

Pruebe el límite exacto y el primer importe superior. [Caso Advanced: enrutamiento de facturas](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md)

Si se admite la delegación, pruebe antes, durante y después de la ausencia. [Delegación de aprobaciones](../end-user-and-partner-section/end-user-section/approval-delegation.md)

En dos fases, verifique los destinatarios por centro de coste y su orden. Si falta una asignación, registre la incidencia, escálela y detenga la exportación. [Configurar y probar aprobaciones de facturas](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)

[Aprobación en dos pasos con tablas de decisión](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/es/7899ff8f93d664b0/index.html?v=short-workflow-two-step)

¿Sin resultados? Indique en el ticket el término buscado, la página, el idioma y el resultado esperado. Quite los datos de clientes y credenciales de las capturas. [Crear un ticket](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)
