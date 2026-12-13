# Lista de verificación de integraciones LN y CSD

Utilícela con las guías de [LN](ln/README.md) y [CSD](csd/README.md) para acordar el mapping y verificar el resultado del ERP.

## Registrar el alcance

Documente entorno, organización/suborganización, compañía de destino, interfaz, versiones de mappings y responsables. Utilice `<DOCBITS_ORG_ID>`, `<TARGET_COMPANY>`, `<SUPPLIER_ID>`, `<INVOICE_NUMBER>` y `<CORRELATION_ID>` como marcadores en ejemplos compartidos. No son un payload importable. Guarde los datos reales y las credenciales en registros protegidos, sin copiarlos a documentación general.

## Revisar el mapping

| Área | Comprobación |
| --- | --- |
| Proveedor y compañía | Identificador existente y misma entidad en ambos sistemas; compañías financiera/logística de LN correctas. |
| Routing | Organización/suborganización y exportación correctas. Si intervienen grupos de vendors CSD, acuerde su equivalencia y la ruta para valores sin correspondencia. |
| Identidad y fechas | Número, tipo, duplicados y tratamiento de abonos acordados. Compare fecha original, valor interpretado y formato saliente; `03/04` es ambiguo sin un orden definido. |
| Importes | Moneda, neto, impuestos, total, redondeo y cambio cuando sea necesario. |
| Impuestos | Código, país, base e importe en las cabeceras/posiciones realmente enviadas, no solo visibles en DocBits. |
| Pedidos y costes | Referencias completas de pedido, posición y recepción, incluidos sufijos acordados. Para costes, cuentas, dimensiones y proceso sin pedido. |
| IDM y resultado | Documento, metadatos y enlace correctos; registro/estado del ERP que confirma la aceptación y correlación de respuestas. |

## Pruebas de aceptación

Pruebe en un entorno no productivo: factura con pedido válido; factura sin pedido si se requiere; varias líneas fiscales si procede; proveedor inválido; rechazo del destino; repetición corregida sin duplicados; documento IDM si se incluye. Compruebe los registros reales del ERP y guarde los resultados.

La creación y modificación de proveedores desde el portal necesitan pruebas separadas de alta, cambio, duplicados y rechazo. La aceptación de facturas no verifica esa función.

## Diagnóstico y trazabilidad

Ante un fallo, compruebe entorno, endpoint, credenciales y permisos. Si falta un impuesto, siga el payload y cada transformación hasta la validación del ERP. Para fechas, compare origen, interpretación y exportación. Para pedidos, revise referencias e importación; para facturas de costes, el proceso sin pedido de [CSD](csd/README.md#facturas-sin-pedido).

Siga la misma factura por DocBits, ION e IDM cuando se utilicen y el registro o rechazo del ERP. Anote fecha/hora con zona, versión del mapping, correlación y estado de cada sistema. HTTP correcto de ION o un documento IDM no prueban la aceptación del ERP. Busque un registro existente antes de repetir; confirme el canal de retorno configurado, sin asumir un callback automático.

**¿Qué conexión falta?** · [Infor y exportación](../../practice/50-cases.md#set-7)
