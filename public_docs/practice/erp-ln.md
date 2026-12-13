# Infor LN · Configuración y aceptación

Confirme las compañías financiera y logística y el ID del proveedor. Elija la API de facturas de LN o ION/BOD y verifique el número en LN.

[Integración con Infor LN](../infor-integration-and-configuration/exporting-to-infor/ln/README.md)

1. **Alcance** — Acuerde organización de prueba, roles y criterios medibles. Compruebe también un acceso denegado con una cuenta normal. [Configuración y aceptación](implementation.md)
2. **Datos maestros** — Coteje proveedor y línea del pedido con los datos maestros. Asigne número, moneda e impuesto a los campos de destino. [LN](../infor-integration-and-configuration/importing-customer-master-data/ln/README.md)
3. **Asignación** — `inv-4711` → `PO-45001234` → 3.025,00 EUR · [Integración con Infor LN](../infor-integration-and-configuration/exporting-to-infor/ln/README.md) · [Revise una factura en 5 minutos](invoice-check.md)
4. **Prueba** — Pruebe una coincidencia y una discrepancia. Anote valores previstos, reales e ID externo. Si falla, deténgase y restaure la última configuración verificada. [Pruebas de Automatización de Facturas con DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Lista de verificación de integraciones LN y CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

Compare destino, hora e ID externo antes de reenviar. [Flujo de documentos](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
