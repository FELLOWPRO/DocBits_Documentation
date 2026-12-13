# Configuración de LN

Seleccione primero la interfaz acordada para el entorno LN. Los mappings de API y BOD son diferentes.

| Vía | Selección en DocBits | Archivos |
| --- | --- | --- |
| API de facturas LN | **Infor IDM + LN** | Credenciales ION, mapping IDM y mapping LN para `ExternalInvoiceRegistration`. |
| ION/BOD | **Infor ION** o **Infor IDM + ION BOD** | Credenciales ION y mapping BOD; mapping IDM si se incluye IDM. |

La vía API de LN no requiere la cadena de transformaciones BOD siguiente.

## Preparación

Confirme entorno, compañías financiera/logística, organización/suborganización, proveedor existente y campos requeridos. Obtenga el [endpoint](../creating-an-ion-api-endpoint.md), las [credenciales ION](../creating-an-ion-api-file.md) y los mappings aprobados para esa vía. Mantenga el archivo `.ionapi` fuera de Git, ejemplos y capturas compartidas.

## Flujo ION/BOD

1. Importe y apruebe el paquete acordado en **ION Desk → Connect → Mappings**.
2. Cree o seleccione el connection point **IMS via API Gateway** para DocBits. Utilice la Logical ID del entorno y, donde se solicite **ION API Client Id**, el valor `ci` del archivo autorizado.
3. Configure los documentos salientes en **Documents**. El flujo `Sync.CaptureDocument` necesita ese documento en el origen.
4. Cree un **Document Flow** con DocBits, las transformaciones y el connection point LN de la compañía correcta.
5. Revise entradas, salidas y suscripciones. Un diseño documentado transforma `Sync.CaptureDocument → Load.SupplierInvoice → Process.SupplierInvoice`; los nombres y pasos exactos dependen del paquete aprobado.
6. Si se devuelve `Acknowledge.SupplierInvoice`, configure y pruebe el receptor DocBits y la correlación. No presuponga un canal de retorno.
7. Revise los destinos con la administración de Infor y active el flujo de prueba.

## DocBits y mapping API

En **Configuración → Procesamiento de documentos → Exportación**, cree o edite la configuración, seleccione documento/suborganización y **Infor** con el tipo acordado. Cargue los archivos de la tabla y revise entorno y compañía antes de guardar.

El [ejemplo de mapping LN](example-export-ln/README.md) explica cabeceras, impuestos, recepciones y costes. Este extracto es parcial, no una configuración para cargar:

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency
```

Compruebe los impuestos en los datos realmente enviados; consulte [códigos fiscales LN](export-tax-codes-to-ln.md). Complete la [lista de verificación](../integration-checklist.md) antes de producción. Esta configuración de facturas no crea proveedores desde el portal.

**¿Cómo compruebo la configuración de LN?** · [Infor y exportación](../../../practice/50-cases.md#set-7)
