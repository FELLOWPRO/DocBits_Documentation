# Integración con Infor CSD

Infor CSD es **Infor CloudSuite Distribution**, también denominado **Distribution SX.e** en su documentación. Utilice esta guía para una integración de facturas basada en ION/BOD.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-es.png" alt="Esquema de los datos maestros hacia DocBits, las facturas hacia LN o CSD y la interfaz independiente del portal de proveedores."><figcaption><p>Esquema general. La integración y el resultado deben validarse para el entorno acordado.</p></figcaption></figure>

## Alcance y requisitos

CSD suministra los vendors, pedidos y recepciones acordados a DocBits. DocBits envía las facturas validadas a través de la transformación ION aprobada. La [importación de proveedores por BOD](../../importing-customer-master-data/importing-via-the-api/supplier-bod.md) describe la interfaz receptora; confirme el documento que publica CSD y su mapping.

No hay una selección de exportación CSD independiente en los tipos descritos aquí. No seleccione M3 o LN por tratarse de otro ERP de Infor. Confirme compañía, organización/suborganización, vendors existentes, mapping, conexión receptora, uso de IDM y tratamiento de errores.

## Configurar y verificar

1. Prepare el [endpoint ION](../creating-an-ion-api-endpoint.md), las [credenciales](../creating-an-ion-api-file.md) y el [mapping BOD](../creating-a-bod-mapping-file.md).
2. Configure el flujo desde DocBits, pasando por la transformación acordada, hasta el receptor CSD. `CaptureDocument` no se convierte automáticamente en una factura CSD.
3. En **Configuración → Procesamiento de documentos → Exportación**, seleccione **Infor ION** o **Infor IDM + ION BOD** si se incluye IDM. Añada sus credenciales y mappings.
4. Revise el destino antes de guardar y activar el flujo. Pruebe una factura no productiva y compruebe el registro en **Vendor Invoice Center Entry**, además de DocBits, ION e IDM si corresponde.

## Facturas sin pedido

CSD dispone de **Allow Invoices Without Purchase Orders** en **Vendor Setup → eCommerce → Process Invoice Settings**. Si está desactivado, una factura sin pedido puede rechazarse sin crear un registro de Vendor Invoice Center Entry. La configuración de un registro ship-from tiene prioridad cuando existe. Confirme el proceso con la administración de CSD; consulte las [descripciones de Infor](https://docs.infor.com/csdis/latest/en-us/useradminlib_csd_cloud/sxepgov/tfq1503926051241.html).

Compruebe también el tipo de factura, las cuentas y las dimensiones. Siga la [lista de verificación](../integration-checklist.md) y revise el resultado del ERP antes de repetir un envío.

## Portal de proveedores

La integración de facturas no proporciona por sí sola la creación o actualización de vendors desde el portal. Consulte [Portal de proveedores e Infor CSD](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md).

[Mappings de exportación para Infor LN y CSD](../export-mapping-for-ln-and-csd.md)
