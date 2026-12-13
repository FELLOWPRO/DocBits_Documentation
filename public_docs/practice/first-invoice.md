# Su primera factura en 15 minutos

Use un entorno de prueba sin aprobaciones automáticas, envíos ni exportaciones a producción. Sin permiso de carga puede revisar el archivo y los resultados guardados sin conexión.

## 0–3 min · Paquete de formación de workflows

Descargue el paquete de formación y abra la factura de ejemplo. Compruebe el número y la moneda. Es ficticia y no debe pagarse.

**WF-TRAINING-001** · EUR · `training-invoice.pdf` · [Paquete de formación de workflows](../administration-and-setup/workflow/workflow-training-kit.md)

[Cliente · faltan facturas](50-cases.md#chat-1)

## 3–6 min · Importación Manual

Importe el PDF una vez en la organización de prueba. Anote el ID. Si tarda, consulte el historial y busque el número antes de considerar otra carga.

[Importación Manual](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) · [Estado del documento](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) · [Flujo de documentos](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

[Consultoría júnior · configurar notas de crédito](50-cases.md#chat-2)

## 6–10 min · Pantalla de Validación

Compare ambas líneas con el original. Si hay diferencias, compruebe por orden el texto OCR, la asignación del campo y la regla de validación.

| Líneas | Neto | Impuesto | Total |
| --- | --- | --- | --- |
| 10 × 100 + 5 × 100 | 1 500 EUR | 285 EUR | 1 785 EUR |

[Comprobación de campos de cabecera: de dónde vienen los datos](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) · [Comprobaciones Automáticas en la Pantalla de Validación](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) · [Texto faltante en la extracción de OCR](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md)

[Consultoría sénior · comprobar una regla](50-cases.md#chat-3)

## 10–15 min · Caso Advanced: enrutamiento de facturas

Lea las respuestas guardadas. Los importes superiores a 1.000 EUR pasan a revisión, incluida esta factura. Las acciones simuladas no acreditan una aprobación ni un asiento en el ERP.

[Administración de la organización · cambiar la extracción de códigos QR](50-cases.md#chat-5)

[Caso Advanced: enrutamiento de facturas](../administration-and-setup/workflow/advanced-workflow-case-study.md) · [Configurar y probar aprobaciones de facturas](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) · [Historial de aprobaciones](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

## Pruebas de aceptación

Valide la estructura antes de probar la lógica. Cada caso JSON modifica la entrada por separado. Ejecute el script incluido para verificar los siete resultados guardados.

| JSON | EUR | Resultado esperado |
| --- | --- | --- |
| `above` | 1 785 | `REVIEW` |
| `below` | < 1 000 | `STANDARD` |
| `boundary` | 1 000 | `STANDARD` |
| `just-above` | 1 000.01 | `REVIEW` |
| `missing` · `invalid-number` | — | `DATA_ERROR` |
| `other-invoice` | — | `failed_condition` |

[Paquete de formación de workflows](../administration-and-setup/workflow/workflow-training-kit.md) · `python3 verify_results.py` · `acceptance-record-template.json`

Vídeo breve · [Validar un Workflow](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/es/7899ff8f93d664b0/index.html?v=short-workflow-validate) · [Subtítulos](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/es.vtt)

* `00:00` · Validar comprueba la construcción
* `00:15` · Un clic en el mensaje lleva a la tarjeta
* `00:26` · Sin mensajes: el flujo es válido
* `00:32` · Primero validar, luego probar

## Comprobar el destino tras la aprobación

**M3** · Compare empresa, número de factura, importe y respuesta de la transacción. [Guía de diagnóstico de exportación de la API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

**LN** · Revise la asignación de impuestos y líneas y el número externo. [Configuración de LN](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md)

**IDM** · Busque por tipo y clave en el archivo. Encontrar el documento no acredita su contabilización. [Exportación a IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md)

[Lista de verificación de integraciones LN y CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) · [Asignación de exportación de documentos](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md)

Siguiente paso · [50 casos prácticos por tarea](50-cases.md) · [¿Qué quiere hacer en DocBits?](README.md)
