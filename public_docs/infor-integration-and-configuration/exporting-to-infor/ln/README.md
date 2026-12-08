# Integración con Infor LN

DocBits permite importar proveedores y pedidos de LN y exportar facturas a LN. La escritura de proveedores desde el portal es una integración distinta.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-es.png" alt="Esquema de los datos maestros hacia DocBits, las facturas hacia LN o CSD y la interfaz independiente del portal de proveedores."><figcaption><p>Esquema general. La integración y el resultado deben validarse para el entorno acordado.</p></figcaption></figure>

## Flujos y requisitos

Importe los proveedores y pedidos existentes mediante la [guía de importación de LN](../../importing-customer-master-data/ln/suppliers-and-purchase-orders/README.md). Incluya recepciones si el proceso las requiere.

Confirme el entorno, las compañías financiera y logística, la organización/suborganización de DocBits y los identificadores de proveedor. Revise moneda, impuestos, cuentas, dimensiones y referencias de pedido, posición y recepción.

## Configurar facturas

1. Abra **Configuración → Procesamiento de documentos → Exportación** para el documento y la suborganización previstos.
2. Para la API de LN, seleccione **Infor IDM + LN** y proporcione credenciales ION, mapping de IDM y mapping de LN. La operación es `ExternalInvoiceRegistration`; consulte el [ejemplo de mapping](example-export-ln/README.md).
3. Para BOD, utilice **Infor ION** o **Infor IDM + ION BOD**, el mapping BOD aprobado y el flujo receptor de LN. Consulte [Configuración de LN](ln-configuration.md).
4. Revise y guarde. Pruebe una factura no productiva y compruebe el resultado en DocBits, ION/IDM cuando se utilicen y LN.

Un mapping de API de LN no es un mapping BOD. La [lista de verificación](../integration-checklist.md) cubre los campos, las pruebas y el diagnóstico. Para HTTP 500, consulte la [guía de errores de LN](../../../overview-and-basics/faq/infor-ln-ln-integration/export-error-error-exporting-document-to-ln.-status-code-500/README.md).

## Portal de proveedores

Exportar una factura no crea su proveedor. La plantilla M3 llama a programas como `CRS620MI`; cambiar su URL no la convierte en una interfaz LN. Consulte [Portal de proveedores e Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md).

[Mappings de exportación para Infor LN y CSD](../export-mapping-for-ln-and-csd.md)
