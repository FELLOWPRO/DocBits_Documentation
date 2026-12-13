# Infor M3 · Configuración y aceptación

En ION revise el punto de conexión y la división de destino. Para la API compare la primera línea rechazada con el mapeo y la respuesta de M3.

[M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md)

1. **Alcance** — Acuerde organización de prueba, roles y criterios medibles. Compruebe también un acceso denegado con una cuenta normal. [Configuración y aceptación](implementation.md)
2. **Datos maestros** — Coteje proveedor y línea del pedido con los datos maestros. Asigne número, moneda e impuesto a los campos de destino. [M3](../infor-integration-and-configuration/importing-customer-master-data/m3/README.md)
3. **Asignación** — `inv-4711` → `PO-45001234` → 3.025,00 EUR · [M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md) · [Revise una factura en 5 minutos](invoice-check.md)
4. **Prueba** — Pruebe una coincidencia y una discrepancia. Anote valores previstos, reales e ID externo. Si falla, deténgase y restaure la última configuración verificada. [Pruebas de Automatización de Facturas con DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Guía de diagnóstico de exportación de la API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

Compare destino, hora e ID externo antes de reenviar. [Flujo de documentos](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
