# Mapeo de XRechnung en DocBits

Esta página muestra qué elementos de XRechnung lee DocBits en qué campos de DocBits en la configuración estándar. Utilícela para comprobar por qué falta un valor o es incorrecto en una factura XRechnung y para decidir si necesita modificar la asignación. Para la administración de E-Doc en sí (Transformation, Preview, Extraction Paths) consulte [Configuración de XRechnung](../configuration.md).

**Dónde encontrarlo:** **Configuración → Procesamiento de Documentos → Tipos de documento → Factura → E-Doc** y, a continuación, abra el formato XRECHNUNG de su versión bajo **Germany**. El paso **Extraction Paths** contiene esta asignación: la parte izquierda es el ID del campo de DocBits y la derecha es la ruta en el XML transformado.

## Cómo funciona la asignación

XRechnung existe en dos sintaxis XML: **CII** (Cross Industry Invoice) y **UBL** (Universal Business Language). DocBits admite ambas en todas las versiones indicadas (consulte la [guía de Alemania](../../supported-electronic-documents/germany.md)). La Transformation estándar convierte el XML entrante en una estructura que leen las Extraction Paths. Tras la extracción, los valores pasan por la validación y, desde ahí, a su exportación al ERP (por ejemplo, Infor ERP / SAP).

* **Tipos de documento:** factura y nota de crédito utilizan la misma asignación; más abajo se explica cómo las distingue DocBits.
* **ID de campo:** los nombres de campo de las tablas son los ID de campo de DocBits de la configuración estándar. Si ha cambiado el nombre de campos o ha añadido otros, compruebe los ID en **Configuración → Procesamiento de Documentos → Tipos de documento → Factura → Fields**.
* **Lo que no figura no se rellena:** los campos de DocBits que no aparecen en las tablas siguientes (por ejemplo `due_date`, `charges`, `payment_method` o los campos personalizados) no se rellenan desde XRechnung en la configuración estándar. Puede añadirlos en un borrador de las Extraction Paths.

## Cómo se distinguen factura y nota de crédito

DocBits no lee `invoice_type` con una simple búsqueda de ruta. La Transformation predeterminada sustituye el código numérico UN/CEFACT 1001 del elemento `TypeCode` de origen por una etiqueta legible:

| `TypeCode` de origen | Significado UNCL 1001 | `invoice_type` en DocBits |
|---|---|---|
| `381` | Nota de crédito | **Credit Note** |
| `261` | Nota de crédito autofacturada | **Credit Note** |
| `380`, `383`, `384`, `386`, `389`, `325`, cualquier otro valor | Factura / nota de débito / proforma / etc. | **Invoice** |

La sustitución se realiza en:

- **Variante CII**: `<ram:ExchangedDocument><ram:TypeCode>`
- **Variante UBL**: `<cbc:InvoiceTypeCode>` (perfil de factura) o `<cbc:CreditNoteTypeCode>` (perfil de nota de crédito)

`invoice_sub_type` no se establece para XRechnung. Para el comportamiento del subtipo, consulte el [Resumen de ZUGFeRD](../../zugferd/README.md).

## Asignación CII: campos de cabecera

| Campo de DocBits | Elemento CII de XRechnung | Descripción |
| --- | --- | --- |
| `supplier_id` | `<ram:SellerTradeParty><ram:ID>` | Número de identificación del proveedor. |
| `supplier_name` | `<ram:SellerTradeParty><ram:Name>` | Nombre del proveedor. |
| `supplier_address` | `<ram:SellerTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Línea uno de la dirección del proveedor. |
| `supplier_tax_id` | `<ram:SellerTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Número de identificación fiscal del proveedor. |
| `company_id` | `<ram:InvoiceeTradeParty><ram:ID>` | Número de identificación de la empresa. |
| `company_name` | `<ram:InvoiceeTradeParty><ram:Name>` | Nombre de la empresa. |
| `company_street` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:LineOne>` | Línea uno de la dirección de la empresa. |
| `company_plz` | `<ram:InvoiceeTradeParty><ram:PostalTradeAddress><ram:PostcodeCode>` | Código postal de la empresa. |
| `company_vat` | `<ram:InvoiceeTradeParty><ram:SpecifiedTaxRegistration><ram:ID>` | Número de IVA de la empresa. |
| `invoice_id` | `<rsm:ExchangedDocument><ram:ID>` | Número de identificación de la factura. |
| `invoice_date` | `<ram:IssueDateTime><ram:DateTimeString>` | Fecha de emisión de la factura. |
| `delivery_date` | `<ram:ApplicableHeaderTradeDelivery><ram:ActualDeliverySupplyChainEvent><ram:OccurrenceDateTime><ram:DateTimeString>` | Fecha de la entrega real. |
| `supplier_iban` | `<ram:PayeePartyCreditorFinancialAccount><ram:IBANID>` | IBAN del proveedor. |
| `payment_terms` | `<ram:SpecifiedTradePaymentTerms><ram:Description>` | Descripción de las condiciones de pago. |
| `purchase_order` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Referencia al pedido de compra. |
| `currency` | `<ram:InvoiceCurrencyCode>` | Moneda utilizada en la factura. |
| `net_amount` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Importe neto antes de impuestos. |
| `tax_amount` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Importe del impuesto. |
| `tax_rate` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Tipo de IVA aplicado. |
| `net_amount_2` | `<ram:ApplicableTradeTax><ram:BasisAmount>` | Importe neto antes de impuestos. |
| `tax_amount_2` | `<ram:ApplicableTradeTax><ram:CalculatedAmount>` | Importe del impuesto. |
| `tax_rate_2` | `<ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Tipo de IVA aplicado. |
| `total_net_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxBasisTotalAmount>` | Importe neto total antes de impuestos. |
| `total_tax_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:TaxTotalAmount>` | Importe total de impuestos. |
| `total_amount` | `<ram:SpecifiedTradeSettlementHeaderMonetarySummation><ram:GrandTotalAmount>` | Importe total de la factura. |
| `buyer_id` | `<ram:BuyerTradeParty><ram:ID>` | Número de identificación del comprador. |
| `buyer_name` | `<ram:BuyerTradeParty><ram:Name>` | Nombre del comprador. |

## Asignación CII: líneas de factura

Los campos de línea rellenan las columnas de la tabla de la factura.

| Campo de DocBits | Elemento CII de XRechnung | Descripción |
| --- | --- | --- |
| `POSITION` | `<ram:AssociatedDocumentLineDocument><ram:LineID>` | Número de posición de la línea en la factura. |
| `PURCHASE_ORDER` | `<ram:BuyerOrderReferencedDocument><ram:IssuerAssignedID>` | Referencia al pedido de compra. |
| `ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:SellerAssignedID>` | Número de artículo asignado por el vendedor. |
| `SUPPLIER_ITEM_NUMBER` | `<ram:SpecifiedTradeProduct><ram:GlobalID>` | Número de artículo global asignado por el proveedor. |
| `DESCRIPTION` | `<ram:SpecifiedTradeProduct><ram:Name>` | Descripción del artículo. |
| `QUANTITY` | `<ram:SpecifiedLineTradeDelivery><ram:BilledQuantity>` | Cantidad de artículos facturados. |
| `UNIT` | `<ram:BilledQuantity>unitCode` | Unidad de medida de la cantidad. |
| `UNIT_PRICE` | `<ram:SpecifiedLineTradeAgreement><ram:NetPriceProductTradePrice><ram:ChargeAmount>` | Precio unitario del artículo. |
| `VAT` | `<ram:SpecifiedLineTradeSettlement><ram:ApplicableTradeTax><ram:RateApplicablePercent>` | Tipo de IVA aplicado a la línea. |
| `TOTAL_AMOUNT` | `<ram:SpecifiedLineTradeSettlement><ram:SpecifiedTradeSettlementLineMonetarySummation><ram:LineTotalAmount>` | Importe total de la línea. |

## Asignación UBL

Las variantes UBL de XRechnung son compatibles con la vista previa, la extracción de campos y la transformación (consulte las páginas de versión de la [guía de Alemania](../../supported-electronic-documents/germany.md)). Sus elementos son distintos de los elementos CII anteriores (por ejemplo, `cac:AccountingSupplierParty` en lugar de `ram:SellerTradeParty`). La asignación campo por campo de UBL forma parte de las Extraction Paths de cada formato UBL en E-Doc; ábrala allí para ver las rutas exactas de su versión.

## Reglas efectivas y activación

Si una nota de crédito electrónica aparece como factura, siga la [guía de resolución de problemas de clasificación](../../credit-note-recognized-as-invoice.md). Cubre el origen custom/default que se está utilizando, los códigos de tipo, las Extraction Paths y la activación segura. Los cambios se guardan primero como borrador; pruebe el borrador con un documento representativo y actívelo con la marca de verificación.
