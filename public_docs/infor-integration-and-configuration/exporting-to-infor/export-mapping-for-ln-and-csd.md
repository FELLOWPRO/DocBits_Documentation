# Mappings de exportación para Infor LN y CSD

Esta guía permite revisar el mapping. Elija primero la API de facturas LN o la vía ION/BOD acordada. Los ejemplos son extractos estructurales incompletos, no archivos listos para cargar.

## Mapping de la API de facturas LN

La API usa ExternalInvoiceRegistration. Cada campo necesita una entrada en la lista de su sección y una asignación. SF_ define un valor fijo; HF_ lee la cabecera DocBits. ITF_, IRF_ e ICF_ asignan líneas fiscales, de recepción y de costes. TF_ identifica datos de la línea preparada.

```properties
StaticFields=FinancialCompany
SF_FinancialCompany=<FINANCIAL_COMPANY>
HeaderFields=SupplierCode,InvoiceNumberSupplier,InvoiceDate,InvoiceCurrency
HF_SupplierCode=supplier_id
HF_InvoiceNumberSupplier=invoice_id
HF_InvoiceDate=invoice_date
HF_InvoiceCurrency=currency

InvoiceTaxFields=TaxCode,TaxCountry,TaxBaseAmount,TaxAmount
ITF_TaxCode=TF_tax_code
ITF_TaxCountry=TF_tax_country
ITF_TaxBaseAmount=TF_net_amount
ITF_TaxAmount=TF_tax_amount

InvoiceReceipt=invoice_table
InvoiceReceiptFields=Order,OrderPosition,Receipt,ReceiptLine,InvoicedQuantity
IRF_Order=TF_purchase_order
IRF_OrderPosition=TF_line_number
IRF_Receipt=TF_delivery_number
IRF_ReceiptLine=TF_delivery_line
IRF_InvoicedQuantity=TF_quantity

InvoiceCost=cost_lines
InvoiceCostFields=LedgerAccount,Amount,Dimension1
ICF_LedgerAccount=TF_ledger_account
ICF_Amount=TF_amount
ICF_Dimension1=TF_dimension_1
```

Compruebe compañía financiera, proveedor, código/país/base/importe fiscal, referencias completas de pedido y recepción, cuentas y dimensiones. Confirme importes netos o brutos y el tratamiento de abonos. No copie valores de compañía ni decisiones sobre importes de otra implementación.

Los archivos antiguos pueden usar TaxSummaryFields/TSF_. La vía descrita utiliza InvoiceTaxFields/ITF_: trate los archivos antiguos como una migración y compruebe el payload fiscal resultante. Un campo visible o una entrada HF_ ausente de HeaderFields no demuestra que se envíe.

## CSD y LN mediante ION/BOD

El mapping BOD de DocBits y la transformación ION receptora son distintos. DocBits envía Sync.CaptureDocument; la transformación acordada genera el mensaje aceptado por el ERP. Confirme con la administración Infor la vía SupplierInvoice del receptor CSD. Los alias del extracto son ejemplos de campos CaptureDocument, no un esquema CSD.

```properties
Static_Fields=LogicalID
SFP_LogicalID=SyncCaptureDocumentType\\ApplicationArea\\Sender\\LogicalID
SFV_LogicalID=<DOCBITS_LOGICAL_ID>

Index_Fields=supplier_id,invoice_id,invoice_date,currency,total_amount
IF_COMMON_PATH=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField
IF_Elements=name,value
IFP_name=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField\\Name
IFP_value=SyncCaptureDocumentType\\DataArea\\CaptureDocument\\DocumentField\\Value
IF_supplier_id=SupplierID
IF_invoice_id=InvoiceNumber
IF_invoice_date=InvoiceDate
IF_currency=Currency
IF_total_amount=TotalAmount
```

### Acordar los campos de destino

Registre origen DocBits, alias/columna saliente, XPath o campo API exacto de destino, tipo, obligatoriedad y transformación. Verifique el paquete ION aprobado. Por ejemplo:

| Origen DocBits | Alias ilustrativo | Significado de destino por confirmar |
| --- | --- | --- |
| supplier_id | SupplierID | Proveedor existente en la compañía de destino |
| invoice_id / invoice_date | InvoiceNumber / InvoiceDate | Identidad de factura y formato de fecha |
| currency / total_amount | Currency / TotalAmount | Moneda y significado del importe |
| purchase_order | PurchaseOrder | Referencia completa del pedido |
| Líneas fiscales y contables | Columnas acordadas | Código/país/base/importe fiscal, cuentas y dimensiones |

Para posiciones use Tables, Table_COMMON_PATH, TableColumn_MappedFields/TCP_ y `TN_<table>_TC_<column>`. La transformación receptora determina los nombres; los alias contables M3 no son automáticamente campos CSD. La guía BOD explica tablas y líneas contables.

El extracto no define una factura completa ni todo su mapping fiscal o de posiciones, y no es una configuración CSD lista para un cliente. Logical ID, compañía, credenciales y versiones deben corresponder al entorno previsto.

## Verificar la salida real

Exporte facturas autorizadas no productivas con pedido, sin pedido si se requiere y con varias líneas fiscales si se admite. Compare DocBits, XML saliente, cada transformación y el registro o rechazo ERP. Compruebe IDM si se usa. Busque registros existentes antes de repetir. Mantenga identificadores reales y mappings de clientes en registros protegidos y comparta solo ejemplos neutros.

Para las convenciones y las pruebas consulte: [Ejemplo de mapping LN](ln/example-export-ln/README.md) · [Guía de mapping BOD](creating-a-bod-mapping-file.md) · [Lista de verificación](integration-checklist.md).
