# Revise una factura en 5 minutos

Use una organización de prueba sin aprobación automática, envíos ni exportaciones a producción. Sin acceso, revise el PDF sin conexión.

{% file src="../.gitbook/assets/transformation-training-invoice-es-20261028.pdf" %}

[Entrada](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) → [Procesamiento](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) → [Comprobación](../end-user-and-partner-section/end-user-section/validation-screen/README.md) → [Pedido](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md) → [Aprobación](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → [Exportación](../administration-and-setup/settings/document-processing/export/README.md)

## 0–1 min · [Importación Manual](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md)

Suba el documento una vez y anote su ID. Si tarda, consulte primero el historial. [Flujo de documentos](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

## 1–3 min · [Pantalla de Validación](../end-user-and-partner-section/end-user-section/validation-screen/README.md)

Compare ambas líneas con el original. Guarde las correcciones y vuelva a abrir la factura.

**Previsto** · `001` 10 × 200 + `002` 5 × 100 = 2 500 EUR

| Número de factura | Pedido | Neto | Impuesto | Total |
| --- | --- | --- | --- | --- |
| `inv-4711` | `PO-45001234` | 2 000 + 500 | 525,00 | **3.025,00 EUR** |

## 3–5 min · [Pantalla de Coincidencia de Órdenes de Compra](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

Revise el número, la unidad y la recepción de mercancías. Cambie un solo valor por prueba.

| Pedido · 001 | Ejemplo · 10 × 200 EUR | Resultado |
| --- | --- | --- |
| Cantidad | 11 × 200 | +200 |
| Precio | 10 × 205 | +50 |
| Entrega parcial | 6 × 200 | 1 200 · 4 × 200 = 800 abierto |
| Descuento | 2 000 − 5 % | 1 900 (−100) |
| Tolerancia ±20 | 2 025 − 2 000 | +25 > 20 → Comprobación |

## [Aprobar o rechazar una factura](../end-user-and-partner-section/end-user-section/approve-or-reject-invoices.md) → ERP

Compruebe quién debe aprobarla. Si hay una exportación de prueba, coteje el ID externo en el destino. El procesamiento puede requerir más tiempo.

[Historial de aprobaciones](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) · [Diagnóstico por síntoma](diagnosis.md) · [Su primera factura en 15 minutos](first-invoice.md)
