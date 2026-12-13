# SAP · Configuración y aceptación

Acuerde sociedad, proveedor, código fiscal y referencia externa. Confirme la referencia con el equipo SAP en el mandante de prueba.

Confirme interfaz y campos obligatorios con el equipo SAP. La prueba no presupone un conector específico.

1. **Alcance** — Acuerde organización de prueba, roles y criterios medibles. Compruebe también un acceso denegado con una cuenta normal. [Configuración y aceptación](implementation.md)
2. **Datos maestros** — Coteje proveedor y línea del pedido con los datos maestros. Asigne número, moneda e impuesto a los campos de destino. [Planificar la integración API de DocBits](../advanced-functions-and-tools/api-integration/README.md)
3. **Asignación** — `inv-4711` → `PO-45001234` → 3.025,00 EUR · [Planificar la integración API de DocBits](../advanced-functions-and-tools/api-integration/README.md) · [Revise una factura en 5 minutos](invoice-check.md)
4. **Prueba** — Pruebe una coincidencia y una discrepancia. Anote valores previstos, reales e ID externo. Si falla, deténgase y restaure la última configuración verificada. [Importar y exportar datos con la API de DocBits](../advanced-functions-and-tools/api-integration/import-and-export.md) · [Diagnóstico por síntoma](diagnosis.md)

Compare destino, hora e ID externo antes de reenviar. [Flujo de documentos](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
